// Independent exact prime and rough-semiprime pair enumeration.
#include <iostream>
#include <vector>
#include <cstdint>
int main(){
 constexpr int lo=200000, hi=220000;
 std::vector<unsigned char> prime(hi+1,1); prime[0]=prime[1]=0;
 for(int p=2;p*p<=hi;++p) if(prime[p]) for(int j=p*p;j<=hi;j+=p) prime[j]=0;
 std::vector<int> ps; for(int p=3;p<=hi;p+=2) if(prime[p]) ps.push_back(p);
 std::vector<int> smaller(hi+1,0);
 for(int p:ps){if(p*p>hi)break; for(int s:ps){if(s<p)continue; if(int64_t(p)*s>hi)break; smaller[p*s]=p;}}
 for(int n=lo+2;n<=hi;n+=2){int z=0;while(int64_t(z+1)*(z+1)*(z+1)<=n-3)++z; int pp=0,ss=0;
 for(int x=3;x<n/2;x+=2){int y=n-x;pp+=prime[x]&&prime[y];ss+=smaller[x]>z&&smaller[y]>z;}
 std::cout<<n<<','<<pp<<','<<ss<<'\n';}
}
