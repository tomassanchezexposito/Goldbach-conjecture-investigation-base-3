#include <iostream>
#include <vector>
using namespace std;
int main(){
    const int L=48000;
    vector<int> omega(L+1),least(L+1),primes;
    for(int n=2;n<=L;++n){int m=n; for(int d=2;d<=m/d;++d)while(m%d==0){if(!least[n])least[n]=d;++omega[n];m/=d;} if(m>1){if(!least[n])least[n]=m;++omega[n];}if(omega[n]==1)primes.push_back(n);}
    for(int X:{1200,6000,24000}){
        int K=1;while(1LL*(K+1)*(K+1)*(K+1)*(K+1)<=X)++K;
        for(int N=X+4;N<=2*X;N+=12){
            if(omega[N-1]<2||omega[N/2]<2)return 2;
            int pp=0,rough=0,discard=0,rect=0,d=0;
            for(int p:primes){if(p>N-2)break;int b=N-p;
                if(omega[b]<1||omega[b]>2)continue;
                ++d;if(p==2)continue;
                if(omega[b]==1){++pp;continue;}
                int r=least[b];if(1LL*r*r*r>N-3)++rough;else ++discard;
                if(p%12==5&&b%12==11&&2*p>X&&4*p<=3*X&&2*b>X&&4*b<=3*X&&r>=5&&r<=K)++rect;
            }
            cout<<X<<' '<<N<<' '<<d<<' '<<pp<<' '<<rough<<' '<<discard<<' '<<(omega[N-2]>=1&&omega[N-2]<=2)<<' '<<rect<<'\n';
        }
    }
}
