#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
bool prime(int x){if(x<2)return false;for(int d=2;d<=x/d;++d)if(x%d==0)return false;return true;}
bool eligible(int p,int N,int t){int q=N-p;return q>=3&&q!=p&&(t<0||((p<=t)==(q<=t)));}
int main(){int id,n;const vector<int> W={1,3,15,105,1155};while(cin>>id>>n){vector<int>T(n);for(int&x:T)cin>>x;int A=T.front(),B=T.back(),g=0;for(int N:T){if(N%2||prime(N-1)||prime(N/2)||N<4)return 2;g=gcd(g,N-A);}if(!g)return 3;
 vector<int> cuts={-1,A/2,(A+B)/4,B/2};sort(cuts.begin(),cuts.end());cuts.erase(unique(cuts.begin(),cuts.end()),cuts.end());
 for(int r=1;r<g;r+=2)if((2*r-A)%g==0)for(int t:cuts){int spacing=0,actual=0;vector<int> counts(W.size()),except(W.size());
 for(int p=A/2+1;p<B/2;++p){if(p<3||p%g!=r)continue;++spacing;bool act=false;vector<bool> reg(W.size()),exc(W.size());for(int N:T){if(!eligible(p,N,t))continue;int q=N-p;bool pair=prime(p)&&prime(q);act|=pair;for(size_t i=0;i<W.size();++i){bool regular=gcd(p,W[i])==1&&gcd(q,W[i])==1;reg[i]=reg[i]||regular;exc[i]=exc[i]||(pair&&!regular);}}actual+=act;for(size_t i=0;i<W.size();++i){counts[i]+=reg[i]||exc[i];except[i]+=exc[i]&&!reg[i];}}
 // Every same-side edge has a central endpoint. Scan only possible same-side lower endpoints.
 int bad=0;if(t>=0){for(int N:T){int lo=max(3,min(N-t,t+1)),hi=min((N-1)/2,max(t,N-t-1));for(int p=lo;p<=hi;++p){int q=N-p;if(p%g!=r||!eligible(p,N,t)||!prime(p)||!prime(q))continue;if(!((A<2*p&&2*p<B)||(A<2*q&&2*q<B)))return 4;++bad;}}}
 cout<<id<<' '<<r<<' '<<t<<' '<<spacing<<' '<<actual<<' '<<bad;for(int x:counts)cout<<' '<<x;for(int x:except)cout<<' '<<x;cout<<'\n';
 }
 }
 // Verify the explicit triangle-free odd-cycle witness by exhaustive edge/triangle scans.
 vector<int> T={50,70,78},cycle={3,67,11,59,19,31,47},S;
 for(int N:T)if(prime(N-1)||prime(N/2))return 5;
 for(int v:cycle)if(!prime(v)||count(cycle.begin(),cycle.end(),v)!=1)return 6;
 for(size_t i=0;i<cycle.size();++i)if(!binary_search(T.begin(),T.end(),cycle[i]+cycle[(i+1)%cycle.size()]))return 7;
 for(int p=3;p<=75;p+=2)if(prime(p))S.push_back(p);
 auto edge=[&](int p,int q){return binary_search(T.begin(),T.end(),p+q);};
 int edges=0,triangles=0;for(size_t i=0;i<S.size();++i)for(size_t j=i+1;j<S.size();++j){if(!edge(S[i],S[j]))continue;++edges;for(size_t k=j+1;k<S.size();++k)if(edge(S[i],S[k])&&edge(S[j],S[k]))++triangles;}
 if(edges!=16||triangles!=0)return 8;
 cout<<"certificate "<<edges<<' '<<triangles<<' '<<cycle.size()<<'\n';
}
