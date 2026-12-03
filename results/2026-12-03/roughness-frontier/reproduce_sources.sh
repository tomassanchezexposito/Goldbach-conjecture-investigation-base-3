#!/bin/sh
# Extract the exact executed sources into the current directory; no calculation is run.
set -eu
cat > 'groups.py' <<'END_OF_SANCHEZ_SOURCE'
import sys,math
X=int(sys.argv[1]) if len(sys.argv)>1 else 4_000_000
params=[(1,4),(7,25),(9,32),(2,7)]
ps=[p for p in range(2,1000) if all(p%d for d in range(2,math.isqrt(p)+1))]
groups=[]
for j,(a,b) in enumerate(params):
 starts=[(4,1)] # half-target
 for p in ps:
  if p**b>(X-3)**a:break
  lo,hi=4,X//2
  while lo<hi:
   m=(lo+hi)//2
   if (2*m-3)**a>=p**b:hi=m
   else:lo=m+1
  if starts[-1][0]==lo:starts[-1]=(lo,p)
  else:starts.append((lo,p))
 for (l,p),(r,_) in zip(starts,starts[1:]+[(X//2+1,0)]):
  groups.append((p,j,l,r-1))
print(X,len(groups))
for row in sorted(groups):print(*row)
END_OF_SANCHEZ_SOURCE
cat > 'ntt_scan.cpp' <<'END_OF_SANCHEZ_SOURCE'
#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
using ll=long long;
constexpr int MOD=998244353, G=3;
int power(int a,int b){int r=1;for(;b;b>>=1,a=(ll)a*a%MOD)if(b&1)r=(ll)r*a%MOD;return r;}
void ntt(vector<int>&a){int n=a.size();for(int i=1,j=0;i<n;++i){int bit=n>>1;for(;j&bit;bit>>=1)j^=bit;j^=bit;if(i<j)swap(a[i],a[j]);}for(int h=1;h<n;h*=2){int w=power(G,(MOD-1)/(2*h));vector<int>roots(h);roots[0]=1;for(int j=1;j<h;++j)roots[j]=(ll)roots[j-1]*w%MOD;for(int i=0;i<n;i+=2*h)for(int j=0;j<h;++j){int u=a[i+j],v=(ll)a[i+j+h]*roots[j]%MOD;int s=u+v;if(s>=MOD)s-=MOD;int d=u-v;if(d<0)d+=MOD;a[i+j]=s;a[i+j+h]=d;}}}
vector<int> counts(const vector<int>&spf,int xmax,int cutoff){int n=1;while(n<xmax)n*=2;assert(n<=1<<23 && xmax<MOD);vector<int>a(n);auto sel=[&](int p){return p>=3 && (cutoff==0 ? spf[p]==p : spf[p]!=p&&spf[p]>cutoff);};for(int p=3;p<xmax;p+=2)a[(p-1)/2]=sel(p);ntt(a);for(int&v:a)v=(ll)v*v%MOD;reverse(a.begin()+1,a.end());ntt(a);int inv=power(n,MOD-2);vector<int> out(xmax/2+1);for(int m=4;m<=xmax/2;++m){int v=(ll)a[m-1]*inv%MOD;int diag=(m%2==1&&sel(m));assert(v>=diag&&(v-diag)%2==0&&v<=m);out[m]=(v-diag)/2;}return out;}
struct Group{int j,l,r;};
int main(){auto t0=chrono::steady_clock::now();int X,ng;cin>>X>>ng;assert(X%2==0&&X<=1<<23);map<int,vector<Group>>groups;for(int i=0;i<ng;++i){int p,j,l,r;cin>>p>>j>>l>>r;groups[p].push_back({j,l,r});}vector<int>spf(X+1);for(int i=2;i<=X;++i)if(!spf[i])for(int j=i;j<=X;j+=i)if(!spf[j])spf[j]=i;
 auto R=counts(spf,X,0);vector<vector<int>>C(4,vector<int>(X/2+1,-1));for(auto&[p,v]:groups){int hi=0;for(auto g:v)hi=max(hi,g.r);auto c=counts(spf,2*hi,p);for(auto g:v)for(int m=g.l;m<=g.r;++m){assert(C[g.j][m]==-1);C[g.j][m]=c[m];}cerr<<"cutoff "<<p<<" maxN "<<2*hi<<"\n";}
 cout<<"N,R,c4,c28,c28125,c27\n";for(int m=4;m<=X/2;++m){if(spf[2*m-1]==2*m-1||spf[m]==m)continue;assert(R[m]>=0);cout<<2*m<<','<<R[m];for(int j=0;j<4;++j){assert(C[j][m]>=0);cout<<','<<C[j][m];}cout<<'\n';}cerr<<"wall seconds "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<'\n';}
END_OF_SANCHEZ_SOURCE
cat > 'threshold_scan.cpp' <<'END_OF_SANCHEZ_SOURCE'
#define main prior_main
#include "ntt_scan.cpp"
#undef main
// Exact minimum prime cutoff at which C_y<R, for every residual N.
int main(int argc,char**argv){auto t0=chrono::steady_clock::now();int X=argc>1?stoi(argv[1]):8000000;assert(X%2==0&&X<=1<<23);vector<int>spf(X+1);for(int i=2;i<=X;++i)if(!spf[i])for(int j=i;j<=X;j+=i)if(!spf[j])spf[j]=i;
 auto R=counts(spf,X,0);vector<int>Y(X/2+1,-1),prev(X/2+1),at(X/2+1);int left=0,maxm=X/2;for(int m=4;m<=X/2;++m)if(spf[2*m-1]!=2*m-1&&spf[m]!=m){assert(R[m]>0);Y[m]=0;++left;}
 for(int p=1;left;++p){if(p!=1&&spf[p]!=p)continue;assert(p*p<=X||p==1);auto c=counts(spf,2*maxm,p);for(int m=4;m<=maxm;++m)if(Y[m]==0){if(c[m]<R[m]){Y[m]=p;at[m]=c[m];--left;}else prev[m]=c[m];}while(maxm>=4&&Y[maxm]!=0)--maxm;cerr<<"cutoff "<<p<<" unresolved "<<left<<" maxN "<<2*maxm<<"\n";}
 cout<<"N,R,min_y,C_previous,C_at\n";for(int m=4;m<=X/2;++m)if(Y[m]>=1)cout<<2*m<<','<<R[m]<<','<<Y[m]<<','<<prev[m]<<','<<at[m]<<'\n';cerr<<"wall seconds "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<'\n';}
END_OF_SANCHEZ_SOURCE
cat > 'packed_reference.cpp' <<'END_OF_SANCHEZ_SOURCE'
#include <gmp.h>
#include <algorithm>
#include <cassert>
#include <chrono>
#include <iostream>
#include <vector>
using namespace std;
// Integer polynomial multiplication with base 2^24, independent of modular NTT.
static vector<int> packed(const vector<int>&lp,int n,int cut){
 size_t len=n/2;assert(len<(1u<<24));vector<unsigned char> in(3*len),out(6*len);
 auto take=[&](int t){return t>=3&&(cut==0 ? lp[t]==t : lp[t]!=t&&lp[t]>cut);};
 for(size_t i=1;i<len;++i)in[3*i]=take(2*i+1);
 mpz_t a,b;mpz_inits(a,b,nullptr);mpz_import(a,len,-1,3,-1,0,in.data());mpz_mul(b,a,a);size_t words=0;mpz_export(out.data(),&words,-1,3,-1,0,b);mpz_clears(a,b,nullptr);assert(words<=2*len);
 vector<int> r(len+1);for(size_t m=4;m<=len;++m){size_t i=3*(m-1);unsigned z=unsigned(out[i])+(unsigned(out[i+1])<<8)+(unsigned(out[i+2])<<16);int diag=(m%2&&take(m));assert(z>=unsigned(diag)&&(z-diag)%2==0&&z<=m);r[m]=(z-diag)/2;}return r;
}
int main(int argc,char**argv){auto start=chrono::steady_clock::now();int X=argc>1?stoi(argv[1]):8000000;assert(X>8&&X%2==0);vector<int>lp(X+1),ps;for(int i=2;i<=X;++i){if(!lp[i]){lp[i]=i;ps.push_back(i);}for(int p:ps){if(p>lp[i]||p>X/i)break;lp[p*i]=p;}}
 auto r=packed(lp,X,0);vector<int>cut(X/2+1,-1),old(X/2+1),now(X/2+1);int left=0,limit=X/2;for(int m=4;m<=limit;++m)if(lp[m]!=m&&lp[2*m-1]!=2*m-1){assert(r[m]);cut[m]=0;++left;}
 vector<int>cuts{1};for(int p:ps){if(p>X/p)break;cuts.push_back(p);}for(int p:cuts){if(!left)break;auto c=packed(lp,2*limit,p);for(int m=4;m<=limit;++m)if(cut[m]==0){if(c[m]<r[m]){cut[m]=p;now[m]=c[m];--left;}else old[m]=c[m];}while(limit>=4&&cut[limit]!=0)--limit;cerr<<p<<' '<<left<<'\n';}assert(!left);
 cout<<"N,R,min_y,C_previous,C_at\n";for(int m=4;m<=X/2;++m)if(cut[m]>0)cout<<2*m<<','<<r[m]<<','<<cut[m]<<','<<old[m]<<','<<now[m]<<'\n';cerr<<"GMP "<<gmp_version<<" wall seconds "<<chrono::duration<double>(chrono::steady_clock::now()-start).count()<<'\n';}
END_OF_SANCHEZ_SOURCE
cat > 'mixed_groups.py' <<'END_OF_SANCHEZ_SOURCE'
import sys,math,bisect
X=int(sys.argv[1]) if len(sys.argv)>1 else 8_000_000
params=[(1,4),(5,16),(1,3)]
ps=[p for p in range(2,1000) if all(p%d for d in range(2,math.isqrt(p)+1))]
def transitions(a,b):
 out=[(4,1)]
 for p in ps:
  if p**b>(X-3)**a:break
  lo,hi=4,X//2
  while lo<hi:
   m=(lo+hi)//2
   if (2*m-3)**a>=p**b:hi=m
   else:lo=m+1
  if out[-1][0]==lo:out[-1]=(lo,p)
  else:out.append((lo,p))
 return dict(out)
A,B,C=[transitions(*ab) for ab in params]
rows=[]
for j,d in enumerate([B,C]):
 points=sorted(A.keys()|d.keys()|{X//2+1});p=q=1
 for l,r in zip(points,points[1:]):
  p=A.get(l,p);q=d.get(l,q);rows.append((p,q,j,l,r-1))
print(X,len(rows))
for row in sorted(rows):print(*row)
END_OF_SANCHEZ_SOURCE
cat > 'mixed_scan.cpp' <<'END_OF_SANCHEZ_SOURCE'
#define main prior_main
#include "ntt_scan.cpp"
#undef main
#include <gmp.h>
vector<int> cross(const vector<int>&spf,int xmax,int p,int q,bool usegmp){
 size_t len=xmax/2;auto select=[&](int t,int z){return t>=3&&spf[t]!=t&&spf[t]>z;};vector<int> out(len+1);
 if(usegmp){assert(len<(1u<<24));vector<unsigned char>a(3*len),b(3*len),v(6*len);for(size_t i=1;i<len;++i){a[3*i]=select(2*i+1,p);b[3*i]=select(2*i+1,q);}mpz_t aa,bb,cc;mpz_inits(aa,bb,cc,nullptr);mpz_import(aa,len,-1,3,-1,0,a.data());mpz_import(bb,len,-1,3,-1,0,b.data());mpz_mul(cc,aa,bb);size_t words=0;mpz_export(v.data(),&words,-1,3,-1,0,cc);mpz_clears(aa,bb,cc,nullptr);assert(words<=2*len);for(size_t m=4;m<=len;++m){size_t i=3*(m-1);int z=int(v[i])+(int(v[i+1])<<8)+(int(v[i+2])<<16);out[m]=z-(m%2&&select(m,p)&&select(m,q));}}
 else{int n=1;while(n<xmax)n*=2;assert(n<=1<<23&&xmax<MOD);vector<int>a(n),b(n);for(int t=3;t<xmax;t+=2){a[(t-1)/2]=select(t,p);b[(t-1)/2]=select(t,q);}ntt(a);ntt(b);for(int i=0;i<n;++i)a[i]=(ll)a[i]*b[i]%MOD;reverse(a.begin()+1,a.end());ntt(a);int inv=power(n,MOD-2);for(size_t m=4;m<=len;++m)out[m]=(ll)a[m-1]*inv%MOD-(m%2&&select(m,p)&&select(m,q));}
 for(size_t m=4;m<=len;++m)assert(out[m]>=0&&out[m]<=int(m));return out;
}
int main(int argc,char**argv){auto t0=chrono::steady_clock::now();bool gmp=argc>1&&string(argv[1])=="gmp";int X,ng;cin>>X>>ng;map<pair<int,int>,vector<Group>>groups;for(int i=0;i<ng;++i){int p,q,j,l,r;cin>>p>>q>>j>>l>>r;groups[{p,q}].push_back({j,l,r});}vector<int>spf(X+1);for(int i=2;i<=X;++i)if(!spf[i])for(int j=i;j<=X;j+=i)if(!spf[j])spf[j]=i;
 vector<vector<int>>C(2,vector<int>(X/2+1,-1));for(auto&[pq,v]:groups){int hi=0;for(auto g:v)hi=max(hi,g.r);auto c=cross(spf,2*hi,pq.first,pq.second,gmp);for(auto g:v)for(int m=g.l;m<=g.r;++m){assert(C[g.j][m]==-1);C[g.j][m]=c[m];}cerr<<pq.first<<' '<<pq.second<<' '<<2*hi<<'\n';}
 cout<<"N,C_4_516,C_4_3\n";for(int m=4;m<=X/2;++m)if(spf[2*m-1]!=2*m-1&&spf[m]!=m){assert(C[0][m]>=0&&C[1][m]>=0);cout<<2*m<<','<<C[0][m]<<','<<C[1][m]<<'\n';}cerr<<"wall seconds "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<'\n';}
END_OF_SANCHEZ_SOURCE
cat > 'direct_check.py' <<'END_OF_SANCHEZ_SOURCE'
"""Independent exact direct reflected counting, with prime bit masks instead of SPF."""
import numpy as np,pandas as pd,random,math
from functools import lru_cache
from pathlib import Path
D=Path(__file__).parent
r=pd.read_csv(D/'threshold.csv');m=pd.read_csv(D/'mixed.csv');s=pd.read_csv(D/'scan.csv')
assert np.array_equal(r.N,m.N)
assert np.array_equal(r.loc[r.N<=4_000_000,['N','R']],s[['N','R']])
a=pd.read_csv(D.parent/'_daily08/results.csv') if (D.parent/'_daily08/results.csv').exists() else None
if a is not None:
 assert np.array_equal(a[['N','R','threshold']],r.loc[r.N<=200000,['N','R','min_y']]);assert np.array_equal(a[['N','R','c4','c27']],s.loc[s.N<=200000,['N','R','c4','c27']]);print('historical rows',len(a),'PASS')
Nmax=int(r.N.max());prime=np.ones(Nmax+1,dtype=bool);prime[:2]=False
for p in range(2,math.isqrt(Nmax)+1):
 if prime[p]:prime[p*p::p]=False
ps=np.flatnonzero(prime[:math.isqrt(Nmax)+1])
@lru_cache(maxsize=10)
def comps(y):
 x=~prime.copy();x[:3]=False;x[::2]=False
 for p in ps[ps<=y]:x[p::p]=False
 return x

def cut(n,a,b):
 lo,hi=0,math.isqrt(n)+1
 while lo+1<hi:
  mid=(lo+hi)//2
  if mid**b<=n**a:lo=mid
  else:hi=mid
 return lo
ids={0,1,2,len(r)-1,int((np.log(r.min_y)/np.log(r.N-3)).idxmax())}
for c in ['C_4_516','C_4_3']:ids.add(int(((2*r.R-m[c])/(2*r.R)).idxmin()))
for n in [80552,82178,82862,200000,1000000,2000000,4000000,6594902,7847972,7624124]:
 pos=int(np.searchsorted(r.N,n));ids.add(min(pos,len(r)-1))
ids.update(random.Random(20261203).sample(range(len(r)),64))
sm=s.set_index('N')
for i in sorted(ids):
 N,R,y,Cp,Ca=map(int,r.iloc[i]);assert not prime[N-1] and not prime[N//2];p=np.arange(3,N//2,2,dtype=np.int32);q=N-p
 assert np.count_nonzero(prime[p]&prime[q])==R
 def cc(u,v):return int(np.count_nonzero(comps(u)[p]&comps(v)[q]))+int(np.count_nonzero(comps(v)[p]&comps(u)[q]))
 assert cc(y,y)==2*Ca
 if y>1:assert cc(y-1,y-1)==2*Cp and Cp>=R
 else:assert Ca<R
 y4,y516,y3=[cut(N-3,a,b) for a,b in [(1,4),(5,16),(1,3)]]
 assert cc(y4,y516)==int(m.iloc[i].C_4_516) and cc(y4,y3)==int(m.iloc[i].C_4_3)
 if N in sm.index:
  for name,(u,v) in zip(['c4','c28','c28125','c27'],[(1,4),(7,25),(9,32),(2,7)]):
   yy=cut(N-3,u,v);assert cc(yy,yy)==2*int(sm.loc[N,name])
print('independent reflected bit-mask targets',len(ids),'PASS')
END_OF_SANCHEZ_SOURCE
cat > 'summarize.py' <<'END_OF_SANCHEZ_SOURCE'
import pandas as pd,numpy as np,hashlib,json
from pathlib import Path
D=Path(__file__).parent
r=pd.read_csv(D/'threshold.csv');s=pd.read_csv(D/'scan.csv');m=pd.read_csv(D/'mixed.csv');assert np.array_equal(r.N,m.N)
assert (D/'threshold.csv').stat().st_size==(D/'packed.csv').stat().st_size
sha=lambda p: hashlib.file_digest(open(p,'rb'),'sha256').hexdigest()
assert sha(D/'threshold.csv')==sha(D/'packed.csv');assert sha(D/'mixed.csv')==sha(D/'mixed_ntt.csv')
result={'scope':'Finite exact computation; not universal proof','Nmax':int(r.N.max()),'residual_targets':len(r),'minimum_R':int(r.R.min()),'threshold_max':int(r.min_y.max()),'threshold_row_max_exponent_diagnostic':r.loc[(np.log(r.min_y)/np.log(r.N-3)).idxmax()].to_dict(),'exponents':{},'mixed':{},'symmetric_scan_4m':{},'sha256':{f:sha(D/f) for f in ['scan.csv','threshold.csv','packed.csv','mixed.csv','mixed_ntt.csv']}}
for a,b in [(1,4),(7,25),(9,32),(2,7)]:
 bad=np.fromiter((int(y)**b>int(n-3)**a for n,y in zip(r.N,r.min_y)),dtype=bool,count=len(r));result['exponents'][f'{a}/{b}']={'nonpositive':int(bad.sum()),'first_failure':r[bad].head(1).to_dict('records')}
for col in s.columns[2:]:
 d=s.R-s[col];i=(d/s.R).idxmin();result['symmetric_scan_4m'][col]={'nonpositive':int((d<=0).sum()),'strict_negative':int((d<0).sum()),'worst_row':s.loc[i].to_dict(),'worst_relative_margin':float((d/s.R).min())}
for col in m.columns[1:]:
 d=2*r.R-m[col];i=(d/(2*r.R)).idxmin();result['mixed'][col]={'nonpositive':int((d<=0).sum()),'worst_relative_margin':float((d/(2*r.R)).min()),'worst_row':{'N':int(r.N[i]),'R':int(r.R[i]),'C_ordered':int(m[col][i]),'D_ordered':int(d[i])},'strips':{str(top):{'sum_C':int(m.loc[(r.N>top//2)&(r.N<=top),col].sum()),'sum_2R':int(2*r.loc[(r.N>top//2)&(r.N<=top),'R'].sum())} for top in [200000,500000,1000000,2000000,4000000,8000000]}}
result['threshold_strips']={str(top):{'targets':int(((r.N>top//2)&(r.N<=top)).sum()),'max_y':int(r.loc[(r.N>top//2)&(r.N<=top),'min_y'].max())} for top in [200000,500000,1000000,2000000,4000000,8000000]}
print(json.dumps(result,indent=2,default=lambda n:int(n)))
END_OF_SANCHEZ_SOURCE
