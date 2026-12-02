// Independent linear sieve and direct restricted-count scans.
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
int main(){
 constexpr int M=800000; std::vector<int> lp(M+1),ps;
 for(int n=2;n<=M;++n){if(!lp[n]){lp[n]=n;ps.push_back(n);}for(int p:ps){if(p>lp[n]||1LL*p*n>M)break;lp[p*n]=p;}}
 auto prime=[&](int n){return n>=2&&n<=M&&lp[n]==n;};
 constexpr std::array<int,3> xs{20000,220000,400000}, ys{128,256,512};
 for(unsigned k=0;k<xs.size();++k){int x=xs[k],y=ys[k],z=0;while(1LL*(z+1)*(z+1)*(z+1)<=x)++z;
  for(int n=x+2;n<=2*x;n+=2){int a=0,b=0;for(int p:ps){if(p>y)break;if(p>2&&prime(n-p)){++b;a+=p<=z;}}
   std::cout<<n<<','<<(!prime(n-1)&&!prime(n/2))<<','<<a<<','<<b<<'\n';}
 }
}
