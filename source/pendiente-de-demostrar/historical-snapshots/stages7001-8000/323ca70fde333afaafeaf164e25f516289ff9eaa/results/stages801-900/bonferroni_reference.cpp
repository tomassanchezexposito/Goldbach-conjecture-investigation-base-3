// Independent exact linear sieve and direct restricted pair counts.
#include <cassert>
#include <iostream>
#include <vector>
int main(){
 constexpr int M=200000; std::vector<int> lp(M+1),ps;
 for(int n=2;n<=M;++n){if(!lp[n]){lp[n]=n;ps.push_back(n);}for(int p:ps){if(p>lp[n]||1LL*p*n>M)break;lp[p*n]=p;}}
 auto prime=[&](int n){return n>=2&&n<=M&&lp[n]==n;};
 for(int x:{10000,100000}){int y=x==10000?64:128;
  for(int n=x+2;n<=2*x;n+=2){int c=0;for(int p:ps){if(p>y)break;if(p>2&&prime(n-p))++c;}
   std::cout<<n<<','<<(!prime(n-1)&&!prime(n/2))<<','<<c<<'\n';}
 }
}
