#include <algorithm>
#include <cassert>
#include <chrono>
#include <iostream>
#include <vector>
using namespace std;
// Exact transfer with nonnegative even shifts on the two odd endpoints.
int main(){
 auto start=chrono::steady_clock::now(); const int X=8000000,HMAX=256;
 vector<bool> prime(X+1,true);prime[0]=prime[1]=false;
 for(int p=2;p<=X/p;++p)if(prime[p])for(int j=p*p;j<=X;j+=p)prime[j]=false;
 vector<int> ps;for(int p=3;p<=X;p+=2)if(prime[p])ps.push_back(p);
 int N; cout<<"N,M,h,Rsource,single,split\n";
 while(cin>>N){assert(N%2==0&&N>HMAX+8&&N<=X&&!prime[N-1]&&!prime[N/2]);
  // next[i] = smallest target prime endpoint >= odd 2*i+1, or sentinel.
  vector<int> next(N/2+1,N+1);int v=N+1;
  for(int p=N-3;p>=3;p-=2){if(prime[p]&&prime[N-p])v=p;next[p/2]=v;}
  for(int h=2;h<=HMAX;h+=2){int M=N-h;if(prime[M-1]||prime[M/2])continue;
   int R=0,A=0,B=0;
   for(int p:ps){if(2*p>=M)break;int q=M-p;if(!prime[q])continue;++R;
    bool one=prime[p+h]||prime[q+h];bool both=next[p/2]<=p+h;
    assert(!one||both); A+=one;B+=both;
   }
   cout<<N<<','<<M<<','<<h<<','<<R<<','<<A<<','<<B<<'\n';
  }
 }
 cerr<<"wall_seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<'\n';
}
