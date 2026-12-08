// PRMC v1 native research codec. Lean remains the authority, never this CLI.
#include <boost/multiprecision/cpp_int.hpp>
#include <openssl/evp.h>
#include <zstd.h>
#include <algorithm>
#include <array>
#include <bit>
#include <chrono>
#include <cstdint>
#include <cstring>
#include <filesystem>
#include <fstream>
#include <iostream>
#include <memory>
#include <limits>
#include <list>
#include <numeric>
#include <optional>
#include <span>
#include <stdexcept>
#include <string>
#include <vector>
using boost::multiprecision::cpp_int;
using Int=cpp_int;
using Byte=std::uint8_t;
using Bytes=std::vector<Byte>;
using View=std::span<const Byte>;
using U=std::uint32_t;
using S=std::size_t;
static const Int MAX=(Int(1)<<256)-1, MAXPLUS=MAX+1;
static constexpr S FILE_MAX=16u<<20, MEMBERS=4000000, ENTRIES=100000, RAW_WORK=128u<<20;
static constexpr U MAX_W=30030, MAX_B=1u<<20;
static const std::array<Byte,5> MAGIC={80,82,77,67,1};
struct Invalid:std::runtime_error{using runtime_error::runtime_error;};
struct Limit:std::runtime_error{using runtime_error::runtime_error;};
void req(bool c,const char* s){if(!c)throw Invalid(s);}
void budget(bool c,const char* s){if(!c)throw Limit(s);}
void append(Bytes& b,View v){b.insert(b.end(),v.begin(),v.end());}
Bytes uv(Int n){
    req(n>=0 && n<=MAXPLUS,"varint range");
    Bytes out;
    while(n>=128){out.push_back(static_cast<Byte>((n&127).convert_to<unsigned>()|128));n>>=7;}
    out.push_back(n.convert_to<Byte>());return out;
}
S varsize(S n){S i=1;while(n>=128){n>>=7;++i;}return i;}
struct Cursor{
    View d; S p=0;
    View take(S n){req(n<=d.size()-p,"truncated");auto v=d.subspan(p,n);p+=n;return v;}
    Byte byte(){return take(1)[0];}
    Int var(const Int& limit=MAX){
        Int n=0;
        for(unsigned i=0;i<37;++i){Byte b=byte();n|=Int(b&127)<<(7*i);
            if(b<128){req(i==0||b!=0,"nonminimal varint");req(n<=limit,"varint bound");return n;}}
        throw Invalid("unterminated varint");
    }
    S small(S limit){return var(Int(limit)).convert_to<S>();}
};
struct Hash{
    std::unique_ptr<EVP_MD_CTX,decltype(&EVP_MD_CTX_free)> p{EVP_MD_CTX_new(),EVP_MD_CTX_free};
    Hash(){if(!p||EVP_DigestInit_ex(p.get(),EVP_sha256(),nullptr)!=1)throw std::runtime_error("hash init");}
    void add(View b){if(EVP_DigestUpdate(p.get(),b.data(),b.size())!=1)throw std::runtime_error("hash update");}
    void addvar(const Int& n){auto b=uv(n);add(b);}
    Bytes finish(){Bytes b(32);unsigned n=0;if(EVP_DigestFinal_ex(p.get(),b.data(),&n)!=1||n!=32)throw std::runtime_error("hash final");return b;}
};
Bytes sha(View b){Hash h;h.add(b);return h.finish();}
bool eq(View a,View b){return a.size()==b.size()&&std::equal(a.begin(),a.end(),b.begin());}
void start_hash(Hash& h,const std::optional<Int>& N){
    const Byte prefix[]={80,82,77,67,45,100,97,116,97,45,118,49,0,Byte(N.has_value())};
    h.add(prefix);if(N)h.addvar(*N);
}
Bytes compress(View in,int level){
    Bytes b(ZSTD_compressBound(in.size()));
    auto n=ZSTD_compress(b.data(),b.size(),in.data(),in.size(),level);
    if(ZSTD_isError(n))throw std::runtime_error("zstd compress");
    b.resize(n);return b;
}
Bytes expand(View in,S limit){
    const Byte magic[]={0x28,0xb5,0x2f,0xfd};
    req(in.size()>=4&&eq(in.first(4),magic),"Zstd magic");
    auto f=ZSTD_findFrameCompressedSize(in.data(),in.size());
    req(!ZSTD_isError(f)&&f==in.size(),"Zstd framing");
    auto n=ZSTD_getFrameContentSize(in.data(),in.size());
    req(n<=limit,"Zstd size");req(ZSTD_getDictID_fromFrame(in.data(),in.size())==0,"Zstd dictionary");
    budget(in.size()>=6,"Zstd window header");
    if(!(in[4]&32)){auto wd=in[5];auto base=std::uint64_t(1)<<(10+(wd>>3));
        budget(base+(base/8)*(wd&7)<=8u<<20,"Zstd window profile");}
    Bytes out(static_cast<S>(n));Byte dummy=0;
    auto r=ZSTD_decompress(out.empty()?&dummy:out.data(),out.size(),in.data(),in.size());
    req(!ZSTD_isError(r)&&r==n,"Zstd expansion");return out;
}
struct Wheel{
    U W; std::vector<U> R; std::vector<int> ranks;
    Wheel(U w,const std::optional<Int>& N):W(w),ranks(w,-1){
        req(w>=1&&w<=MAX_W,"wheel");
        U nr=N?(*N%w).convert_to<U>():0;
        for(U r=0;r<w;++r)if(std::gcd(r,w)==1&&(!N||std::gcd((nr+w-r)%w,w)==1)){
            ranks[r]=static_cast<int>(R.size());R.push_back(r);}
        req(!R.empty(),"empty wheel");
    }
    U residue(const Int& x)const{return (x%W).convert_to<U>();}
    Int coordinate(const Int& x,U j)const{return (x/W)*R.size()+j;}
    Int value(const Int& u)const{return (u/R.size())*W+R[(u%R.size()).convert_to<S>()];}
};
bool lower(const Int& x,const std::optional<Int>& N){return x>=0&&x<=MAX&&(!N||2*x<*N);}
struct Entry{Int key; S count,mode,length,prefix,start;std::vector<U> os;};
struct Archive{
    U W=0,B=0;S count=0;Int span=0;std::optional<Int>N;
    std::unique_ptr<Wheel>wheel; std::vector<Int> ex;std::vector<Entry> es;
    View wire; bool eager; S cache_limit; mutable S block_reads=0;
    mutable std::list<std::pair<S,std::vector<U>>> cache;
    mutable std::vector<U> scratch;
    explicit Archive(View bytes,bool eager_mode=true,S cache_blocks=1):wire(bytes),eager(eager_mode),cache_limit(cache_blocks){
        req(cache_blocks<=32,"cache blocks");
        budget(bytes.size()<=FILE_MAX,"file profile");req(bytes.size()>=70,"short file");
        View body=bytes.first(bytes.size()-32);req(eq(sha(body),bytes.last(32)),"outer digest");
        Cursor c{body};req(eq(c.take(5),MAGIC),"magic");Byte flag=c.byte();req(flag<2,"flag");
        W=static_cast<U>(c.small(MAX_W));B=static_cast<U>(c.small(MAX_B));req(W&&B,"zero W/B");
        count=c.small(100000000);S ne=c.small(count),nb=c.small(count-ne);span=c.var(MAXPLUS);
        if(flag)N=c.var();
        auto digest=c.take(32);wheel=std::make_unique<Wheel>(W,N);
        req(ne+4*nb<=body.size()-c.p,"directory precheck");
        budget(count<=MEMBERS&&ne+nb<=ENTRIES,"member/directory profile");
        Int last=0;
        for(S i=0;i<ne;++i){Int d=c.var();Int x=last+d;
            req((i==0||d>0)&&lower(x,N)&&wheel->ranks[wheel->residue(x)]<0,"exception");ex.push_back(x);last=x;}
        Int next=0;S prefix=0,total=0,work=0;
        for(S i=0;i<nb;++i){
            Int d=c.var(MAXPLUS);req(d>0,"duplicate key");Int key=next+d-1;next=key+1;
            req(key*B<span,"key beyond span");
            S n=c.small(B);req(n>0&&n<=count-ne-prefix,"cardinality");
            S m=c.byte();req(m<4,"mode");S l=c.small(1u<<30);req(l>0&&l<=body.size()-total,"payload length");
            work+=(m<2?(B+7)/8:3*n);budget(work<=RAW_WORK,"raw work profile");
            es.push_back({key,n,m,l,prefix,total,{}});total+=l;prefix+=n;
        }
        req(prefix==count-ne&&((es.empty()&&span==0)||(!es.empty()&&(span-1)/B==es.back().key)),"span/cardinality");
        req(total==body.size()-c.p,"payload total");
        S payload_start=c.p;
        for(auto& e:es)e.start+=payload_start;
        if(eager)for(S i=0;i<es.size();++i)es[i].os=load(i);
        Hash h;start_hash(h,N);S n=0;Int prev=-1;
        each([&](const Int& x){req(x>prev&&lower(x,N),"decoded order");h.addvar(x);prev=x;++n;});
        req(n==count&&eq(h.finish(),digest),"decoded digest");
    }
    std::vector<U> load(S i)const{
            const auto& e=es[i];View raw=wire.subspan(e.start,e.length);S lim=e.mode<2?(B+7)/8:3*e.count;
            Bytes storage;if(e.mode%2){storage=expand(raw,lim);raw=storage;}
            req(raw.size()<=lim,"raw size");std::vector<U> os;os.reserve(e.count);
            if(e.mode<2){
                req(raw.size()==lim,"bitmap length");
                for(S j=0;j<raw.size();++j){unsigned v=raw[j];while(v){
                    U o=static_cast<U>(8*j+std::countr_zero(v));req(o<B&&os.size()<e.count,"bitmap padding/count");
                    os.push_back(o);v&=v-1;}}
            }else{
                Cursor a{raw};S acc=0;
                for(S j=0;j<e.count;++j){S d=a.small(B);req(d>0&&d<=B-acc,"delta range");acc+=d;os.push_back(static_cast<U>(acc-1));}
                req(a.p==raw.size(),"delta trailing");
            }
            req(os.size()==e.count&&!os.empty(),"block count");
            Int end=e.key*B+os.back();
            req(end<span&&(i+1!=es.size()||end+1==span)&&lower(wheel->value(end),N),"block final");
        ++block_reads;return os;
    }
    const std::vector<U>& offsets(S i)const{
        if(eager)return es[i].os;
        if(!cache_limit){scratch=load(i);return scratch;}
        for(auto it=cache.begin();it!=cache.end();++it)if(it->first==i){
            cache.splice(cache.begin(),cache,it);return cache.front().second;}
        // Evict before allocating the next cached block.
        if(cache.size()==cache_limit)cache.pop_back();
        cache.emplace_front(i,load(i));return cache.front().second;
    }
    S resident_offset_count()const{
        S n=0;if(eager){for(auto& e:es)n+=e.os.capacity();}
        else{n=scratch.capacity();for(auto& x:cache)n+=x.second.capacity();}
        return n;
    }
    template<class F> void each(F f)const{
        S j=0;
        for(S i=0;i<es.size();++i){
            const auto& e=es[i];const auto& os=offsets(i);
            Int base=e.key*B;
            // Checked small-coordinate path. Larger integers retain exact multiprecision arithmetic.
            bool small=base<=std::numeric_limits<std::uint64_t>::max()-B &&
                       base+B<=Int((std::numeric_limits<std::uint64_t>::max()-(W-1))/W)*wheel->R.size();
            auto b=small?base.convert_to<std::uint64_t>():0;
            for(U o:os){
                Int x;
                if(small){auto u=b+o; x=(u/wheel->R.size())*std::uint64_t(W)+wheel->R[u%wheel->R.size()];}
                else x=wheel->value(base+o);
                while(j<ex.size()&&ex[j]<x)f(ex[j++]);
                f(x);
            }
        }
        while(j<ex.size())f(ex[j++]);
    }
    S regular_rank(const Int& x)const{
        if(x<=0)return 0;
        U r=wheel->residue(x);S j=std::lower_bound(wheel->R.begin(),wheel->R.end(),r)-wheel->R.begin();
        Int u=wheel->coordinate(x,static_cast<U>(j)),k=u/B;U o=(u%B).convert_to<U>();
        auto i=std::lower_bound(es.begin(),es.end(),k,[](const Entry& e,const Int& k){return e.key<k;});
        if(i==es.end())return count-ex.size();
        if(i->key!=k||o==0)return i->prefix;
        const auto& os=offsets(static_cast<S>(i-es.begin()));
        return i->prefix+(std::lower_bound(os.begin(),os.end(),o)-os.begin());
    }
    S rank(const Int& x)const{return regular_rank(x)+(std::lower_bound(ex.begin(),ex.end(),x)-ex.begin());}
    bool contains(const Int& x)const{
        if(x<0||x>MAX)return false;
        int j=wheel->ranks[wheel->residue(x)];if(j<0)return std::binary_search(ex.begin(),ex.end(),x);
        Int u=wheel->coordinate(x,static_cast<U>(j)),k=u/B;U o=(u%B).convert_to<U>();
        auto i=std::lower_bound(es.begin(),es.end(),k,[](const Entry& e,const Int& k){return e.key<k;});
        if(i==es.end()||i->key!=k)return false;
        const auto& os=offsets(static_cast<S>(i-es.begin()));return std::binary_search(os.begin(),os.end(),o);
    }
    Int select(S k)const{
        req(k<count,"select ordinal");S lo=0,hi=ex.size();
        while(lo<hi){S i=lo+(hi-lo)/2,pos=regular_rank(ex[i])+i;if(pos==k)return ex[i];if(pos<k)lo=i+1;else hi=i;}
        k-=lo;
        auto it=std::upper_bound(es.begin(),es.end(),k,[](S k,const Entry&e){return k<e.prefix;});
        req(it!=es.begin(),"select directory");--it;
        return wheel->value(it->key*B+offsets(static_cast<S>(it-es.begin())).at(k-it->prefix));
    }
};
Bytes encode(const std::vector<Int>& xs,U W,U B,const std::optional<Int>&N,int level){
    req(W>=1&&W<=MAX_W&&B>=1&&B<=MAX_B&&level>=1&&level<=19,"encoder options");
    budget(xs.size()<=MEMBERS,"member profile");req(!N||(*N>=0&&*N<=MAX),"sum domain");
    Wheel w(W,N);Bytes directory,payload,exceptions;S ne=0,nb=0,work=0;
    Int prev=-1,lastEx=0,key=0,next=0,span=0;std::vector<U>os;Hash h;start_hash(h,N);
    auto flush=[&](){
        if(os.empty())return;
        Bytes bitmap((B+7)/8),delta;S acc=0;
        for(U o:os){bitmap[o/8]|=Byte(1u<<(o%8));append(delta,uv(Int(o)+1-acc));acc=S(o)+1;}
        std::array<Bytes,4> p{bitmap,compress(bitmap,level),delta,compress(delta,level)};
        S mode=0;for(S m=1;m<4;++m)if(p[m].size()+varsize(p[m].size())<p[mode].size()+varsize(p[mode].size()))mode=m;
        work+=(mode<2?(B+7)/8:3*os.size());budget(work<=RAW_WORK,"raw work profile");
        append(directory,uv(key+1-next));append(directory,uv(os.size()));directory.push_back(Byte(mode));
        append(directory,uv(p[mode].size()));append(payload,p[mode]);next=key+1;++nb;os.clear();
        budget(ne+nb<=ENTRIES&&payload.size()<=FILE_MAX,"directory/file profile");
    };
    for(const Int& x:xs){
        req(lower(x,N)&&x>prev,"noncanonical input");prev=x;h.addvar(x);
        int j=w.ranks[w.residue(x)];
        if(j<0){append(exceptions,uv(x-lastEx));lastEx=x;++ne;budget(ne+nb<=ENTRIES,"exception profile");continue;}
        Int u=w.coordinate(x,static_cast<U>(j)),k=u/B;
        if(!os.empty()&&key!=k)flush();
        key=k;os.push_back((u%B).convert_to<U>());span=u+1;
    }
    flush();
    Bytes out(MAGIC.begin(),MAGIC.end());out.push_back(Byte(N.has_value()));
    for(const Int& v:std::vector<Int>{W,B,xs.size(),ne,nb,span})append(out,uv(v));
    if(N)append(out,uv(*N));
    append(out,h.finish());append(out,exceptions);append(out,directory);append(out,payload);
    budget(out.size()+32<=FILE_MAX,"encoded file profile");auto digest=sha(out);append(out,digest);return out;
}
Int decimal(const std::string& s){
    req(!s.empty()&&s.size()<=80,"decimal size");S i=s[0]=='-'?1:0;req(i<s.size(),"decimal");
    Int n=0;for(;i<s.size();++i){req(s[i]>='0'&&s[i]<='9',"decimal digit");n=n*10+(s[i]-'0');}
    return s[0]=='-'?-n:n;
}
S arg(const char*s,S m){Int n=decimal(s);req(n>=0&&n<=m,"argument range");return n.convert_to<S>();}
Bytes read_file(const char* p){
    req(std::filesystem::is_regular_file(p),"regular file required");
    auto n=std::filesystem::file_size(p);budget(n<=FILE_MAX,"file profile");
    std::ifstream in(p,std::ios::binary);if(!in)throw std::runtime_error("open input");
    Bytes b(static_cast<S>(n));in.read(reinterpret_cast<char*>(b.data()),b.size());
    if(!in||in.peek()!=EOF)throw std::runtime_error("input changed");
    return b;
}
void write_file(const char*p,View b){
    std::ofstream out(p,std::ios::binary|std::ios::trunc);out.write(reinterpret_cast<const char*>(b.data()),b.size());if(!out)throw std::runtime_error("write");
}
int main(int argc,char**argv){
    try{
        std::ios::sync_with_stdio(false);std::cin.tie(nullptr);
        req(argc>=3,"usage: prmc-native decode|verify|query FILE; encode INPUT OUTPUT W B [N|-] [LEVEL]");
        std::string cmd=argv[1];
        if(cmd=="encode"){
            req(argc>=6&&argc<=8,"encode arguments");std::ifstream in(argv[2]);if(!in)throw std::runtime_error("open values");
            std::vector<Int> xs;std::string s;while(std::getline(in,s)){xs.push_back(decimal(s));budget(xs.size()<=MEMBERS,"input count");}
            if(!in.eof())throw std::runtime_error("input read");
            std::optional<Int>N;if(argc>=7&&std::string(argv[6])!="-")N=decimal(argv[6]);
            auto b=encode(xs,static_cast<U>(arg(argv[4],MAX_W)),static_cast<U>(arg(argv[5],MAX_B)),N,argc==8?static_cast<int>(arg(argv[7],19)):3);
            Archive a(b);write_file(argv[3],b);std::cout<<b.size()<<'\n';return 0;
        }
        bool lazy=cmd.ends_with("-lazy");
        if(lazy)cmd.resize(cmd.size()-5);
        req(argc==(lazy?4:3),"decode arguments");
        S cache_blocks=lazy?arg(argv[3],32):1;
        auto start=std::chrono::steady_clock::now();auto b=read_file(argv[2]);Archive a(b,!lazy,cache_blocks);
        auto ns=std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now()-start).count();
        if(cmd=="verify"){std::cout<<a.count<<" "<<ns<<'\n';return 0;}
        if(cmd=="stats"){std::cout<<a.count<<" "<<b.size()<<" "<<a.resident_offset_count()*sizeof(U)<<" "<<a.block_reads<<'\n';return 0;}
        if(cmd=="decode"){
            if(a.N)std::cout<<"pair "<<*a.N<<'\n';else std::cout<<"set\n";
            a.each([](const Int& x){std::cout<<x<<'\n';});
        }else if(cmd=="query"){
            std::string op,s;while(std::cin>>op>>s){Int x=decimal(s);
                if(op=="contains")std::cout<<a.contains(x)<<'\n';
                else if(op=="rank")std::cout<<a.rank(x)<<'\n';
                else if(op=="select"){req(x>=0&&x<a.count,"ordinal");std::cout<<a.select(x.convert_to<S>())<<'\n';}
                else throw Invalid("query operation");}
            if(!std::cin.eof())throw Invalid("query syntax");
        }else throw Invalid("command");
        if(!std::cout)throw std::runtime_error("output");
        return 0;
    }catch(const Limit&e){std::cerr<<"ResourceLimit: "<<e.what()<<'\n';return 3;}
    catch(const Invalid&e){std::cerr<<"NativeReject: "<<e.what()<<'\n';return 2;}
    catch(const std::exception&e){std::cerr<<"Unavailable: "<<e.what()<<'\n';return 4;}
}
