"""Finite beta coefficient recurrence, truncation diagnostics, and independent transition checks."""
from pathlib import Path
from hashlib import sha256
from math import comb, factorial, log, log1p, exp, fsum
import csv, subprocess, tempfile
import numpy as np
import mpmath as mp
import sympy as sp
root=Path(__file__).parent
mp.mp.dps=75
K=32
ell=mp.log(2); R=mp.mpf(3)/2
# Coefficients of log B(1+x,1+y) from the log-Gamma expansion.
L={}; B={(0,0):mp.mpf(1)}
for k in range(1,K+1):
    for i in range(k+1):
        j=k-i
        L[i,j]=(-1)**k*mp.mpf(comb(k,i))/k
        if i and j: L[i,j]-=(-1)**k*mp.zeta(k)*comb(k,i)/k
# Euler operator identity: E(B)=B E(log B).
for k in range(1,K+1):
    for i in range(k+1):
        j=k-i
        B[i,j]=mp.fsum((a+b)*L[a,b]*B[i-a,j-b] for a in range(i+1) for b in range(j+1) if a+b)/k
M={(i,j):B[i,j]*factorial(i)*factorial(j) for i,j in B}
for i,j in M:
    assert abs(M[i,j]-M[j,i]) <= mp.mpf('1e-50')*max(1,abs(M[i,j]))
for i in range(7):
    for j in range(7-i):
        q=mp.quad(lambda u: mp.log(u)**i*mp.log1p(-u)**j,[0,mp.mpf('.5'),1])
        assert abs(M[i,j]-q)<mp.mpf('1e-60')
b=[ell-mp.fsum(R**j/j for j in range(1,k+1)) for k in range(K+1)]
c=[mp.fsum(((-1)**k)*(1-b[i]*b[k-i])*M[i,k-i] for i in range(k+1)) for k in range(K+1)]
x=sp.symbols('x');series=sp.series(sp.log(2+3*x)/(1+x),x,0,9).removeO().expand()
for k in range(9):assert sp.simplify(series.coeff(x,k)-(-1)**k*(sp.log(2)-sum(sp.Rational(3,2)**j/j for j in range(1,k+1))))==0
print('28 moment quadratures; 9 symbolic coefficients PASS')
print('c0..c8:',[mp.nstr(v,17) for v in c[:9]])
for k in (4,8,12,16,24,32):
    print('growth ratio k',k,mp.nstr(c[k]/(6*ell*R**k*factorial(k-1)),14))
for t in (12,30,60):
    least=min(range(K+1),key=lambda k:abs(c[k]/mp.mpf(t)**k))
    print('least term t',t,'k',least,'within 0..32 (not optimal remainder)')
# Independent Python SPF and direct count, not the C++ factor-product enumeration.
X=76**3+20
spf=np.arange(X+1,dtype=np.int64)
for p in range(2,int(X**.5)+1):
    if spf[p]==p:
        idx=np.arange(p*p,X+1,p);b0=spf[idx]==idx;spf[idx[b0]]=p
P=spf==np.arange(X+1);P[:2]=False
omega=np.zeros(X+1,dtype=np.int8)
for n in range(2,X+1):omega[n]=omega[n//spf[n]]+1
with tempfile.TemporaryDirectory() as td:
    exe=Path(td)/'direct';subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(root/'transitions.cpp'),'-o',str(exe)],check=True)
    raw=subprocess.check_output([str(exe)])
rows=[tuple(map(int,r)) for r in csv.reader(raw.decode().splitlines())]
expected=sorted({n for z in range(3,77) for n in range(z**3+3+(z**3+3)%2-4,z**3+3+(z**3+3)%2+5,2)})
assert [r[0] for r in rows]==expected
h=[];drops=0;composite_drops=0
for n,z,p,s0,s1,s2 in rows:
    assert z**3<=n-3<(z+1)**3
    a=np.arange(3,n//2,2);b1=n-a
    assert p==int(np.count_nonzero(P[a]&P[b1]))
    sa=(omega[a]==2);sb=(omega[b1]==2);r=spf[a];s=spf[b1]
    counts=[int(np.count_nonzero(sa&sb&(r>k)&(s>k))) for k in (z-1,z,z+1)]
    assert counts==[s0,s1,s2]
    for k,before,after in [(z,s0,s1),(z+1,s1,s2)]:
        lost=int(np.count_nonzero(sa&sb&(r>=k)&(s>=k)&((r==k)|(s==k))))
        assert before-after==lost
        if lost: drops+=1;composite_drops+=int(not P[k])
    if not P[n-1] and not P[n//2]:h.append((n,p,s1))
assert composite_drops==0
print('transition rows',len(rows),'range',rows[0][0],rows[-1][0],'H',len(h),'J',sum(p<=s for _,p,s in h),'minDelta',min(p-s for _,p,s in h),'positive fixed-N cutoff drops',drops,'composite-cutoff drops',composite_drops,'CSV sha256',sha256(raw).hexdigest())
# Truncation study on the independently verified prior interval, not a new verification range.
prev=root.parent/'stages161-170'/'direct.csv'
assert sha256(prev.read_bytes()).hexdigest()=='ecc48572a1ab7a97e026fa1c588eb5250457f88b5354dea70dc243a3de1b57dc'
old=[tuple(map(int,r)) for r in csv.reader(prev.read_text().splitlines())];old=[r for r in old if not P[r[0]-1] and not P[r[0]//2]]
C=exp(fsum(log1p(-1/(int(p)-1)**2) for p in np.flatnonzero(P)[1:] if p<=220000))
errs=[[] for _ in range(20)]
for n,p,s in old:
    z=n;F=1.
    while z>1:
        q=int(spf[z]);F*=(q-1)/(q-2) if q>2 else 1
        while z%q==0:z//=q
    t=log(n);v=(p-s)*t*t/(C*F*n);approx=0.
    for k in range(20):
        approx+=float(c[k])/t**k;errs[k].append(abs(v-approx))
med=[float(np.median(e)) for e in errs]
print('prior interval residual targets',len(old),'median errors orders 1..20',[round(v,9) for v in med])
print('best tested median order',1+int(np.argmin(med)), 'not a universal optimum')
print('PASS: exact finite counts; coefficient/normalization diagnostics not interval-certified')
