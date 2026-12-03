#!/bin/sh
# Extract executed sources into a fresh sibling directory of _daily11.
set -eu
cat > 'switch_scan.cpp' <<'END_OF_SANCHEZ_SOURCE'
#define main prior_main
#include "../_daily11/ntt_scan.cpp"
#undef main
#include <gmp.h>
vector<int> cross(const vector<int>&spf,const vector<int>&omega,int xmax,int p,int k,bool usegmp){
 size_t len=xmax/2;auto select=[&](int t,int z){return t>=3&&(z==0?spf[t]==t:(omega[t]==k&&spf[t]>z));};vector<int> out(len+1);
 if(usegmp){assert(len<(1u<<24));vector<unsigned char>a(3*len),b(3*len),v(6*len);for(size_t i=1;i<len;++i){a[3*i]=select(2*i+1,p);b[3*i]=select(2*i+1,0);}mpz_t aa,bb,cc;mpz_inits(aa,bb,cc,nullptr);mpz_import(aa,len,-1,3,-1,0,a.data());mpz_import(bb,len,-1,3,-1,0,b.data());mpz_mul(cc,aa,bb);size_t words=0;mpz_export(v.data(),&words,-1,3,-1,0,cc);mpz_clears(aa,bb,cc,nullptr);assert(words<=2*len);for(size_t m=4;m<=len;++m){size_t i=3*(m-1);int z=int(v[i])+(int(v[i+1])<<8)+(int(v[i+2])<<16);out[m]=z-(m%2&&select(m,p)&&select(m,0));}}
 else{int n=1;while(n<xmax)n*=2;assert(n<=1<<23&&xmax<MOD);vector<int>a(n),b(n);for(int t=3;t<xmax;t+=2){a[(t-1)/2]=select(t,p);b[(t-1)/2]=select(t,0);}ntt(a);ntt(b);for(int i=0;i<n;++i)a[i]=(ll)a[i]*b[i]%MOD;reverse(a.begin()+1,a.end());ntt(a);int inv=power(n,MOD-2);for(size_t m=4;m<=len;++m)out[m]=(ll)a[m-1]*inv%MOD-(m%2&&select(m,p)&&select(m,0));}
 for(size_t m=4;m<=len;++m)assert(out[m]>=0&&out[m]<=int(m));return out;
}
int main(int argc,char**argv){auto t0=chrono::steady_clock::now();bool gmp=argc>1&&string(argv[1])=="gmp";int X=8000000;vector<int>spf(X+1),omega(X+1),ps;
if(gmp){for(int i=2;i<=X;++i){if(!spf[i]){spf[i]=i;ps.push_back(i);}for(int p:ps){if(p>spf[i]||p>X/i)break;spf[p*i]=p;}}}else{for(int i=2;i<=X;++i)if(!spf[i]){ps.push_back(i);for(int j=i;j<=X;j+=i)if(!spf[j])spf[j]=i;}}
for(int i=2;i<=X;++i)omega[i]=omega[i/spf[i]]+1;
map<int,vector<int>>groups;size_t idx=0;for(int N=X/2+2;N<=X;N+=2){while(idx+1<ps.size()&&ps[idx+1]<1000&&1LL*ps[idx+1]*ps[idx+1]*ps[idx+1]*ps[idx+1]<=N-3)++idx;if(spf[N-1]==N-1||spf[N/2]==N/2)continue;groups[ps[idx]].push_back(N/2);}
vector<vector<int>>C(2,vector<int>(X/2+1,-1));for(auto&[p,ms]:groups){int hi=2*ms.back();for(int k=2;k<=3;++k){auto c=cross(spf,omega,hi,p,k,gmp);for(int m:ms)C[k-2][m]=c[m];}cerr<<"cutoff "<<p<<" rows "<<ms.size()<<'\n';}
cout<<"N,Q2,Q3\n";for(int m=X/4+1;m<=X/2;++m)if(C[0][m]>=0){assert(C[1][m]>=0);cout<<2*m<<','<<C[0][m]<<','<<C[1][m]<<'\n';}cerr<<"wall seconds "<<chrono::duration<double>(chrono::steady_clock::now()-t0).count()<<'\n';}
END_OF_SANCHEZ_SOURCE
cat > 'certify_switch.py' <<'END_OF_SANCHEZ_SOURCE'
"""Exact enclosure of the ideal unweighted switching threshold."""
from fractions import Fraction as F
from decimal import Decimal, localcontext
from math import floor,ceil
import sys
from pathlib import Path
# use previously executed, pinned density certificate
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'_daily11'))
from certify_constant import density_bounds,log_bounds,decimal

