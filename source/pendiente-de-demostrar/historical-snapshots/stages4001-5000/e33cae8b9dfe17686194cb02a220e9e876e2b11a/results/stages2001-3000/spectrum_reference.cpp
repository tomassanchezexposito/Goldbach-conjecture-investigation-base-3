#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;
int least(int x){for(int d=3;d<=x/d;d+=2)if(x%d==0)return d;return 0;}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int L,m,actual;
 while(cin>>L>>m>>actual){if(L<1||m<2)return 2;vector<int> c(L);
  if(actual){vector<int> cuts(m-2);for(int&v:cuts)cin>>v;for(int a=0;a<L;++a){int f=least(3+2*a);c[a]=f?int(lower_bound(cuts.begin(),cuts.end(),f)-cuts.begin()):m-1;}}
  else for(int&v:c)cin>>v;
  int D=2*L-1,K=m*(m+1)/2;vector<vector<int>> idx(m,vector<int>(m));int k=0;
  for(int i=0;i<m;++i)for(int j=i;j<m;++j)idx[i][j]=idx[j][i]=k++;
  vector<int> out(size_t(D)*K);for(int a=0;a<L;++a)if(c[a]>=0){if(c[a]>=m)return 3;for(int b=a+1;b<L;++b)if(c[b]>=0){if(c[b]>=m)return 3;++out[size_t(a+b)*K+idx[c[a]][c[b]]];}}
  for(int s=0;s<D;++s){for(int j=0;j<K;++j){if(j)cout<<' ';cout<<out[size_t(s)*K+j];}cout<<'\n';}
 }
}
