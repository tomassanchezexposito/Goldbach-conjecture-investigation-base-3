// Reconstructed AR-SIEVE v2. Strict distinct pairs, uint64 domain.
#include <boost/multiprecision/cpp_int.hpp>
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include <chrono>
using U=std::uint64_t;
using Wide=boost::multiprecision::uint128_t;
constexpr std::array<U,6> small{2,3,5,7,11,13};
constexpr std::array<U,7> bases{2,325,9375,28178,450775,9780504,1795265022};
U mul(U a,U b,U n){return static_cast<U>((Wide(a)*b)%n);}
U powmod(U a,U d,U n){U x=1;while(d){if(d&1)x=mul(x,a,n);a=mul(a,a,n);d>>=1;}return x;}
bool prime(U n){
 if(n<2)return false;
 for(U r:small)if(n%r==0)return n==r;
 U d=n-1;unsigned s=0;while(!(d&1)){d>>=1;++s;}
 for(U a:bases){if(a%n==0)continue;U x=powmod(a%n,d,n);if(x==1||x==n-1)continue;
 bool pass=false;for(unsigned i=1;i<s;++i){x=mul(x,x,n);if(x==n-1){pass=true;break;}}if(!pass)return false;}
 return true;
}
U cube(U n){U lo=0,hi=1u<<22;while(hi-lo>1){U m=(lo+hi)/2;if(Wide(m)*m*m<=n)lo=m;else hi=m;}return lo;}
std::vector<U> base_primes(U z){
 std::vector<unsigned char>b(z+1,1);b[0]=0;if(z)b[1]=0;
 for(U r=2;r*r<=z;++r)if(b[r])for(U x=r*r;x<=z;x+=r)b[x]=0;
 std::vector<U>rs;for(U r=3;r<=z;r+=2)if(b[r])rs.push_back(r);return rs;
}
U moddiff(U a,U b,U r){return (a%r+r-b%r)%r;}
template<class F> void pairs(U N,bool first,F emit){
 if(N<4||N%2)throw std::invalid_argument("even uint64 >=4");
 if(N<8)return;
 U z=cube(N-3),s=N/2-3,last=(s-1)/2;
 auto rs=base_primes(z);U W=2;
 for(U r:rs)if(r<=13)W*=r;
 U period=W/2;std::vector<unsigned char>mask(period,1);
 for(U a=0;a<period;++a)for(U r:rs){if(r>13)break;U p=(3+2*a)%r;
 if(p==0||p==N%r)mask[a]=0;}
 U lo=0,window=256;
 while(lo<=last){
 U hi=lo+std::min(last-lo,window-1),m=hi-lo+1;
 std::vector<unsigned char>alive(m);
 for(U i=0;i<m;++i)alive[i]=mask[(lo+i)%period];
 for(U r:rs){if(r>13)break;U a=(r-3)/2;
 for(U i:{a,s-a})if(i>=lo&&i<=hi){U p=3+2*i,q=N-p;bool ok=true;
 for(U t:rs){if(t>13)break;if((p!=t&&p%t==0)||(q!=t&&q%t==0)){ok=false;break;}}
 alive[i-lo]=ok;}}
 for(U r:rs){if(r<=13)continue;U u=(r*r-3)/2;
 U left=std::max(lo,u),start=left+moddiff(u,left,r);
 for(U a=start;a<=hi;a+=r)alive[a-lo]=0;
 if(s>=u){U right=std::min(hi,s-u);start=lo+moddiff(s-u,lo,r);
 for(U a=start;a<=right;a+=r)alive[a-lo]=0;}}
 for(U i=0;i<m;++i)if(alive[i]){U p=3+2*(lo+i),q=N-p;if(prime(p)&&prime(q)){emit(p,q);if(first)return;}}
 lo=hi+1;window=std::min(U(16384),window*2);
 }
}
int main(int argc,char**argv){
 try{
 if(argc!=2)throw std::invalid_argument("first|all|direct|prime");
 std::string mode=argv[1],s;
 while(std::cin>>s){
 if(s.empty()||s.find_first_not_of("0123456789")!=std::string::npos)throw std::invalid_argument("uint64");
 U n=std::stoull(s);if(mode=="prime"){std::cout<<prime(n)<<"\n";continue;}
 if(n<4||n%2)throw std::invalid_argument("even uint64 >=4");
 auto start=std::chrono::steady_clock::now();std::vector<U>v;
 auto emit=[&](U p,U){v.push_back(p);};
 if(mode=="direct"){for(U p=3;p<n-p;p+=2)if(prime(p)&&prime(n-p)){emit(p,n-p);break;}}
 else if(mode=="first"||mode=="all")pairs(n,mode=="first",emit);
 else throw std::invalid_argument("mode");
 auto ns=std::chrono::duration_cast<std::chrono::nanoseconds>(std::chrono::steady_clock::now()-start).count();
 std::cout<<n<<" "<<ns<<" "<<v.size();for(U p:v)std::cout<<" "<<p;std::cout<<"\n";
 }
 if(!std::cin.eof())return 2;
 }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 2;}
}
