// Enumerate exact unordered odd prime and rough-semiprime pair sets.
#include <iostream>
#include <vector>
#include <set>
#include <cstdint>
int main(){
 constexpr int hi=73*73*73+10;
 std::vector<unsigned char> prime(hi+1,1); prime[0]=prime[1]=0;
 for(int p=2;p*p<=hi;++p) if(prime[p]) for(int j=p*p;j<=hi;j+=p) prime[j]=0;
 std::vector<int> ps; for(int p=3;p<=hi;p+=2) if(prime[p]) ps.push_back(p);
 std::vector<int> smaller(hi+1,0);
 for(int p:ps){if(p*p>hi)break; for(int s:ps){if(s<p)continue; if(int64_t(p)*s>hi)break; smaller[p*s]=p;}}
 std::set<int> ns;
 for(int z:{3,4,5,10,11,17,29,30,31,59,60,73}){int c=z*z*z+3; if(c%2)++c;for(int d=-2;d<=2;d+=2)ns.insert(c+d);}
 for(int n:ns){int z=0;while(int64_t(z+1)*(z+1)*(z+1)<=n-3)++z;
 for(int x=3;x<n/2;x+=2){int y=n-x;
 if(prime[x]&&prime[y])std::cout<<n<<",P,"<<x<<','<<y<<'\n';
 for(int d=-1;d<=1;++d)if(smaller[x]>z+d&&smaller[y]>z+d)std::cout<<n<<','<<d<<','<<x<<','<<y<<'\n';
 }}
}
