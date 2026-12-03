#define main prior_main
#include "../_daily11/ntt_scan.cpp"
#undef main
#include <gmp.h>
vector<int> cross(const vector<int>&spf,const vector<int>&omega,int xmax,int p,int k,bool usegmp){
 size_t len=xmax/2;auto select=[&](int t,int z){return t>=3&&(z==0?spf[t]==t:(omega[t]==k&&spf[t]>z));};vector<int> out(len+1);
 if(usegmp){assert(len<(1u<<24));vector<unsigned char>a(3*len),b(3*len),v(6*len);for(size_t i=1;i<len;++i){a[3*i]=select(2*i+1,p);b[3*i]=select(2*i+1,0);}mpz_t aa,bb,cc;mpz_inits(aa,bb,cc,nullptr);mpz_import(aa,len,-1,3,-1,0,a.data());mpz_import(bb,len,-1,3,-1,0,b.data());mpz_mul(cc,aa,bb);size_t words=0;mpz_export(v.data(),&words,-1,3,-1,0,cc);mpz_clears(aa,bb,cc,nullptr);assert(words<=2*len);for(size_t m=4;m<=len;++m){size_t i=3*(m-1);int z=int(v[i])+(int(v[i+1])<<8)+(int(v[i+2])<<16);out[m]=z-(m%2&&select(m,p)&&select(m,0));}}
 else{int n=1;while(n<xmax)n*=2;assert(n<=1<<23&&xmax<MOD);vector<int>a(n),b(n);for(int t=3;t<xmax;t+=2){a[(t-1)/2]=select(t,p);b[(t-1)/2]=select(t,0);}ntt(a);ntt(b);for(int i=0;i<n;++i)a[i]=(ll)a[i]*b[i]%MOD;reverse(a.begin()+1,a.end());ntt(a);int inv=power(n,MOD-2);for(int m=4;m<=xmax/2;++m)out[m]=(ll)a[m-1]*inv%MOD-(m%2&&select(m,p)&&select(m,0));}
 for(size_t m=4;m<=len;++m)assert(out[m]>=0&&out[m]<=int(m));return out;
}
int main(int argc,char**argv){
 auto t0=chrono::steady_clock::now(); bool gmp=argc>1&&string(argv[1])=="gmp"; const int X=8000000;
 vector<int>spf(X+1),omega(X+1),ps;
 if(gmp){for(int i=2;i<=X;++i){if(!spf[i]){spf[i]=i;ps.push_back(i);}for(int p:ps){if(p>spf[i]||p>X/i)break;spf[p*i]=p;}}}
 else{for(int i=2;i<=X;++i)if(!spf[i]){ps.push_back(i);for(int j=i;j<=X;j+=i)if(!spf[j])spf[j]=i;}}
 for(int i=2;i<=X;++i)omega[i]=omega[i/spf[i]]+1;
 vector<vector<int>>C(13,vector<int>(X/2+1,-1)); int col=0;
 for(int u:{5,6,8}){
  map<int,vector<int>>groups;size_t idx=0;
  for(int N=X/2+2;N<=X;N+=2){
   while(idx+1<ps.size()&&ps[idx+1]<100){long long v=1;for(int j=0;j<u;++j)v*=ps[idx+1];if(v>N-3)break;++idx;}
   if(spf[N-1]==N-1||spf[N/2]==N/2)continue;
   groups[ps[idx]].push_back(N/2);
  }
  for(auto&[p,ms]:groups){int hi=2*ms.back();for(int k=2;k<u;++k){auto c=cross(spf,omega,hi,p,k,gmp);for(int m:ms)C[col+k-2][m]=c[m];}
    cerr<<"u "<<u<<" cutoff "<<p<<" rows "<<ms.size()<<'\n';}
  col+=u-2;
 }
 assert(col==13);cout<<"N,U5Q2,U5Q3,U5Q4,U6Q2,U6Q3,U6Q4,U6Q5,U8Q2,U8Q3,U8Q4,U8Q5,U8Q6,U8Q7\n";
 for(int m=X/4+1;m<=X/2;++m)if(C[0][m]>=0){cout<<2*m;for(int j=0;j<13;++j){assert(C[j][m]>=0);cout<<','<<C[j][m];}cout<<'\n';}
 cerr<<"wall seconds "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<'\n';
}
