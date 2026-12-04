// Independent linear sieve and direct restricted pair scan.
#include <cassert>
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
int main(){
 constexpr int X=2000000; std::vector<int> lp(X+1),ps;
 for(int n=2;n<=X;++n){if(!lp[n]){lp[n]=n;ps.push_back(n);}for(int p:ps){if(p>lp[n]||1LL*p*n>X)break;lp[p*n]=p;}}
 auto prime=[&](int n){return n>=2&&n<=X&&lp[n]==n;};
 for(int lo:{10000,100000,1000000})for(int n=lo+2;n<=2*lo;n+=2){
  std::array<int,4> count{};constexpr std::array<int,4> cut{16,32,64,256};
  for(int p:ps){if(p>cut.back())break;if(prime(n-p))for(unsigned k=0;k<cut.size();++k)count[k]+=p<=cut[k];}
  std::cout<<"R,"<<n<<','<<(!prime(n-1)&&!prime(n/2));for(auto c:count)std::cout<<','<<c;std::cout<<'\n';
 }
 for(unsigned j=1;j<ps.size();++j){int a=ps[j-1],b=ps[j],n=4*((b-1)/4),y=n-a-1;if(y<3||n<=8||n-1<=a)continue;
  assert(!prime(n-1)&&!prime(n/2));int c=0;for(int p:ps){if(p>y)break;c+=prime(n-p);}assert(c==0);
  std::cout<<"G,"<<a<<','<<b<<','<<n<<','<<y<<'\n';
 }
}