def lower(t,d):
    if d<=2*t:return F(0),F(0)
    a,b=log_bounds(d/t-1)
    return 2*a/d,2*b/d

t=F(1,4)
clo,chi=density_bounds(t,n=8192)[2:4]
print('c(1/4) in',decimal(clo),decimal(chi))
for d in (F(66,107),F(61719,100000),F(61723,100000),F(5,8),F(7,10),F(1)):
    l,u=lower(t,d)
    print('delta',d,'L',decimal(l),decimal(u),'L/c',decimal(l/chi),decimal(u/clo))
    if d<=F(61719,100000):assert u<clo
    else:assert l>chi
assert lower(t,F(5,8))[1]/clo<F(521,500)
assert lower(t,F(5,8))[0]/chi>F(104,100)
# For delta<=1, derivative of (L-c) is strictly negative wherever L>0:
# 2/(delta-t) >= 2/(1-t) > (1+log(2))/(1-t) >= (1+log((1-2t)/t))/(1-t).
assert log_bounds(F(2))[1]<1
# L strictly increases with delta on 2<s<=4, since s/(s-1)>=4/3>log 3.
assert log_bounds(F(3))[1]<F(4,3)
print('PASS: threshold in (0.61719,0.61723); 66/107 insufficient; 5/8 permits <1.042 times mean at quarter cutoff.')
END_OF_SANCHEZ_SOURCE
cat > 'analyze_switch.py' <<'END_OF_SANCHEZ_SOURCE'
"""Finite diagnostics on the existing dyadic range; counts exact, normalization diagnostic."""
import numpy as np,pandas as pd,math,random,json,hashlib
from pathlib import Path
D=Path(__file__).parent
q=pd.read_csv(D/'switched_gmp.csv');r=pd.read_csv(D.parent/'_daily11/threshold.csv');r=r[r.N>4_000_000].reset_index(drop=True)
assert np.array_equal(q.N,r.N)
assert (D/'switched_gmp.csv').read_bytes()==(D/'switched_ntt.csv').read_bytes()
X=8_000_000
prime=np.ones(X+1,dtype=bool);prime[:2]=False
for p in range(2,math.isqrt(X)+1):
 if prime[p]:prime[p*p::p]=False
