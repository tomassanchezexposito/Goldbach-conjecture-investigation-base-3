#include <algorithm>
#include <array>
#include <bitset>
#include <chrono>
#include <cstdint>
#include <ctime>
#include <iostream>
#include <numeric>
#include <random>
#include <stdexcept>
#include <string>
#include <vector>
using U=uint64_t; using W=__uint128_t;
extern "C" { struct Result{U p,q,tested,roots;unsigned status,wheel;}; Result solve64(U,unsigned,U,int,int); U root128(U,U); int prime64(U); }
constexpr U BUDGET=20000; constexpr unsigned PERIOD=420, MOD=840;
struct Out {unsigned status=2; U p=0,q=0,work=0;}; // 0 no admissible pair, 1 found, 2 inconclusive
U root(W x){return root128(U(x>>64),U(x));}
/* Internal declaration: defined by list10lib.cpp after this file is included.
 * Compile the intended native_app.cpp translation unit, not this fragment alone. */
static bool validate(const std::vector<U>& v,bool segmented);
struct List {
 const std::vector<U> v; std::array<bool,MOD> occ{}; std::array<std::vector<unsigned>,MOD> tables; std::array<bool,MOD> ready{}; std::array<std::vector<unsigned>,MOD> fast_tables; bool fast_ready=false;
 explicit List(std::vector<U> a,bool fast=false):v(std::move(a)){if(!validate(v,fast))throw std::runtime_error("invalid list");for(U x:v)occ[x%MOD]=true;}
 bool has(U x)const{return std::binary_search(v.begin(),v.end(),x);}
 void prepare_fast(){if(fast_ready)return; std::array<std::bitset<PERIOD>,MOD> mask{}; std::vector<unsigned> occupied; for(unsigned p=1;p<MOD;p+=2)if(occ[p])occupied.push_back(p); for(size_t i=0;i<occupied.size();++i)for(size_t j=i;j<occupied.size();++j){unsigned p=occupied[i],q=occupied[j];unsigned r=p*q%MOD,m=((p+q)%MOD)/2; if((m&1)==(r%4==1))mask[r][m]=true;} for(unsigned r=0;r<MOD;++r)for(unsigned m=0;m<PERIOD;++m)if(mask[r][m])fast_tables[r].push_back(m);fast_ready=true;}
 const std::vector<unsigned>& fast_residues(U M){prepare_fast();return fast_tables[M%MOD];}

