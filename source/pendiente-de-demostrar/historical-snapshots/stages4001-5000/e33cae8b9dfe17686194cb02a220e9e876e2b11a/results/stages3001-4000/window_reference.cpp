#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;
int least(int x){for(int d=3;d<=x/d;d+=2)if(x%d==0)return d;return 0;}
int main(){ios::sync_with_stdio(false);cin.tie(nullptr);int L,m,actual,u,v;
 while(cin>>L>>m>>actual>>u>>v){if(L<1||m<2||u<0||u>v||v>2*L-2)return 2;vector<int> c(L);
  if(actual){vector<int> cuts(m-2);for(int&z:cuts)cin>>z;for(int a=0;a<L;++a){int f=least(3+2*a);c[a]=f?int(lower_bound(cuts.begin(),cuts.end(),f)-cuts.begin()):m-1;}}
  else for(int&z:c)cin>>z;
  int K=m*(m+1)/2;vector<vector<int>> idx(m,vector<int>(m));int k=0;
  for(int i=0;i<m;++i)for(int j=i;j<m;++j)idx[i][j]=idx[j][i]=k++;
  // Direct reflection for each target, never uses block or packing identities.
  for(int s=u;s<=v;++s){vector<int> row(K);for(int a=max(0,s-L+1);a<L&&2*a<s;++a){int b=s-a;if(c[a]<0||c[b]<0)continue;if(c[a]>=m||c[b]>=m)return 3;++row[idx[c[a]][c[b]]];}
   for(int j=0;j<K;++j){if(j)cout<<' ';cout<<row[j];}cout<<'\n';}
 }
}
