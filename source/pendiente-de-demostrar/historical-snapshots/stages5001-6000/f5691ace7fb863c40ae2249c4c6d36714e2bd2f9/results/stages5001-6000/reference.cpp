#include <iostream>
#include <vector>
using namespace std;
bool prime(int x){if(x<2)return false;for(int d=2;d<=x/d;++d)if(x%d==0)return false;return true;}
int main(){for(int k=5;k<=307;++k)if(prime(k)){vector<int> ps;for(int p=3;p<k;p+=2)if(prime(p))ps.push_back(p);for(int c:{1,3}){long long n=1LL*k*k*k+c;int j=(c==3),pp=0,ss=0;for(int q=k;q<=k*k-1;++q)if(prime(q)){long long y=n-1LL*k*q;bool ok=true;for(int p:ps)if(y%p==0){ok=false;break;}if(ok){++j;bool yp=true;for(int d=2;1LL*d*d<=y;++d)if(y%d==0){yp=false;break;}if(yp)++pp;else ++ss;}}cout<<k<<' '<<c<<' '<<j<<' '<<pp<<' '<<ss<<'\n';}}}
