#include <algorithm>
#include <array>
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
extern "C" {struct Result{U p,q,tested,roots;unsigned status,wheel;};Result solve64(U,unsigned,U,int,int);U root128(U,U);int prime64(U);}
struct Out{U p=0,q=0,midpoints=0,evals=0,gcds=0;};
constexpr U MID_CAP=20000, RHO_CAP=200000, PORT_CAP=128;
U root(W n){return root128(U(n>>64),U(n));}
U diff(U a,U b){return a>b?a-b:b-a;}
void accept(Out& o,U M,U p){if(p<=1||p>=M||M%p)throw std::runtime_error("invalid factor");o.p=std::min(p,M/p);o.q=std::max(p,M/p);}
Out fermat(U M,U cap=MID_CAP){Out o;if(!(M&1)){accept(o,M,2);return o;}U m=root(M);if((W)m*m<M)++m;U top=U(((W)M+9)/6);for(;m<=top&&o.midpoints<cap;++m){++o.midpoints;W delta=(W)m*m-M;U d=root(delta);if((W)d*d==delta&&m-d>=3){accept(o,M,m-d);return o;}}return o;}
Out hybrid(U M,U cap){auto r=solve64(M,420,cap,1,1);Out o;o.midpoints=r.tested;if(r.status==1)accept(o,M,r.p);else if(r.status!=4)throw std::runtime_error("hybrid semiprime state");return o;}
// All f evaluations are counted, including restarts and Brent recovery. Limits are not time-equivalent to midpoint limits.
Out rho(U M,bool brent){Out o;if(!(M&1)){accept(o,M,2);return o;}if(M%3==0){accept(o,M,3);return o;}
 for(U c=1;c<=16&&o.evals<RHO_CAP;++c){U y=2+c,x=y,g=1;auto f=[&](U& v){if(o.evals==RHO_CAP)return false;v=U(((W)v*v+c)%M);++o.evals;return true;};auto gcd=[&](U a){++o.gcds;return std::gcd(a,M);};
  if(!brent){while(o.evals<RHO_CAP){if(!f(x)||!f(y)||!f(y))break;g=gcd(diff(x,y));if(g>1&&g<M){accept(o,M,g);return o;}if(g==M)break;}continue;}
  U r=1,ys=y,block=0;while(g==1&&o.evals<RHO_CAP){x=y;U a=0;for(;a<r;++a)if(!f(y))break;if(a!=r)break;U k=0;while(k<r&&g==1&&o.evals<RHO_CAP){ys=y;U q=1;block=std::min<U>(64,r-k);U done=0;for(;done<block;++done){if(!f(y))break;q=U((W)q*diff(x,y)%M);}if(done==0)break;block=done;g=gcd(q);k+=done;if(done==0)break;}if(g==1)r*=2;}
  if(g==M){g=1;for(U i=0;i<block&&g==1;++i){if(!f(ys))break;g=gcd(diff(x,ys));}}
  if(g>1&&g<M){accept(o,M,g);return o;}
 }return o;}
Out solve(unsigned m,U M){switch(m){case 0:return fermat(M);case 1:return hybrid(M,MID_CAP);case 2:return rho(M,false);case 3:return rho(M,true);case 4:{Out a=hybrid(M,PORT_CAP);if(a.p)return a;auto b=rho(M,true);b.midpoints=a.midpoints;return b;}
case 5: case 6: case 7:{ // Input-only fixed portfolios; no fixture labels or known factors.
 Out a=fermat(M,m==6?64:8);if(a.p)return a;
 if(m==7){auto h=hybrid(M,32);a.midpoints+=h.midpoints;if(h.p){h.midpoints=a.midpoints;return h;}}
 auto b=rho(M,true);b.midpoints=a.midpoints;return b;
} default:throw std::runtime_error("unknown method");}}
struct Case{U M,p,q;};
void verify(const Out&o,const Case&f,unsigned mode){if((o.p==0)!=(o.q==0)||(o.p&&(o.p!=f.p||o.q!=f.q))||o.evals>RHO_CAP||o.midpoints>(mode==4?PORT_CAP:mode==5?8:mode==6?64:mode==7?40:MID_CAP))throw std::runtime_error("factor oracle disagreement");}
int main(int argc,char**argv){try{unsigned n;if(!(std::cin>>n)||n>10000)throw std::runtime_error("fixture count");std::vector<Case> fs(n);for(auto&f:fs){std::cin>>f.M>>f.p>>f.q;if(!std::cin||f.p>f.q||(W)f.p*f.q!=f.M||!prime64(f.p)||!prime64(f.q))throw std::runtime_error("fixture");}unsigned rounds=argc>1?std::stoul(argv[1]):15;if(!rounds||rounds>1000)throw std::runtime_error("round limit");std::array<unsigned,8> order{0,1,2,3,4,5,6,7};std::mt19937 g(9017);std::cout<<"round,method,wall_ns,cpu_ns,found,limit,midpoints,evals,gcds\n";
 for(unsigned r=0;r<rounds;++r){std::shuffle(order.begin(),order.end(),g);for(unsigned mode:order){std::vector<Out> out(n);auto c=std::clock();auto t=std::chrono::steady_clock::now();for(unsigned i=0;i<n;++i)out[i]=solve(mode,fs[i].M);auto e=std::chrono::steady_clock::now();auto ec=std::clock();U found=0,mp=0,ev=0,gcd=0;for(unsigned i=0;i<n;++i){verify(out[i],fs[i],mode);found+=out[i].p!=0;mp+=out[i].midpoints;ev+=out[i].evals;gcd+=out[i].gcds;std::cerr<<r<<','<<mode<<','<<i<<','<<out[i].p<<','<<out[i].q<<','<<out[i].midpoints<<','<<out[i].evals<<','<<out[i].gcds<<'\n';}std::cout<<r<<','<<mode<<','<<std::chrono::duration_cast<std::chrono::nanoseconds>(e-t).count()<<','<<U((ec-c)*1e9/CLOCKS_PER_SEC)<<','<<found<<','<<n-found<<','<<mp<<','<<ev<<','<<gcd<<'\n'<<std::flush;}}
 return 0;}catch(const std::exception&e){std::cerr<<e.what()<<'\n';return 2;}}
