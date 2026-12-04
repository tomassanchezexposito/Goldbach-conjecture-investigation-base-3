// Exact independent audit of cube-cutoff prime/semiprime endpoint balance.
// Build: g++ -O3 -std=c++17 verify_parity.cpp -o verify_parity
// Run: ./verify_parity
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
constexpr int X=100000;
struct Stats { long long targets=0, pp=0, ps=0, sp=0, ss=0, nonpositive=0, product_nonpositive=0; int minL=X, at=0; };
int main(){
 vector<int> omega(X+1,0), least(X+1,0);
 // Trial division independently factors every integer, rather than using a sieve.
 for(int n=2;n<=X;++n){int m=n; for(int p=2;p<=m/p;++p){while(m%p==0){if(!least[n])least[n]=p; ++omega[n];m/=p;}}if(m>1){if(!least[n])least[n]=m;++omega[n];}}
 array<Stats,2> stats{};int z=1;
 for(int N=8;N<=X;N+=2){
  while(1LL*(z+1)*(z+1)*(z+1)<=N-3)++z;
  long long R=0, P=0,Q=0,S=0;
  for(int p=3;2*p<N;p+=2){int q=N-p;
   if(omega[p]!=1 && least[p]<=z)continue;
   if(omega[q]!=1 && least[q]<=z)continue;
   assert(omega[p]>=1 && omega[p]<=2 && omega[q]>=1 && omega[q]<=2);
   if(omega[p]==1 && omega[q]==1)++R;
   else if(omega[p]==1)++P;
   else if(omega[q]==1)++Q;
   else ++S;
  }
  bool h=omega[N-1]!=1 && omega[N/2]!=1;
  auto &s=stats[h];++s.targets;s.pp+=R;s.ps+=P;s.sp+=Q;s.ss+=S;
  s.nonpositive+=(R<=S);s.product_nonpositive+=(R+S<=P+Q);
  if(R-S<s.minL){s.minL=R-S;s.at=N;}
  if(N==16||N==28||N==88||N==1112||N==10000||N==66692||N==100000)
   cout<<"N="<<N<<" H="<<h<<" z="<<z<<" PP="<<R<<" PS="<<P<<" SP="<<Q<<" SS="<<S<<" L="<<R-S<<'\n';
  if(N==10000||N==X)for(int i=0;i<2;++i){auto t=stats[i];cout<<"range=8.."<<N<<" H="<<i<<" targets="<<t.targets<<" PP="<<t.pp<<" PS="<<t.ps<<" SP="<<t.sp<<" SS="<<t.ss<<" nonpositive="<<t.nonpositive<<" product_nonpositive="<<t.product_nonpositive<<" minL="<<t.minL<<" first="<<t.at<<'\n';}
 }
}
