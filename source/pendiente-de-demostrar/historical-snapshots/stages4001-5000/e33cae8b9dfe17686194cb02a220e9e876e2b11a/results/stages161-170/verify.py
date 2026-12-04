"""Independent exact per-target comparison and fixed-order coefficient recurrence."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
from math import log, log1p, exp, fsum
import importlib.util
import csv
import numpy as np
import mpmath as mp
import sympy as sp
root=Path(__file__).parent
p=root.parent/'stages141-150'/'verify_ntt.py'
assert sha256(p.read_bytes()).hexdigest()=='3e0067222254e2e479276aea1076bfaa5724c9e31ea4cefaae24adc8f216250f'
spec=importlib.util.spec_from_file_location('ntt',p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
X=220000
P,spf,omega=m.m.tables(X);groups=defaultdict(list)
for n in range(200002,X+1,2):groups[m.m.cutoff(n)].append(n)
rows=m.ntt_counts(X,P,spf,omega,groups)
raw=(root/'direct.csv').read_bytes();direct=[tuple(map(int,r)) for r in csv.reader(raw.decode().splitlines())]
assert rows==direct
h=[r for r in rows if not P[r[0]-1] and not P[r[0]//2]]
print('exact rows',len(rows),'H',len(h),'PP',sum(p for _,p,s in h),'SS',sum(s for _,p,s in h),'J',sum(p<=s for _,p,s in h),'minDelta',min(p-s for _,p,s in h),'zero_PP',sum(p==0 for _,p,s in h),'csv sha256',sha256(raw).hexdigest(),flush=True)
# Mixed moments from the beta integral and independent quadrature.
mp.mp.dps=45
ell=mp.log(2)
a=[(-1)**k*(ell-sum((mp.mpf(3)/2)**j/j for j in range(1,k+1))) for k in range(5)]
M={}
for i in range(5):
    for j in range(5-i):
        M[i,j]=mp.diff(lambda x:mp.diff(lambda y:mp.beta(1+x,1+y),0,j),0,i)
        q=mp.quad(lambda u:mp.log(u)**i*mp.log1p(-u)**j,[0,mp.mpf('.5'),1])
        assert abs(M[i,j]-q)<mp.mpf('1e-36')
c=[sum(((-1)**k-a[i]*a[k-i])*M[i,k-i] for i in range(k+1)) for k in range(5)]
# Symbolic profile recurrence, independent of beta/quadrature calculations.
x=sp.symbols('x');series=sp.series(sp.log(2+3*x)/(1+x),x,0,5).removeO().expand()
for k in range(5):
    assert sp.simplify(series.coeff(x,k)-(-1)**k*(sp.log(2)-sum((sp.Rational(3,2))**j/j for j in range(1,k+1))))==0
print('15 mixed beta derivatives match independent quadrature; 5 symbolic profile coefficients PASS')
print('coefficients', [mp.nstr(v,32) for v in c])
# Only floating diagnostic; C2 truncated at X.
C=exp(fsum(log1p(-1/(int(p)-1)**2) for p in np.flatnonzero(P)[1:]))
errors=[[] for _ in range(5)]
for n,p,s in h:
    z=n;F=1.
    while z>1:
        q=int(spf[z]);F*=(q-1)/(q-2) if q>2 else 1
        while z%q==0:z//=q
    t=log(n);v=(p-s)*t*t/(C*F*n);approx=0.
    for k in range(5):
        approx+=float(c[k])/t**k;errors[k].append(abs(v-approx))
print('normalized absolute error medians', [float(np.median(e)) for e in errors])
print('90th percentiles', [float(np.quantile(e,.9)) for e in errors])
print('finite observations; beta quadrature and floating normalization not interval certified')
