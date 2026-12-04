// Independent linear sieve and direct restricted counts.
#include <cassert>
#include <iostream>
#include <vector>
#include <array>
int main(){
 constexpr int M=400000; std::vector<int> lp(M+1),ps;
 for(int n=2;n<=M;++n){if(!lp[n]){lp[n]=n;ps.push_back(n);}for(int p:ps){if(p>lp[n]||1LL*p*n>M)break;lp[p*n]=p;}}
 auto prime=[&](int n){return n>=2&&n<=M&&lp[n]==n;};
 constexpr std::array<int,3> xs{10000,50000,200000}, ys{24,48,96};
 for(unsigned k=0;k<xs.size();++k)for(int n=xs[k]+2;n<=2*xs[k];n+=2){
  int count=0;for(int p:ps){if(p>ys[k])break;if(p>2&&prime(n-p))++count;}
  std::cout<<n<<','<<(!prime(n-1)&&!prime(n/2))<<','<<count<<'\n';
 }
}
