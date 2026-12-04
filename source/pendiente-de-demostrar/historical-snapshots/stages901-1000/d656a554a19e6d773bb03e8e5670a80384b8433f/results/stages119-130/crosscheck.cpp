#include <iostream>
#include <vector>
#include <array>
using namespace std;
int main(){
 const int X=100000;
 vector<int> spf(X+1);
 for(int i=2;i<=X;i++) if(!spf[i]) for(int j=i;j<=X;j+=i) if(!spf[j]) spf[j]=i;
 vector<int> omega(X+1);
 for(int i=2;i<=X;i++) omega[i]=1+omega[i/spf[i]];
 for(int top:{10000,100000}){
  long long H=0,PP=0,SS=0,J=0,zero=0,mind=1LL<<60;
  int z=0;
  for(int N=top/2+2;N<=top;N+=2){
   if(spf[N-1]==N-1||spf[N/2]==N/2) continue;
   ++H; while(1LL*(z+1)*(z+1)*(z+1)<=N-3)++z;
   long long pp=0,ss=0;
   for(int a=3;a<N-a;a+=2){int b=N-a;
    if(omega[a]==1 && omega[b]==1)++pp;
    if(omega[a]==2 && omega[b]==2 && spf[a]>z && spf[b]>z)++ss;
   }
   PP+=pp;SS+=ss;J+=(pp<=ss);zero+=(pp==0);mind=min(mind,pp-ss);
  }
  cout<<top<<" "<<H<<" "<<PP<<" "<<SS<<" "<<J<<" "<<zero<<" "<<mind<<"\n";
 }
}