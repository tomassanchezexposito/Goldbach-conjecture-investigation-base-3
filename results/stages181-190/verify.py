"""Independent exact pair-set checks and continuous remainder diagnostics."""
from pathlib import Path
from hashlib import sha256
from math import comb, factorial
from collections import defaultdict
import csv, subprocess, tempfile
import numpy as np
import mpmath as mp
import sympy as sp
root=Path(__file__).parent
mp.mp.dps=50
K=48; ell=mp.log(2); R=mp.mpf(3)/2
L={}; B={(0,0):mp.mpf(1)}
for k in range(1,K+1):
    for i in range(k+1):
        j=k-i; L[i,j]=(-1)**k*mp.mpf(comb(k,i))/k
        if i and j: L[i,j]-=(-1)**k*mp.zeta(k)*comb(k,i)/k
for k in range(1,K+1):
    for i in range(k+1):
        j=k-i
        B[i,j]=mp.fsum((a+b)*L[a,b]*B[i-a,j-b] for a in range(i+1) for b in range(j+1) if a+b)/k
b=[ell-mp.fsum(R**j/j for j in range(1,k+1)) for k in range(K+1)]
c=[mp.fsum((-1)**k*(1-b[i]*b[k-i])*B[i,k-i]*factorial(i)*factorial(k-i) for i in range(k+1)) for k in range(K+1)]
for k in (40,48):
    print('coefficient growth ratio',k,mp.nstr(c[k]/(6*ell*R**k*factorial(k-1)),15),flush=True)
for ti in (12,24,48,60):
    t=mp.mpf(ti)
    def p(x):return 1/(1-x/t)
    def s(x):return mp.log(2-3*x/t)/(1-x/t)
    def y(x):return -mp.log1p(-mp.exp(-x))
    def conv(f,end):return 2*mp.quad(lambda x:mp.exp(-x)*f(x)*f(y(x)),[ell,end])
    val=conv(p,t/2)-conv(s,t/3)
    # Independent quadrature in u instead of x; physical supports imposed on both factors.
    def cu(f,end):return 2*mp.quad(lambda u:f(-mp.log(u))*f(-mp.log1p(-u)),[mp.exp(-end),mp.mpf('.5')])
    other=cu(p,t/2)-cu(s,t/3);assert abs(val-other)<mp.mpf('1e-42')
    terms=[c[k]/t**k for k in range(K+1)]
    least=min(range(K+1),key=lambda k:abs(terms[k])); errs=[abs(val-mp.fsum(terms[:r])) for r in range(1,K+2)]
    best=1+min(range(len(errs)),key=errs.__getitem__)
    r=int(t/6); bound=80*(r+1)*R**r*factorial(r)/t**r+180*mp.exp(-t/3)
    assert errs[r-1]<=bound
    extended=conv(p,t/2)-conv(s,t/2)
    cutoff=(val-extended)*t*mp.exp(t/3)
    print('t',ti,'least term index',least,'best tested r',best,'best error',mp.nstr(errs[best-1],12),'r floor(t/6)',r,'error',mp.nstr(errs[r-1],12),'bound',mp.nstr(bound,12),'scaled cutoff correction',mp.nstr(cutoff,12),flush=True)
# Boolean identity for a fixed cutoff: exact proof by truth-table exhaustion, independent SAT check.
a,bv,e,f=sp.symbols('a b e f',boolean=True)
# a,b indicate strictly above, e,f indicate equal; mutually exclusive.
assumptions=~(a&e)&~(bv&f)
old=(a|e)&(bv|f);new=a&bv;loss=old&(e|f)
assert sp.satisfiable(assumptions & sp.Xor(old&~new,loss)) is False
print('fixed-target loss predicate SAT counterexample: UNSAT',flush=True)
X=73**3+10
spf=np.arange(X+1,dtype=np.int64)
for p in range(2,int(X**.5)+1):
    if spf[p]==p:
        idx=np.arange(p*p,X+1,p); mask=spf[idx]==idx;spf[idx[mask]]=p
P=spf==np.arange(X+1);P[:2]=False
omega=np.zeros(X+1,dtype=np.int8)
for n in range(2,X+1):omega[n]=omega[n//spf[n]]+1
with tempfile.TemporaryDirectory() as td:
    exe=Path(td)/'pairs';subprocess.run(['g++','-std=c++17','-O3','-Wall','-Wextra','-Werror',str(root/'pairs.cpp'),'-o',str(exe)],check=True)
    raw=subprocess.check_output([str(exe)])
actual=defaultdict(set)
for n,k,x,y in csv.reader(raw.decode().splitlines()):
    pair=(int(x),int(y));key=(int(n),k);assert pair not in actual[key];actual[key].add(pair)
ns=sorted({n for z in (3,4,5,10,11,17,29,30,31,59,60,73) for n in range(z**3+3+(z**3+3)%2-2,z**3+3+(z**3+3)%2+3,2)})
total=0; losses=0; lost_pairs=0; h=[]
for n in ns:
    z=0
    while (z+1)**3<=n-3:z+=1
    xs=np.arange(3,n//2,2);ys=n-xs;sem=(omega[xs]==2)&(omega[ys]==2)
    def pairs(mask):return set(zip(map(int,xs[mask]),map(int,ys[mask])))
    expected=pairs(P[xs]&P[ys]);assert expected==actual[n,'P'];total+=len(expected)
    ss=[]
    for d in (-1,0,1):
        v=pairs(sem&(spf[xs]>z+d)&(spf[ys]>z+d));assert v==actual[n,str(d)];ss.append(v);total+=len(v)
    for i,k in enumerate((z,z+1)):
        lost=pairs(sem&(spf[xs]>=k)&(spf[ys]>=k)&((spf[xs]==k)|(spf[ys]==k)))
        assert ss[i+1]<=ss[i] and ss[i]-ss[i+1]==lost
        if lost:assert P[k];losses+=1;lost_pairs+=len(lost)
    if not P[n-1] and not P[n//2]:h.append((n,len(expected),len(ss[1])))
assert set(actual)<={(n,k) for n in ns for k in ('P','-1','0','1')}
print('exact pair-set checks',len(ns)*4,'targets',len(ns),'range',min(ns),max(ns),'pair memberships',total,'loss set checks',len(ns)*2,'positive losses',losses,'lost pair memberships',lost_pairs,'H',len(h),'J',sum(p<=s for _,p,s in h),'minDelta',min(p-s for _,p,s in h),'CSV sha256',sha256(raw).hexdigest(),flush=True)
print('PASS: exact sets; continuous quadrature and coefficient calculations not interval certified')
