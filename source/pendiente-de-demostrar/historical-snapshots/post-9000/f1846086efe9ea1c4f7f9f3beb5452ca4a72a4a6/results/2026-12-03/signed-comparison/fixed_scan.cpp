// Exact prime/composite convolution at fixed bracketing cutoffs.
// This includes all multiplicities, even Omega=8 for the lower fixed cutoff.
#define main prior_main
#include "../_daily11/ntt_scan.cpp"
#undef main
#include <gmp.h>
#include <string>
vector<int> mixed(const vector<int>& lp,int X,int cut,bool gmp){
 size_t len=X/2;vector<int> out(len+1);
 auto P=[&](int n){return n>=3&&lp[n]==n;};
 auto C=[&](int n){return n>=3&&lp[n]!=n&&lp[n]>cut;};
 if(gmp){
  assert(len<(1u<<24));vector<unsigned char> a(3*len),b(3*len),c(6*len);
  for(size_t i=1;i<len;++i){a[3*i]=P(2*i+1);b[3*i]=C(2*i+1);}
  mpz_t A,B,Z;mpz_inits(A,B,Z,nullptr);
  mpz_import(A,len,-1,3,-1,0,a.data());mpz_import(B,len,-1,3,-1,0,b.data());mpz_mul(Z,A,B);
  size_t words=0;mpz_export(c.data(),&words,-1,3,-1,0,Z);mpz_clears(A,B,Z,nullptr);assert(words<=2*len);
  for(size_t m=4;m<=len;++m){size_t i=3*(m-1);out[m]=int(c[i])+(int(c[i+1])<<8)+(int(c[i+2])<<16);}
 }else{
  int n=1;while(n<X)n*=2;assert(n<=1<<23&&X<MOD);vector<int>a(n),b(n);
  for(int t=3;t<X;t+=2){a[(t-1)/2]=P(t);b[(t-1)/2]=C(t);}
  ntt(a);ntt(b);for(int i=0;i<n;++i)a[i]=(ll)a[i]*b[i]%MOD;
  reverse(a.begin()+1,a.end());ntt(a);int inv=power(n,MOD-2);
  for(int m=4;m<=X/2;++m)out[m]=(ll)a[m-1]*inv%MOD;
 }
 for(size_t m=4;m<=len;++m)assert(out[m]>=0&&out[m]<=int(m));
 return out;
}
int main(int argc,char**argv){
 const int X=8000000;auto t0=chrono::steady_clock::now();bool gmp=argc>1&&string(argv[1])=="gmp";
 vector<int>lp(X+1),ps;
 if(gmp){for(int i=2;i<=X;++i){if(!lp[i]){lp[i]=i;ps.push_back(i);}for(int p:ps){if(p>lp[i]||p>X/i)break;lp[p*i]=p;}}}
 else{for(int i=2;i<=X;++i)if(!lp[i]){ps.push_back(i);for(int j=i;j<=X;j+=i)if(!lp[j])lp[j]=i;}}
 auto p8=[](ll p){__int128 v=1;for(int j=0;j<8;++j)v*=p;return v;};
 int lo=1,hi=1;for(int p:ps){if(p8(p)>X)break;hi=p;if(p8(10LL*p)<=p8(9)*X)lo=p;}
 assert(lo==5&&hi==7);auto a=mixed(lp,X,lo,gmp),b=mixed(lp,X,hi,gmp);
 cout<<"N,Qlo,Qhi\n";
 for(int N=X/2+2;N<=X;N+=2){if(lp[N-1]==N-1||lp[N/2]==N/2)continue;assert(a[N/2]>=b[N/2]);cout<<N<<','<<a[N/2]<<','<<b[N/2]<<'\n';}
 cerr<<"cutoffs "<<lo<<' '<<hi<<" wall_seconds "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<'\n';
}