ps=np.flatnonzero(prime)
# Independent construction of rough semiprimes and triple products, no smallest-factor sieve.
from functools import lru_cache
@lru_cache(maxsize=3)
def composites(y):
 a=np.zeros(X+1,dtype=bool);b=a.copy()
 for p in ps[(ps>y)&(ps<=math.isqrt(X))]:
  p=int(p); qs=ps[(ps>=p)&(ps<=X//p)]; a[p*qs]=True
  if p**3>X:continue
  for s in qs[qs<=math.isqrt(X//p)]:
   s=int(s);rr=ps[(ps>=s)&(ps<=X//(p*s))];b[p*s*rr]=True
 return a,b
# Normalization for exploratory ratios, not interval-certified for each row.
C2=float(np.prod(1-1/(ps[1:].astype(float)-1)**2));F=np.ones(X//2+1)
for p in ps[1:]:F[p::p]*=(p-1)/(p-2)
P0=2*C2*F[q.N.to_numpy()//2]*q.N.to_numpy()/np.log(q.N.to_numpy())**2
Q=(q.Q2+q.Q3).to_numpy();rho=Q/P0
L=2/(5/8)*math.log((5/8)/(1/4)-1)
idx={0,len(q)-1,int(np.argmax(rho)),int(np.argmin(rho)),int(np.argmax(q.Q3/P0)),int(np.argmax(q.Q3)),int(np.argmax(Q))}
# Boundaries of prime cutoff transitions and 48 seeded targets.
for p in [43,47,53]:
 j=int(np.searchsorted(q.N,p**4+3));idx.update(i for i in [j-1,j] if 0<=i<len(q))
idx.update(random.Random(20261203).sample(range(len(q)),48))
for i in sorted(idx):
 N,a,b=map(int,q.iloc[i]); y=math.isqrt(math.isqrt(N-3)); assert y**4<=N-3<(y+1)**4
 # only effective prime cutoff matters; normalize cache key
 y=int(ps[np.searchsorted(ps,y,side='right')-1]); x,z=composites(y)
 # direct ordered prime-first reflected sum, including small genuine primes
 P=prime[3:N:2]; assert np.count_nonzero(P & x[N-3:0:-2])==a
 assert np.count_nonzero(P & z[N-3:0:-2])==b
result={'targets':len(q),'sum_Q2':int(q.Q2.sum()),'sum_Q3':int(q.Q3.sum()),'sum_Q':int(Q.sum()),'sum_2R':int(2*r.R.sum()),'direct_targets':len(idx),'Q3_nonzero':int((q.Q3>0).sum()),'rho_quantiles':dict(zip(['min','p01','p25','median','p75','p99','max'],map(float,np.quantile(rho,[0,.01,.25,.5,.75,.99,1])))),'mean_Q_over_sum_P0':float(Q.sum()/P0.sum()),'mean_Q2_over_sum_P0':float(q.Q2.sum()/P0.sum()),'mean_Q3_over_sum_P0':float(q.Q3.sum()/P0.sum()),'above_ideal_L_5_8':int((rho>L).sum()),'below_or_equal_ideal_L_5_8':int((rho<=L).sum()),'L':L,'finite_C2_product':C2,'max_ratio_row':{**{k:int(v) for k,v in q.iloc[int(np.argmax(rho))].items()},'ratio':float(rho.max())},'sha256':hashlib.file_digest(open(D/'switched_gmp.csv','rb'),'sha256').hexdigest()}
print(json.dumps(result,indent=2));(D/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
END_OF_SANCHEZ_SOURCE
cat > 'check_switch_residues.py' <<'END_OF_SANCHEZ_SOURCE'
"""Exact finite audit of switched residue conditions, including non-coprime moduli."""
from math import gcd,isqrt
import numpy as np
import hashlib
from bisect import bisect_left,bisect_right
X=8000000
prime=np.ones(X+1,dtype=bool);prime[:2]=False
for p in range(2,isqrt(X)+1):
 if prime[p]:prime[p*p::p]=False
ps=np.flatnonzero(prime)
Ns=(16,28,40,64,100,256,1024,4096,10000,65536,100000,200000,500000,1000000,2000000,4000000,4194304,5105100,6000000,6594902,7624124,7847972,7888582,8000000)
# Squarefree moduli by independent trial factor check.
ds=[d for d in range(1,151) if all(d%(p*p) for p in (2,3,5,7,11) if p*p<=d)]
rows=[];cases=noncop=rdiv=0;products=0
for N in Ns:
 y=isqrt(isqrt(N-3));R=max(2,y+1)
 rs=[int(p) for p in ps[(ps>=R)&(ps<=min(2*R,isqrt(N-3)))] if gcd(int(p),N)==1]
 v=[];qs=[]
 for r in rs:
  a=ps[(ps>=r)&(ps<=(N-3)//r)]
  a=a[np.gcd(a,N)==1];qs.append((r,a));v.append(N-r*a)
 V=np.concatenate(v) if v else np.empty(0,dtype=np.int64);products+=len(V)
 for d in ds:
  direct=int(np.count_nonzero(V%d==0))
  switched=0
  if gcd(d,N)==1:
   for r,a in qs:
    if gcd(r,d)>1:rdiv+=1;continue
    if d==1:switched+=len(a);continue
    res=N*pow(r,-1,d)%d
    # independent AP enumeration against prime bit-mask
    qlo=r+(res-r)%d;qhi=(N-3)//r
    seq=np.arange(qlo,qhi+1,d,dtype=np.int64)
    switched+=int(np.count_nonzero(prime[seq] & (np.gcd(seq,N)==1)))
  else:noncop+=1
  assert switched==direct,(N,d,switched,direct)
  cases+=1;rows.append(f'{N},{d},{direct}\n')
print('targets',len(Ns),'squarefree moduli',len(ds),'checks',cases,'noncoprime checks',noncop,'r|d term skips',rdiv,'products',products,'PASS')
print('row SHA256',hashlib.sha256(''.join(rows).encode()).hexdigest())
END_OF_SANCHEZ_SOURCE
cat > 'certify_finite.py' <<'END_OF_SANCHEZ_SOURCE'
"""Exact finite comparison Q < L*P0; L is an ideal coefficient, not a proved lower bound."""
from fractions import Fraction as F
from math import ceil,isqrt
import sys
from pathlib import Path
import numpy as np,pandas as pd
D=Path(__file__).parent
sys.path.insert(0,str(D.parent/'_daily11'))
from certify_constant import log_bounds
small=[p for p in range(3,998,2) if all(p%d for d in range(2,isqrt(p)+1))]
c=F(1)
for p in small:c*=1-F(1,(p-1)**2)
# Tail product >= 1 - sum tail; use integral bound on all integers, not only primes.
assert c*(1-F(1,996))>F(659,1000)
# L(1/4,66/107)>1.243; L(1/4,5/8)>1.297, exact positive series.
for d,k in [(F(66,107),1243),(F(5,8),1297)]:
 assert 2*log_bounds(4*d-1)[0]/d>F(k,1000)
# Exact upper bound for log N on each 10000-wide block.
log2=log_bounds(F(2))[1]
LU={}
for x in range(4010000,8000001,10000):
 k=x.bit_length()-1
 LU[x]=ceil(1000*(k*log2+log_bounds(F(x,2**k))[1]))
# Exact numerator and denominator of singular factor (both <= midpoint).
M=4000000
prime=np.ones(M+1,dtype=bool);prime[:2]=False
for p in range(2,isqrt(M)+1):
 if prime[p]:prime[p*p::p]=False
num=np.ones(M+1,dtype=np.int64);den=num.copy()
for p in np.flatnonzero(prime[3:])+3:
 num[p::p]*=p-1;den[p::p]*=p-2
assert np.all(num[1:]<=np.arange(1,M+1)) and np.all(den[1:]<=num[1:])
q=pd.read_csv(D/'switched_gmp.csv');total=0;worst=(0,1,0)
for N,a,b in q.itertuples(index=False,name=None):
 N,a,b=int(N),int(a),int(b); n,d=int(num[N//2]),int(den[N//2]); l=LU[((N+9999)//10000)*10000]
 left=(a+b)*l*l*d;right=2*659*1243*n*N
 assert left<right,(N,left,right)
 if left*worst[1]>right*worst[0]:worst=(left,right,N)
 total+=1
print('exact finite targets below ideal 66/107 and 5/8 coefficients',total,'PASS')
print('worst conservative ratio to lower coefficient',worst[0]/worst[1],'N',worst[2], 'exact fraction',str(F(worst[0],worst[1])))
END_OF_SANCHEZ_SOURCE
