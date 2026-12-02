#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
int root3(int x){int k=0;while(1LL*(k+1)*(k+1)*(k+1)<=x)++k;return k;}
int omega(int x){int z=0;for(int d=2;d<=x/d;++d)while(x%d==0){++z;x/=d;}return z+(x>1);}
int main(){int M,T;if(!(cin>>M>>T))return 1;vector<char>P(M+1,1);P[0]=P[1]=0;for(int p=2;p<=M/p;++p)if(P[p])for(int j=p*p;j<=M;j+=p)P[j]=0;
 const int W[]={1,3,15,105,1155};const int largest[]={1,3,5,7,11};
 while(T--){int N;cin>>N;int a=root3(N-5),b=root3(N-3);if(b<a||b>a+1)return 2;
  auto marks=[&](int z){vector<char>v(N+1,1);v[0]=v[1]=0;for(int r=3;r<=z;r+=2)if(P[r])for(int j=r*r;j<=N;j+=2*r)v[j]=0;return v;};
  auto old=marks(a),now=marks(b);auto get=[&](int n,const vector<char>&v,int p){return 2*p<n&&v[p]&&v[n-p];};
  long long A=0,B=0,C=0,D=0,birth=0,death=0,birth2=0,death2=0,Lplus=0,Lminus=0,ps=0,ss=0,triple=0,pp0=0,pp1=0,ss0=0,ssf=0,ss1=0;
  for(int p=3;2*p<N;p+=2){bool x=get(N-2,old,p),y=get(N,old,p),z=get(N,now,p),w=get(N-2,now,p);A+=x;B+=y;C+=z;D+=w;birth+=y&&!x;death+=x&&!y;birth2+=z&&!w;death2+=w&&!z;Lplus+=y&&!z;Lminus+=x&&!w;pp0+=(2*p<N-2&&P[p]&&P[N-2-p]);pp1+=P[p]&&P[N-p];
   if(x&&!P[p]&&!P[N-2-p]&&omega(p)==2&&omega(N-2-p)==2)++ss0;
   if(y&&!P[p]&&!P[N-p]&&omega(p)==2&&omega(N-p)==2)++ssf;
   if(z&&!P[p]&&!P[N-p]&&omega(p)==2&&omega(N-p)==2)++ss1;
   if(y&&!z){int op=omega(p),oq=omega(N-p);if(max(op,oq)==3)++triple;else if(min(op,oq)==1&&max(op,oq)==2)++ps;else if(op==2&&oq==2)++ss;else return 3;}}
  cout<<N<<' '<<a<<' '<<b<<' '<<A<<' '<<B<<' '<<C<<' '<<D<<' '<<birth<<' '<<death<<' '<<birth2<<' '<<death2<<' '<<Lplus<<' '<<Lminus<<' '<<ps<<' '<<ss<<' '<<triple<<' '<<pp0<<' '<<pp1<<' '<<ss0<<' '<<ssf<<' '<<ss1<<' '<<(!P[N-1]&&!P[N/2]);
  for(int n:{N-2,N}){for(int j=0;j<5;++j){if(b==a||b<5||!P[b]||largest[j]>=b){cout<<" -1";continue;}int cnt=(n==b*b*b+3);for(int q=b;q<=(n-3)/b;q+=2)if(P[q]){int y=n-b*q;if(gcd(y,W[j])==1||(P[y]&&W[j]%y==0))++cnt;}cout<<' '<<cnt;}}
  cout<<'\n';
 }
 // Independent direct reduced-residue pairs for two offsets and nested wheels.
 for(int c:{1,3})for(int w:W){long long good=0,total=0;for(int u=0;u<w;++u)if(gcd(u,w)==1)for(int v=0;v<w;++v)if(gcd(v,w)==1){++total;if(gcd(1LL*u*u*u+c-1LL*u*v,1LL*w)==1)++good;}cout<<"wheel "<<c<<' '<<w<<' '<<good<<' '<<total<<'\n';}
}
