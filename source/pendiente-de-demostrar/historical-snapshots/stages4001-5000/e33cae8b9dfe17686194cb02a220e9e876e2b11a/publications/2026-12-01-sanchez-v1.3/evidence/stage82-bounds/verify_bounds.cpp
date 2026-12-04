// Exact finite checks of Sanchez coverage and cube-cutoff pair counts.
// g++ -O3 -std=c++17 verify_bounds.cpp -o verify_bounds && ./verify_bounds
#include <cassert>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <vector>
using namespace std;
constexpr int X=100000;
struct Row { int n,z,pp,ps,sp,ss; int u() const {return 2*pp+ps+sp;} int v() const {return pp+ps+sp+ss;} int l()const{return pp-ss;} };
int main(){
 vector<bool> prime(X+1,true);prime[0]=prime[1]=false;
 for(int p=2;p<=X/p;++p)if(prime[p])for(int j=p*p;j<=X;j+=p)prime[j]=false;
 for(int n=0;n<=X;++n){bool b=n>=2;for(int d=2;b&&d<=n/d;++d)if(n%d==0)b=false;assert(b==prime[n]);}
 vector<int> ps;for(int p=3;p<=X;++p)if(prime[p])ps.push_back(p);
 int z=1,hcount=0,first=0,second=0,minL=X,minat=0;long long pp=0,ab=0,ba=0,ss=0;
 long double minU=numeric_limits<long double>::infinity(),maxV=0,minLnorm=minU,minUnormF=minU,maxVnormF=0;
 Row urow{},vrow{},lrow{},ufrow{},vfrow{};
 vector<bool> removed(X+1,false);
 for(int N=4;N<=X;N+=2){
  if(prime[N-1]){++first;continue;}if(prime[N/2]){++second;continue;}
  ++hcount; assert(N>=8);
  while(1LL*(z+1)*(z+1)*(z+1)<=N-3){++z;if(prime[z]&&z>2)for(int j=z*z;j<=X;j+=2*z)removed[j]=true;}
  Row row{N,z,0,0,0,0};
  for(int p=3;2*p<N;p+=2){int q=N-p;if(removed[p]||removed[q])continue;
   if(prime[p]&&prime[q])++row.pp;else if(prime[p])++row.ps;else if(prime[q])++row.sp;else ++row.ss;
  }
  int actual=0;for(int p:ps){if(2*p>=N)break;if(prime[N-p])++actual;}
  assert(actual==row.pp);assert(row.l()>0);assert(row.pp>0);
  pp+=row.pp;ab+=row.ps;ba+=row.sp;ss+=row.ss;
  if(row.l()<minL){minL=row.l();minat=N;}
  // Floating diagnostics only; not used for coverage or positivity checks.
  long double scale=logl(N)*logl(N)/N,F=1;int m=N;
  for(int d=2;d<=m/d;++d)if(m%d==0){if(d>2)F*=((long double)d-1)/(d-2);while(m%d==0)m/=d;}
  if(m>2)F*=((long double)m-1)/(m-2);
  if(row.u()*scale<minU){minU=row.u()*scale;urow=row;}
  if(row.v()*scale>maxV){maxV=row.v()*scale;vrow=row;}
  if(row.l()*scale<minLnorm){minLnorm=row.l()*scale;lrow=row;}
  if(row.u()*scale/F<minUnormF){minUnormF=row.u()*scale/F;ufrow=row;}
  if(row.v()*scale/F>maxVnormF){maxVnormF=row.v()*scale/F;vfrow=row;}
 }
 assert(first+second+hcount==X/2-1);
 cout<<"range=4.."<<X<<" even_targets="<<X/2-1<<" case_I="<<first<<" case_II_not_I="<<second<<" residual="<<hcount<<" zero_residual_PP=0 nonpositive_residual_L=0\n";
 cout<<"PP="<<pp<<" PS="<<ab<<" SP="<<ba<<" SS="<<ss<<" min_L="<<minL<<" first_at="<<minat<<"\n";
 auto show=[](const char* label,Row r,long double v){cout<<setprecision(15)<<label<<" N="<<r.n<<" z="<<r.z<<" PP="<<r.pp<<" PS="<<r.ps<<" SP="<<r.sp<<" SS="<<r.ss<<" U="<<r.u()<<" V="<<r.v()<<" L="<<r.l()<<" ratio_approx="<<v<<'\n';};
 show("min_U_log2_over_N",urow,minU);show("max_V_log2_over_N",vrow,maxV);show("min_L_log2_over_N",lrow,minLnorm);show("min_U_log2_over_NF",ufrow,minUnormF);show("max_V_log2_over_NF",vfrow,maxVnormF);
}
