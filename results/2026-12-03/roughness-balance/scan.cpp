#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;
using ll=long long;
using i128=__int128_t;
long long ipow(int a,int b){long long r=1;for(int i=0;i<b;++i)r*=a;return r;}
int cutoff(int n,int a,int b){ // largest integer y with y^b <= n^a, in tested range
 i128 target=1;for(int i=0;i<a;++i)target*=n;
 int y=1;while(true){i128 v=1;for(int i=0;i<b;++i)v*=y+1;if(v>target)return y;++y;}
}
int main(){const int X=200000;vector<int> spf(X+1);for(int i=2;i<=X;++i)if(!spf[i])for(int j=i;j<=X;j+=i)if(!spf[j])spf[j]=i;
 cout<<"N,R,c4,c27,c3,c4_triple,threshold,margin3\n";
 for(int N=8;N<=X;N+=2){if(spf[N-1]==N-1||spf[N/2]==N/2)continue;
 int y4=cutoff(N-3,1,4),y27=cutoff(N-3,2,7),y3=cutoff(N-3,1,3), R=0, triple=0;
 vector<int> h(449,0); // floor sqrt(200000) <=447
 for(int p=3;p<N/2;p+=2){int q=N-p; bool P=spf[p]==p,Q=spf[q]==q;if(P&&Q){++R;continue;} if(P||Q)continue;
 int r=min(spf[p],spf[q]);++h[r];
 if(r>y4){auto om=[&](int t){int k=0;while(t>1){t/=spf[t];++k;}return k;};if(om(p)>=3||om(q)>=3)++triple;}
 }
 auto C=[&](int y){int s=0;for(int k=y+1;k<(int)h.size();++k)s+=h[k];return s;};
 int t=-1,total=C(1);if(R>0){t=1;while(total>=R){++t;total-=h[t];}}
 int c3=C(y3);cout<<N<<','<<R<<','<<C(y4)<<','<<C(y27)<<','<<c3<<','<<triple<<','<<t<<','<<R-c3<<'\n';
 }
}