 const std::vector<unsigned>& residues(U M){unsigned r=M%MOD;if(ready[r])return tables[r];auto& a=tables[r];for(unsigned m=0;m<PERIOD;++m){if((m&1)!=(M%4==1))continue;for(unsigned p=1;p<MOD;p+=2){unsigned q=(2*m+MOD-p)%MOD;if(occ[p]&&occ[q]&&p*q%MOD==r){a.push_back(m);break;}}}ready[r]=true;return a;}
};
Out accept(U M,U p,U q,const List& L,U work){if(p>q)std::swap(p,q);if(p<2||(W)p*q!=M||!prime64(p)||!prime64(q)||!L.has(p)||!L.has(q))return {0,0,0,work};return {1,p,q,work};}
Out direct(U M,const List& L,U budget){U end=root(M),n=0;for(U p:L.v){if(p>end)break;if(n==budget)return {2,0,0,n};++n;if(M%p==0){auto z=accept(M,p,M/p,L,n);if(z.status==1)return z;}}return {0,0,0,n};}
Out clipped(U M,const List& L,U budget){if(L.v.empty())return {0,0,0,0};U end=root(M),n=0,max=L.v.back(),lower=M/max+(M%max!=0);for(auto it=std::lower_bound(L.v.begin(),L.v.end(),lower);it!=L.v.end()&&*it<=end;++it){U p=*it;if(n==budget)return {2,0,0,n};++n;if(M%p==0){auto z=accept(M,p,M/p,L,n);if(z.status==1)return z;}}return {0,0,0,n};}
Out midpoint(U M,List& L,U budget,bool filtered,bool fast=false){if(!(M&1))return accept(M,2,M/2,L,0);if(prime64(M))return {0,0,0,0};U m=root(M);if((W)m*m<M)++m;U upper=U(((W)M+9)/6);if(m>upper)return {0,0,0,0};std::vector<unsigned> all{0};const auto& a=filtered?(fast?L.fast_residues(M):L.residues(M)):all;if(a.empty())return {0,0,0,0};U w=filtered?PERIOD:1;unsigned idx=std::lower_bound(a.begin(),a.end(),m%w)-a.begin();if(idx==a.size()){m+=w-m%w+a[0];idx=0;}else m+=a[idx]-m%w;U n=0;while(m<=upper){if(n==budget)return {2,0,0,n};++n;W delta=(W)m*m-M;U d=root(delta);if((W)d*d==delta&&m>d&&m-d>=3){return accept(M,m-d,m+d,L,n); // Any nontrivial split of a semiprime is its unique prime pair.
}unsigned next=(idx+1)%a.size();m+=next?a[next]-a[idx]:w+a[0]-a[idx];idx=next;}return {0,0,0,n};}
Out hybrid(U M,const List& L,U budget){Result r=solve64(M,420,budget,1,1);if(r.status==4)return {2,0,0,r.tested};if(r.status==1)return accept(M,r.p,r.q,L,r.tested);return {0,0,0,r.tested};}
// Brent-style methods are not claimed here: simple Floyd rho with bounded modular steps.
Out rho(U M,const List& L,U budget){if(!(M&1))return accept(M,2,M/2,L,0);if(prime64(M))return {0,0,0,0};U n=0;for(U c=1;c<=16&&n<budget;++c){U x=2,y=2;auto f=[&](U a){return U(((W)a*a+c)%M);};while(n<budget){x=f(x);y=f(f(y));++n;U g=std::gcd(x>y?x-y:y-x,M);if(g==1)continue;if(g==M)break;return accept(M,g,M/g,L,n);}}return {2,0,0,n};}
Out solve(unsigned mode,U M,List& L,U b){switch(mode){case 0:return hybrid(M,L,b);case 1:return direct(M,L,b);case 2:return midpoint(M,L,b,true);case 3:return midpoint(M,L,b,false);case 4:return rho(M,L,b);case 6:return midpoint(M,L,b,true,true);case 7:return clipped(M,L,b);case 8:{if(L.v.empty())return {0,0,0,0};U max=L.v.back(),lo=M/max+(M%max!=0),hi=root(M);auto a=std::lower_bound(L.v.begin(),L.v.end(),lo),z=std::upper_bound(L.v.begin(),L.v.end(),hi);return (lo>hi||z-a<=2048)?clipped(M,L,b):midpoint(M,L,b,true,true);} default: // fixed policy: small eligible list -> direct; otherwise baseline hybrid
 return std::upper_bound(L.v.begin(),L.v.end(),root(M))-L.v.begin()<=2048?direct(M,L,b):hybrid(M,L,b);}}
