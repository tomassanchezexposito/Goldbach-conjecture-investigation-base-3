#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using Mask=uint32_t;
int match(Mask m,const vector<Mask>& adj,vector<int>& memo){
    if(!m)return 0;
    int& z=memo[m];if(z>=0)return z;
    int i=__builtin_ctz(m);Mask rest=m&~(Mask(1)<<i);
    z=match(rest,adj,memo);
    for(Mask a=adj[i]&rest;a;a&=a-1){int j=__builtin_ctz(a);z=max(z,1+match(rest&~(Mask(1)<<j),adj,memo));}return z;
}
bool prime(int x){if(x<2)return false;for(int d=2;d<=x/d;++d)if(x%d==0)return false;return true;}
int main(){int n,k,actual;while(cin>>n>>k>>actual){vector<int>s(n),t(k);for(int&v:s)cin>>v;for(int&v:t)cin>>v;if(n>21)return 2;
    if(actual){vector<int> expected;for(int p=3;p<=t.back()-3;p+=2)if(prime(p))expected.push_back(p);if(s!=expected)return 3;for(int v:t)if(prime(v-1)||prime(v/2))return 4;}
    vector<Mask> adj(n);vector<Mask> edges;for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)if(binary_search(t.begin(),t.end(),s[i]+s[j])){edges.push_back((Mask(1)<<i)|(Mask(1)<<j));adj[i]|=Mask(1)<<j;adj[j]|=Mask(1)<<i;}
    Mask full=(Mask(1)<<n)-1;int tau=n,weighted=5*n;vector<int> cost(full+1);for(Mask m=0;m<=full;++m){if(m){int i=__builtin_ctz(m);cost[m]=cost[m&(m-1)]+1+s[i]%5;}bool cover=true;for(Mask e:edges)if(!(m&e)){cover=false;break;}if(cover){tau=min(tau,__builtin_popcount(m));weighted=min(weighted,cost[m]);}}
    int triangles=0;for(int i=0;i<n;++i)for(int j=i+1;j<n;++j)for(int k=j+1;k<n;++k)if((adj[i]&(Mask(1)<<j))&&(adj[i]&(Mask(1)<<k))&&(adj[j]&(Mask(1)<<k)))++triangles;
    vector<int> memo(full+1,-1);cout<<edges.size()<<' '<<tau<<' '<<weighted<<' '<<match(full,adj,memo)<<' '<<triangles<<'\n';
}}
