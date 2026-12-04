"""Independent exact regression of factor counts and a rational finite upper test.
Only finite evidence; no asymptotic upper estimate inferred.
"""
from fractions import Fraction as F
from math import ceil,isqrt
from pathlib import Path
import sys,random,hashlib,json
import numpy as np,pandas as pd
D=Path(__file__).parent
sys.path.insert(0,str(D.parent/'_daily11'))
from certify_constant import log_bounds
from budget import intervals,mass,S,bounds,fmt
X=8000000
# Bound exp(-gamma) via H_n-log(n+1) <= gamma, n=1000.
# Logarithms with rational range reduction to [1,2].
def log_interval(x):
    k=x.numerator.bit_length()-x.denominator.bit_length()
    v=x/(2**k) if k>=0 else x*2**(-k)
    while v<1:k-=1;v*=2
    while v>=2:k+=1;v/=2
    a,b=log_bounds(v); c,d=log_bounds(F(2))
    return a+(k*c if k>=0 else k*d), b+(k*d if k>=0 else k*c)
gamma_lower=sum((F(1,n) for n in range(1,1001)),F(0))-log_interval(F(1001))[1]
assert gamma_lower>log_interval(F(500,281))[1]
print('PASS: exp(-gamma)<281/500 via exact harmonic lower bound')
# Independent aggregate recurrence: integrate even/odd masses directly rather than per factor count.
m=16000; U=12
# Initialize zero for u<1; odd mass one at u>=1.
E0=[0]*(U*m+1);E1=E0.copy();O0=E0.copy();O1=E0.copy()
for i in range(m,2*m+1):O0[i]=O1[i]=S
for i in range(2*m+1,U*m+1):
    # monotone rectangular quadrature of opposite parity; strict upper rounding.
    a=i-m-1;b=i-m
    E0[i]=E0[i-1]+O0[a]//b
    E1[i]=E1[i-1]+(O1[b]+a-1)//a
    O0[i]=O0[i-1]+E0[a]//b
    O1[i]=O1[i-1]+(E1[b]+a-1)//a
lo,hi=intervals(20000,12)
for i in range(20,121):
    a=i*1600;b=i*2000
    for p,l,h in [(0,E0[a],E1[a]),(1,O0[a],O1[a])]:assert mass(lo,b,p)<=h and l<=mass(hi,b,p)
print('PASS: 202 aggregate parity intervals overlap per-factor enclosures')
# Independently verify exact counts by Eratosthenes and additive prime-power valuation sieve.
q=pd.read_csv(D/'allfactor_gmp.csv');r=pd.read_csv(D.parent/'_daily11/threshold.csv');r=r[r.N>4000000].reset_index(drop=True)
assert np.array_equal(q.N,r.N)
assert hashlib.file_digest(open(D/'allfactor_gmp.csv','rb'),'sha256').hexdigest()==hashlib.file_digest(open(D/'allfactor_ntt.csv','rb'),'sha256').hexdigest()
prime=np.ones(X+1,dtype=bool);prime[:2]=False
for p in range(2,isqrt(X)+1):
    if prime[p]:prime[p*p::p]=False
ps=np.flatnonzero(prime)
# Omega via sum over all prime powers, not least-prime-factor recursion.
omega=np.zeros(X+1,dtype=np.uint8)
for p in ps:
    p=int(p);v=p
    while v<=X:omega[v::v]+=1;v*=p
assert np.array_equal(omega==1,prime)
# Exact numerator and denominator of F(N) on even targets; diagnostic float normalization.
M=X//2;num=np.ones(M+1,dtype=np.int64);den=num.copy()
for p in ps[(ps>=3)&(ps<=M)]:num[p::p]*=p-1;den[p::p]*=p-2
assert np.all(num[1:]<=np.arange(1,M+1)) and np.all(den[1:]<=num[1:])
pp=ps[ps>2].astype(float);C2=float(np.prod(1-1/(pp-1)**2))
N=q.N.to_numpy();P0=2*C2*(num[N//2]/den[N//2])*N/np.log(N)**2
cols={u:[c for c in q.columns if c.startswith(f'U{u}Q')] for u in (5,6,8)}
idx={0,len(q)-1}
result={'rows':len(q),'sum2R':int(2*r.R.sum()),'u':{}}
for u,cs in cols.items():
    total=q[cs].sum(axis=1).to_numpy();rho=total/P0
    idx.update([int(np.argmax(rho)),int(np.argmin(rho)),int(np.argmax(total))])
    for p in (5,7,11,13,19,23):
        x=int(np.searchsorted(N,p**u+3));idx.update(i for i in (x-1,x) if 0<=i<len(q))
    result['u'][str(u)]={'counts':{c:int(q[c].sum()) for c in cs},'total':int(total.sum()),'max_diagnostic_ratio':float(rho.max()),'max_diagnostic_N':int(N[int(np.argmax(rho))]),'mean_Q_over_sum_P0':float(total.sum()/P0.sum()),'factor_mean_ratios':{c:float(q[c].sum()/P0.sum()) for c in cs},'min_diagnostic_ratio':float(rho.min())}
idx.update(random.Random(20261203).sample(range(len(q)),40))
# All cutoffs by integer powers, prime complements direct.
mask_cache={}
for i in sorted(idx):
    n=int(N[i]); p=np.arange(3,n,2,dtype=np.int32); v=n-p
    for u,cs in cols.items():
        y=max(int(t) for t in ps[:30] if int(t)**u<=n-3)
        if y not in mask_cache:
            ok=np.ones(X+1,dtype=bool);ok[:3]=False
            for ell in ps[ps<=y]:ok[ell::ell]=False
            mask_cache[y]=ok
        factors=omega[v[prime[p]&mask_cache[y][v]]]
        b=np.bincount(factors,minlength=u+1)
        assert not np.any(b[u:])
        assert int(b[1])+int(np.count_nonzero(prime[p] & prime[v] & ~mask_cache[y][v]))==2*int(r.R.iloc[i])
        assert list(map(int,b[2:u]))==list(map(int,q.loc[i,cs])),(n,u)
result['direct_targets']=len(idx)
# Rational Q8 < 4.3 P0 comparison for all rows, with lower C2 and upper log N.
c=F(1)
for p in ps[(ps>=3)&(ps<=997)]:c*=1-F(1,(int(p)-1)**2)
assert c*(1-F(1,996))>F(659,1000)
LU={x:ceil(1000*log_interval(F(x))[1]) for x in range(4010000,8000001,10000)}
Q8=q[cols[8]].sum(axis=1).to_numpy();bad=0;worst=(0,1,0)
for n,t in zip(N,Q8):
    n,t=int(n),int(t);a,b=int(num[n//2]),int(den[n//2]);ell=LU[((n+9999)//10000)*10000]
    left=t*ell*ell*b;right=2*659*4300*a*n
    bad+=left>=right
    if left*worst[1]>right*worst[0]:worst=(left,right,n)
result['Q8_upper_test']={'threshold':'43/10','rows_certified_strict':len(q)-bad,'unresolved_by_conservative_test':bad,'worst_conservative_ratio_to_threshold':str(F(worst[0],worst[1])),'N':worst[2]}
result['csv_sha256']=hashlib.file_digest(open(D/'allfactor_gmp.csv','rb'),'sha256').hexdigest()
print(json.dumps(result,indent=2));(D/'summary.json').write_text(json.dumps(result,indent=2)+'\n')
