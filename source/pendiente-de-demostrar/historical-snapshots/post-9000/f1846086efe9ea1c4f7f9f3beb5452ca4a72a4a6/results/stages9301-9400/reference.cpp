#include <cassert>
#include <iostream>
#include <vector>
using ll=long long;
bool prime(ll n){if(n<2)return false;for(ll d=2;d<=n/d;++d)if(n%d==0)return false;return true;}
int main(){std::vector<bool> s(100001,true);s[0]=s[1]=false;for(int i=2;i*i<=100000;++i)if(s[i])for(int j=i*i;j<=100000;j+=i)s[j]=false;int count=0;for(ll p=2;p<=100000;++p)if(s[p]&&p%6==1&&p%13==2&&p%5==2&&p%7==2){ll n=4*p*p;assert((n-1)%3==0&&n/2%2==0);ll a[]={p,3,2*p+1,p*p+1,2*p*p-1};for(ll t:a){assert(!prime(t)||!prime(n-t));++count;}if(count==5){for(ll t=3;t<n/2;t+=2)if(prime(t)&&prime(n-t)){std::cout<<"first p, N, genuine pair: "<<p<<" "<<n<<" "<<t<<" "<<n-t<<"\n";break;}}}std::cout<<"prime parameters: "<<count/5<<" template failures: "<<count<<" PASS\n";}
