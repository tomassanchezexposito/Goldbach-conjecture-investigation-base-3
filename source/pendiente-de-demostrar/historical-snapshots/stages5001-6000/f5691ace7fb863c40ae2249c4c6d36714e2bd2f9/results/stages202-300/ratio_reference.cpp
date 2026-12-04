// Independent exact prime-product enumeration for the ratio/cube boundary.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <vector>
#include <boost/multiprecision/cpp_int.hpp>
using boost::multiprecision::cpp_int;
constexpr std::array<int,6> A{2,1,11,3,9,1}, B{5,2,20,5,10,1};
cpp_int ipow(int x,int n){cpp_int p=1,v=x;while(n){if(n&1)p*=v;n/=2;if(n)v*=v;}return p;}
bool ratio(int r,int q,int a,int b){return ipow(r,b)<=ipow(q,a);}
int bits(int n){int k=0;while(n){++k;n/=2;}return k;}
struct Semi {int v,r,q; unsigned mask;};
int main(){
 std::set<int> ns;for(int n=6;n<=4096;n+=2)ns.insert(n);
 for(int k=17;k<=40;++k){int n=k*k*k+3;if(n%2)++n;for(int d=-2;d<=2;d+=2)ns.insert(n+d);}
 for(int i=0;i<64;++i)ns.insert(1000000+2*((7919*i)%100003));
 int X=*ns.rbegin();std::vector<unsigned char> P(X+1,1);P[0]=P[1]=0;
 for(int p=2;p*p<=X;++p)if(P[p])for(int j=p*p;j<=X;j+=p)P[j]=0;
 std::vector<int> ps;for(int p=3;p<=X;p+=2)if(P[p])ps.push_back(p);
 std::vector<Semi> v;
 for(size_t i=0;i<ps.size();++i){int r=ps[i];if(int64_t(r)*r>X)break;
  for(size_t j=i;j<ps.size();++j){int q=ps[j];if(int64_t(r)*q>X)break;unsigned mask=0;for(unsigned k=0;k<A.size();++k)if(ratio(r,q,A[k],B[k]))mask|=1u<<k;v.push_back({r*q,r,q,mask});}}
 std::sort(v.begin(),v.end(),[](auto a,auto b){return a.v<b.v;});
 for(size_t i=1;i<v.size();++i)assert(v[i-1].v<v[i].v);
 for(int n:ns){int x=n-3,z=0;while(int64_t(z+1)*(z+1)*(z+1)<=x)++z;int pp=0;
  for(int p:ps){if(p>x)break;pp+=P[n-p];}
  int t=pp,u=pp,moving=pp;std::array<int,6> l,w,uni;l.fill(pp);w.fill(pp);uni.fill(pp);
  int kbits=bits(x); // b=1/2+1/bit_length(x), exactly rational.
  for(const auto& a:v){if(a.v>x)break;if(!P[n-a.v])continue;++t;bool rough=a.r>z;u+=rough;
   if(rough&&ratio(a.r,a.q,kbits+2,2*kbits))++moving;
   for(unsigned k=0;k<A.size();++k){bool low=(a.mask>>k)&1u;l[k]+=low;w[k]+=low&&rough;uni[k]+=low||rough;}}
  std::cout<<n<<','<<z<<','<<pp<<','<<t<<','<<u;
  for(unsigned k=0;k<A.size();++k)std::cout<<','<<l[k]<<','<<w[k]<<','<<uni[k];
  std::cout<<','<<moving<<'\n';
 }
}
