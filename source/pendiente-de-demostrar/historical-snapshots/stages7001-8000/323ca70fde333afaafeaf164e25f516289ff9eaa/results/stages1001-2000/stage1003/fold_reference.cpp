#include <algorithm>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;
using U=uint64_t;
bool prime(int x){if(x<2)return false;for(int d=2;d<=x/d;++d)if(x%d==0)return false;return true;}
long long mwis(const vector<U>& conflicts,const vector<int>& weights,int B){
    const U keep=(U(1)<<B)-1;
    unordered_map<U,long long> dp{{0,0}};
    for(size_t i=0;i<weights.size();++i){unordered_map<U,long long> next;
        auto push=[&](U m,long long v){auto it=next.find(m);if(it==next.end()||v>it->second)next[m]=v;};
        for(auto [m,v]:dp){push((m<<1)&keep,v);if(!(m&conflicts[i]))push(((m<<1)|1)&keep,v+weights[i]);}dp.swap(next);
    }
    long long best=0;for(auto [m,v]:dp)best=max(best,v);return best;
}
int main(){int n,k,actual;while(cin>>n>>k>>actual){vector<int>S(n),T(k);for(int&v:S)cin>>v;for(int&v:T)cin>>v;
    if(actual){vector<int> P;for(int p=3;p<=T.back()-3;p+=2)if(prime(p))P.push_back(p);if(P!=S)return 2;for(int N:T)if(prime(N-1)||prime(N/2))return 3;}
    auto radius=[&](int p){return llabs(4LL*p-T.front()-T.back());};
    sort(S.begin(),S.end(),[&](int p,int q){return make_pair(radius(p),p)<make_pair(radius(q),q);});
    unordered_map<int,int> index;for(int i=0;i<n;++i)index[S[i]]=i;
    vector<U> conflicts(n);int B=0,edges=0;for(int i=0;i<n;++i)for(int N:T){auto it=index.find(N-S[i]);if(it!=index.end()&&it->second<i){int d=i-it->second;B=max(B,d);if(d>20)return 4;conflicts[i]|=U(1)<<(d-1);++edges;}}
    vector<int> unit(n,1),w(n);long long total=0;for(int i=0;i<n;++i){w[i]=1+S[i]%7;total+=w[i];}
    auto a=n-mwis(conflicts,unit,B),b=total-mwis(conflicts,w,B);
    if(n<=12){long long best=n,bestw=total;for(U m=0;m<(U(1)<<n);++m){bool ok=true;long long c=0,cw=0;for(int i=0;i<n;++i){if((m>>i)&1){++c;cw+=w[i];}}
            for(int i=0;i<n&&ok;++i)for(int j=0;j<i;++j)if(!((m>>i)&1)&&!((m>>j)&1)&&binary_search(T.begin(),T.end(),S[i]+S[j])){ok=false;break;}
            if(ok){best=min(best,c);bestw=min(bestw,cw);}}
        if(a!=best||b!=bestw)return 5;}
    cout<<edges<<' '<<a<<' '<<b<<' '<<B<<'\n';
}}
