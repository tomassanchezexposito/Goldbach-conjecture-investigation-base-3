// Matched native benchmark, exact PRMC v1 code from stage 06.2.
#define main prmc_cli_main
#include "../../src/prmc/native/prmc.cpp"
#undef main
#include <roaring/roaring.h>
#include <sdsl/sd_vector.hpp>
#include <sstream>
#include <sys/resource.h>
using L=uint64_t;
using Clock=std::chrono::steady_clock;
double elapsed(Clock::time_point t){return std::chrono::duration<double,std::milli>(Clock::now()-t).count();}
L rss(const std::string& field){
    std::ifstream f("/proc/self/status");std::string line;
    while(std::getline(f,line))if(line.starts_with(field+":")){std::istringstream s(line.substr(field.size()+1));L n;s>>n;return n;}
    throw std::runtime_error("RSS unavailable");
}
// VmHWM describes this post-exec address space; ru_maxrss may inherit the fork parent high water.
L hwm(){return rss("VmHWM");}
void put64(Bytes& b,L n){for(int i=0;i<8;i++){b.push_back(Byte(n&255));n>>=8;}}
L get64(Cursor& c){L v=0;for(int i=0;i<8;i++)v|=L(c.byte())<<(8*i);return v;}
std::vector<U> load_u32(const char* p){
    auto b=read_file(p);req(b.size()%4==0,"u32 size");std::vector<U> xs;xs.reserve(b.size()/4);
    for(S i=0;i<b.size();i+=4)xs.push_back(U(b[i])|(U(b[i+1])<<8)|(U(b[i+2])<<16)|(U(b[i+3])<<24));
    req(!xs.empty()&&std::is_sorted(xs.begin(),xs.end())&&std::adjacent_find(xs.begin(),xs.end())==xs.end(),"dataset");
    return xs;
}
struct Baseline {
    bool roaring; U W; L anchor,count,reg,span; std::optional<Int>N;
    Wheel wheel; std::vector<U> ex;
    std::unique_ptr<roaring_bitmap_t,decltype(&roaring_bitmap_free)> rb{nullptr,roaring_bitmap_free};
    sdsl::sd_vector<> ef;
    sdsl::sd_vector<>::rank_1_type er;
    sdsl::sd_vector<>::select_1_type es;
    Bytes wire; Bytes digest;
    static Bytes build(const std::vector<U>& xs,bool roaring,U W,const std::optional<Int>&N){
        Wheel w(W,N);std::vector<U> a,ex;L anchor=0;
        Hash hash;start_hash(hash,N);
        for(U x:xs){req(lower(Int(x),N),"pair domain");hash.addvar(Int(x));int j=w.ranks[x%W];
            if(j<0)ex.push_back(x);else{L u=L(x/W)*w.R.size()+j;if(a.empty())anchor=u;a.push_back(U(u-anchor));}}
        req(!a.empty(),"baseline no regular members");
        std::string payload;
        if(roaring){
            std::unique_ptr<roaring_bitmap_t,decltype(&roaring_bitmap_free)> r(roaring_bitmap_of_ptr(a.size(),a.data()),roaring_bitmap_free);
            req(bool(r),"roaring allocate");roaring_bitmap_run_optimize(r.get());
            payload.resize(roaring_bitmap_portable_size_in_bytes(r.get()));
            req(roaring_bitmap_portable_serialize(r.get(),payload.data())==payload.size(),"roaring serialize");
        }else{
            sdsl::sd_vector_builder builder(L(a.back())+1,a.size());for(U u:a)builder.set(u);
            sdsl::sd_vector<> v(builder);std::ostringstream s(std::ios::binary|std::ios::out);v.serialize(s);payload=s.str();
        }
        // Actual wrapper (not an estimated allowance): method, wheel, N, count,
        // exceptions, anchor, span, payload size, decoded digest, outer digest.
        Bytes b{66,48,54,51,Byte(roaring),Byte(N.has_value())};
        for(L v:{L(W),N?N->convert_to<L>():0,L(xs.size()),L(ex.size()),anchor,L(a.back())+1,L(payload.size())})put64(b,v);
        append(b,hash.finish());for(U x:ex)for(int i=0;i<4;i++)b.push_back(Byte(x>>(8*i)));
        append(b,View(reinterpret_cast<const Byte*>(payload.data()),payload.size()));
        append(b,sha(b));return b;
    }
    Baseline(Bytes data,bool mode,U w,std::optional<Int> n):roaring(mode),W(w),anchor(0),count(0),reg(0),span(0),N(n),wheel(w,n),wire(std::move(data)){
        req(wire.size()>=126,"baseline header");
        auto body=View(wire).first(wire.size()-32);req(eq(sha(body),View(wire).last(32)),"outer digest");
        Cursor c{body};const Byte m[]={66,48,54,51,Byte(roaring),Byte(N.has_value())};req(eq(c.take(6),m),"baseline magic");
        req(get64(c)==W&&get64(c)==(N?N->convert_to<L>():0),"metadata");
        count=get64(c);L ne=get64(c);anchor=get64(c);span=get64(c);L len=get64(c);req(ne<count,"ne");reg=count-ne;
        auto d=c.take(32);digest.assign(d.begin(),d.end());
        for(L i=0;i<ne;i++){auto v=c.take(4);ex.push_back(U(v[0])|(U(v[1])<<8)|(U(v[2])<<16)|(U(v[3])<<24));}
        auto p=c.take(len);req(c.p==body.size(),"payload framing");
        if(roaring){rb.reset(roaring_bitmap_portable_deserialize_safe(reinterpret_cast<const char*>(p.data()),p.size()));req(bool(rb)&&roaring_bitmap_get_cardinality(rb.get())==reg,"roaring open");}
        else {std::string s(reinterpret_cast<const char*>(p.data()),p.size());std::istringstream in(s,std::ios::binary|std::ios::in);ef.load(in);req(ef.size()==span,"ef span");er.set_vector(&ef);es.set_vector(&ef);req(er(span)==reg,"ef count");}
    }
    L value(L u)const{u+=anchor;return (u/wheel.R.size())*W+wheel.R[u%wheel.R.size()];}
    L regsel(L k)const{if(rb){U v=0;req(roaring_bitmap_select(rb.get(),U(k),&v),"select");return value(v);}return value(es(k+1));}
    L rr(L x)const{L u=(x/W)*wheel.R.size()+(std::lower_bound(wheel.R.begin(),wheel.R.end(),x%W)-wheel.R.begin());
        if(u<=anchor)return 0;u-=anchor;if(u>=span)return reg;
        return rb?roaring_bitmap_rank(rb.get(),U(u-1)):er(u);}
    L rank(L x)const{return rr(x)+(std::lower_bound(ex.begin(),ex.end(),x)-ex.begin());}
    bool contains(L x)const{if(x>UINT32_MAX)return false;int j=wheel.ranks[x%W];if(j<0)return std::binary_search(ex.begin(),ex.end(),x);
        L u=(x/W)*wheel.R.size()+j;if(u<anchor||u-anchor>=span)return false;u-=anchor;
        return rb?roaring_bitmap_contains(rb.get(),U(u)):ef[u];}
    L select(L k)const{L lo=0,hi=ex.size();while(lo<hi){L i=lo+(hi-lo)/2,pos=rr(ex[i])+i;if(pos==k)return ex[i];if(pos<k)lo=i+1;else hi=i;}return regsel(k-lo);}
    template<class F> void each(F f)const{
        S j=0;
        auto emit=[&](L x){while(j<ex.size()&&ex[j]<x)f(ex[j++]);f(x);};
        if(rb){roaring_uint32_iterator_t it;roaring_init_iterator(rb.get(),&it);while(it.has_value){emit(value(it.current_value));roaring_advance_uint32_iterator(&it);}}
        else for(L i=0;i<reg;i++)emit(regsel(i));
        while(j<ex.size())f(ex[j++]);
    }
    void verify()const{
        Hash h;start_hash(h,N);L n=0,prev=0;each([&](L x){req(x<=UINT32_MAX&&(!n||prev<x)&&lower(Int(x),N),"order");h.addvar(Int(x));prev=x;n++;});
        req(n==count&&eq(h.finish(),digest),"decoded digest");
    }
};
struct Query{int op;L x,expected;};
std::vector<Query> queries(const char* file){std::ifstream f(file);std::vector<Query> v;Query q{};while(f>>q.op>>q.x>>q.expected)v.push_back(q);req(f.eof()&&!v.empty(),"queries");return v;}
template<class C,class R,class T,class Scan>
void measure(C contains,R rank,T select,Scan scan,const std::vector<Query>& qs,L count,double open_ms,L resident,L before,L bytes){
    // Verification and output comparison are not part of the individual query timers.
    std::array<double,4> times{};std::array<L,4> counts{};
    for(auto& q:qs){auto t=Clock::now();L got=q.op<2?L(contains(q.x)):q.op==2?L(rank(q.x)):L(select(q.x));times[q.op]+=elapsed(t)*1e6;counts[q.op]++;req(got==q.expected,"query mismatch");}
    L checksum=0,n=0;auto t=Clock::now();scan([&](L x){checksum=checksum*1099511628211ULL+x;n++;});double scan_ms=elapsed(t);req(n==count,"scan count");
    std::cout<<bytes<<","<<open_ms<<","<<before<<","<<resident<<","<<rss("VmRSS")<<","<<hwm()<<","<<scan_ms<<","<<checksum;
    for(int i=0;i<4;i++){req(counts[i]>0,"query group");std::cout<<","<<times[i]/counts[i];}std::cout<<"\n";
}
// Untimed independent, byte-for-byte comparison of every decoded value.
// No source array is retained during the timed open, query or scan.
template<class Scan> void exact_scan(const char* path,Scan scan){
    std::ifstream f(path,std::ios::binary);req(bool(f),"open exact oracle");
    scan([&](L x){
        std::array<Byte,4> v{};f.read(reinterpret_cast<char*>(v.data()),4);
        req(bool(f),"exact oracle truncated");
        U n=U(v[0])|(U(v[1])<<8)|(U(v[2])<<16)|(U(v[3])<<24);
        req(x==n,"exact sequence mismatch");
    });
    req(f.peek()==EOF&&f.eof(),"exact oracle extra values");
}
int main(int argc,char** argv){
    try{
        req(argc==8||argc==9,"build/access METHOD W N INPUT OUTPUT_OR_QUERIES CACHE [ORIGINAL]");
        std::string phase=argv[1],method=argv[2];U W=std::stoul(argv[3]);std::optional<Int>N;if(std::string(argv[4])!="-")N=decimal(argv[4]);
        bool native=method=="prmc",roaring=method=="roaring";req(native||roaring||method=="ef","method");
        if(phase=="build"){
            auto xs=load_u32(argv[5]);L before=rss("VmRSS");auto t=Clock::now();Bytes b;
            if(native){std::vector<Int> v;v.reserve(xs.size());for(U x:xs)v.emplace_back(x);b=encode(v,W,65536,N,3);}
            else b=Baseline::build(xs,roaring,W,N);
            double ms=elapsed(t);write_file(argv[6],b);std::cout<<b.size()<<","<<ms<<","<<before<<","<<rss("VmRSS")<<","<<hwm()<<"\n";
        }else{
            req(phase=="access"&&argc==9,"phase/oracle");auto qs=queries(argv[6]);L before=rss("VmRSS");auto t=Clock::now();auto b=read_file(argv[5]);L bytes=b.size();
            if(native){int cache=std::stoi(argv[7]);Archive a(b,cache<0,cache<0?1:cache);double ms=elapsed(t);L resident=rss("VmRSS");
                measure([&](L x){return a.contains(Int(x));},[&](L x){return a.rank(Int(x));},[&](L k){return a.select(k).convert_to<L>();},[&](auto f){a.each([&](const Int& x){f(x.convert_to<L>());});},qs,a.count,ms,resident,before,bytes);
                exact_scan(argv[8],[&](auto f){a.each([&](const Int& x){f(x.convert_to<L>());});});}
            else{Baseline a(std::move(b),roaring,W,N);a.verify();double ms=elapsed(t);L resident=rss("VmRSS");
                measure([&](L x){return a.contains(x);},[&](L x){return a.rank(x);},[&](L k){return a.select(k);},[&](auto f){a.each(f);},qs,a.count,ms,resident,before,bytes);
                exact_scan(argv[8],[&](auto f){a.each(f);});}
        }
    }catch(const std::exception& e){std::cerr<<e.what()<<"\n";return 1;}
}