struct Fixture{U M,p,q;bool expected;};
void verify(const Out& o,const Fixture& f){if(o.work>BUDGET||o.status>2||(o.status==1&&(!f.expected||o.p!=f.p||o.q!=f.q))||(o.status==0&&f.expected)||(o.status!=1&&(o.p||o.q)))throw std::runtime_error("oracle disagreement");}
int main(int argc,char**argv){try{if(argc>1&&std::string(argv[1])=="regress"){
 U checks=0;std::vector<U> primes;for(U i=2;i<=1200;++i)if(prime64(i))primes.push_back(i);
 for(unsigned k=0;k<5;++k){std::vector<U> v;for(U p:primes)if(k==0||(p+k)%5<k)v.push_back(p);List L(v); for(U r=1;r<MOD;r+=2)if(L.residues(r)!=L.fast_residues(r))throw std::runtime_error("all odd residue tables mismatch");for(U M=4;M<=1200;++M){U p=0,q=0;for(U a=2;a<=M/a;++a)if(M%a==0){U b=M/a;auto trial=[](U x){if(x<2)return false;for(U d=2;d<=x/d;++d)if(x%d==0)return false;return true;};if(trial(a)&&trial(b)){p=a;q=b;}break;}Fixture f{M,p,q,p&&L.has(p)&&L.has(q)};for(unsigned mode=0;mode<9;++mode){auto o=solve(mode,M,L,BUDGET);verify(o,f);if(mode!=4&&o.status==2)throw std::runtime_error("unexpected limit");++checks;}}}
 std::cout<<"regression_checks="<<checks<<"\n";return 0;}
 unsigned count,n;std::cin>>count>>n;std::vector<U> v(count);for(auto& x:v)std::cin>>x;std::vector<Fixture> fs(n);for(auto& f:fs){std::cin>>f.M>>f.p>>f.q>>f.expected;if(!std::cin||f.M<4||(W)f.p*f.q!=f.M||!prime64(f.p)||!prime64(f.q))throw std::runtime_error("bad fixture");} auto liststart=std::chrono::steady_clock::now();List L(std::move(v));std::cerr<<"list_preparation_ns="<<std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now()-liststart).count()<<'\n';for(auto& f:fs)if(f.expected!=(L.has(f.p)&&L.has(f.q)))throw std::runtime_error("bad label");
 const char* names[]={"hybrid","direct","residue","fermat","rho","adaptive","fast_residue","clipped","adaptive6"};unsigned rounds=argc>1?std::stoul(argv[1]):15;std::mt19937 gen(20261229);std::array<unsigned,9> order{0,1,2,3,4,5,6,7,8};
 // Cold table preparation measured separately; no unknown factors used by the selector.
 auto cstart=std::chrono::steady_clock::now();for(auto& f:fs)if(f.M&1)L.residues(f.M);auto cold=std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now()-cstart).count();std::cerr<<"residue_preparation_ns="<<cold<<'\n';
 auto faststart=std::chrono::steady_clock::now();L.prepare_fast();std::cerr<<"fast_preparation_ns="<<std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now()-faststart).count()<<'\n';
 size_t old_capacity=0,fast_capacity=0; for(auto& a:L.tables)old_capacity+=a.capacity()*sizeof(unsigned); for(auto& a:L.fast_tables)fast_capacity+=a.capacity()*sizeof(unsigned); std::cerr<<"old_table_payload_capacity_bytes="<<old_capacity<<"\nfast_table_payload_capacity_bytes="<<fast_capacity<<"\nfast_temporary_mask_bytes="<<sizeof(std::array<std::bitset<PERIOD>,MOD>)<<"\n";
 for(auto& f:fs)if((f.M&1)&&L.residues(f.M)!=L.fast_residues(f.M))throw std::runtime_error("table mismatch");
 // Preflight every output. Cache warm-up is outside timing, explicitly reported.
 for(unsigned mode:order)for(auto& f:fs)verify(solve(mode,f.M,L,BUDGET),f);
 for(auto& f:fs){auto a=direct(f.M,L,0);if(a.work!=0||a.status==1)throw std::runtime_error("zero budget");}
 std::cout<<"round,method,wall_ns,cpu_ns,found,no_pair,limit,work\n";for(unsigned r=0;r<rounds;++r){std::shuffle(order.begin(),order.end(),gen);for(unsigned mode:order){std::vector<Out> out(fs.size());auto cpu=std::clock();auto start=std::chrono::steady_clock::now();for(size_t i=0;i<fs.size();++i)out[i]=solve(mode,fs[i].M,L,BUDGET);auto ns=std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now()-start).count();auto cpu_ns=uint64_t((std::clock()-cpu)*1e9/CLOCKS_PER_SEC);unsigned ok=0,no=0,lim=0;U work=0;for(size_t i=0;i<fs.size();++i){verify(out[i],fs[i]);ok+=out[i].status==1;no+=out[i].status==0;lim+=out[i].status==2;work+=out[i].work;std::cerr<<r<<','<<names[mode]<<','<<i<<','<<out[i].status<<','<<out[i].p<<','<<out[i].q<<','<<out[i].work<<'\n';}std::cout<<r<<','<<names[mode]<<','<<ns<<','<<cpu_ns<<','<<ok<<','<<no<<','<<lim<<','<<work<<'\n';}}return 0;}catch(const std::exception& e){std::cerr<<e.what()<<'\n';return 2;}}
