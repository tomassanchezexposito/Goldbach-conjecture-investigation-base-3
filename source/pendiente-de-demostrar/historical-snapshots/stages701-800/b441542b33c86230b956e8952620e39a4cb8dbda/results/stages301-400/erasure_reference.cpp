// Independent exhaustive orientation/vertex-deletion reference; no path formula.
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using Edge=std::pair<int,int>;
using Mask=uint64_t;
bool prime(int n){if(n<2)return false;for(int d=2;d<=n/d;++d)if(n%d==0)return false;return true;}
std::vector<Edge> edges(const std::vector<int>& s,int n){std::vector<Edge> v;for(int i=0;i<int(s.size());++i)for(int j=i+1;j<int(s.size());++j)if(s[i]+s[j]==n)v.emplace_back(i,j);return v;}
int count(const std::vector<Edge>& e,Mask d){int c=0;for(auto [i,j]:e)c+=((d>>i&1)==0&&(d>>j&1)==0);return c;}
void fixture(int tag,const std::vector<int>& s,int a,int b,bool cover){
 auto A=edges(s,a),B=edges(s,b);assert(s.size()<64&&A.size()<63);uint64_t zero=0;int lo=int(B.size()),hi=0;
 for(Mask u=0;u<(Mask(1)<<A.size());++u){Mask d=0;for(unsigned i=0;i<A.size();++i)d|=Mask(1)<<((u>>i&1)?A[i].first:A[i].second);assert(count(A,d)==0);int c=count(B,d);zero+=c==0;lo=std::min(lo,c);hi=std::max(hi,c);}
 int vc=-1;if(cover){vc=int(s.size());for(Mask d=0;d<(Mask(1)<<s.size());++d)if(!count(A,d)&&!count(B,d))vc=std::min(vc,__builtin_popcountll(d));}
 std::cout<<"F,"<<tag<<','<<a<<','<<b<<','<<A.size()<<','<<B.size()<<','<<zero<<','<<lo<<','<<hi<<','<<vc<<'\n';
}
int main(){
 for(int mask=0;mask<256;++mask){std::vector<int> s;for(int i=0;i<8;++i)if(mask>>i&1)s.push_back(3+2*i);for(int a=8;a<=32;a+=2)for(int b=8;b<=32;b+=2)if(a!=b)fixture(mask,s,a,b,true);}
 std::vector<int> p;for(int n=3;n<=180;n+=2)if(prime(n))p.push_back(n);
 for(int a=8;a<=160;a+=2)if(!prime(a-1)&&!prime(a/2))for(int b=8;b<=180;b+=2)if(a!=b)fixture(-1,p,a,b,false);
 constexpr int X=40000;std::vector<unsigned char>P(X+1);for(int n=2;n<=X;++n)P[n]=prime(n);std::vector<int>ps;for(int n=3;n<=X;n+=2)if(P[n])ps.push_back(n);
 for(int a:{56,100,1000,10000,20000}){assert(!P[a-1]&&!P[a/2]);auto Q=P;for(int p0:ps){if(2*p0>=a)break;if(P[a-p0])Q[a-p0]=false;}
  for(int n=8;n<=2*a;n+=2){if(P[n-1]||P[n/2])continue;int old=0,newc=0;for(int p0:ps){if(2*p0>=n)break;if(P[n-p0]){++old;newc+=Q[p0]&&Q[n-p0];}}std::cout<<"I,"<<a<<','<<n<<','<<old<<','<<newc<<'\n';}
 }
}
