// Independent direct enumeration at cube-cutoff transitions.
#include <iostream>
#include <vector>
#include <set>
#include <cstdint>
int main(){
 constexpr int hi=76*76*76+20;
 std::vector<unsigned char> prime(hi+1,1); prime[0]=prime[1]=0;
 for(int p=2;p*p<=hi;++p) if(prime[p]) for(int j=p*p;j<=hi;j+=p) prime[j]=0;
 std::vector<int> ps; for(int p=3;p<=hi;p+=2) if(prime[p]) ps.push_back(p);
 std::vector<int> smaller(hi+1,0);
 for(int p:ps){if(p*p>hi)break; for(int s:ps){if(s<p)continue; if(int64_t(p)*s>hi)break; smaller[p*s]=p;}}
 std::set<int> ns;
 for(int z=3;z<=76;++z){int c=z*z*z+3; if(c%2)++c;for(int d=-4;d<=4;d+=2)ns.insert(c+d);}
 for(int n:ns){int z=0;while(int64_t(z+1)*(z+1)*(z+1)<=n-3)++z; int pp=0,ss0=0,ss1=0,ss2=0;
 for(int x=3;x<n/2;x+=2){int y=n-x;pp+=prime[x]&&prime[y];ss0+=smaller[x]>z-1&&smaller[y]>z-1;ss1+=smaller[x]>z&&smaller[y]>z;ss2+=smaller[x]>z+1&&smaller[y]>z+1;}
 std::cout<<n<<','<<z<<','<<pp<<','<<ss0<<','<<ss1<<','<<ss2<<'\n';}
}
