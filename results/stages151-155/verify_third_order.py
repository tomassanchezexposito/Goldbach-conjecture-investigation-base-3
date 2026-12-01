"""Exact counts and floating diagnostics for the third-order candidate."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
from math import log, log1p, exp, fsum, pi
import importlib.util
import numpy as np
import sympy as sp
import mpmath as mp
source=Path(__file__).parent.parent/'stages141-150'/'verify_ntt.py'
assert sha256(source.read_bytes()).hexdigest()=='3e0067222254e2e479276aea1076bfaa5724c9e31ea4cefaae24adc8f216250f'
spec=importlib.util.spec_from_file_location('ntt',source); mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
m=mod.m
ell=log(2);c0=1-ell**2;c1=2+3*ell-2*ell**2;c2=6-pi*pi/6-4*ell*(ell-21/8)-(1.5-ell)**2*(2-pi*pi/6)
s,w,d=sp.symbols('s w d');g=sp.log((sp.Rational(2,3)+(w-d)*s)/(sp.Rational(1,3)+d*s))/(1+w*s)
assert sp.simplify(sp.diff(g,s).subs(s,0)-((sp.Rational(3,2)-sp.log(2))*w-sp.Rational(9,2)*d))==0
assert sp.simplify(sp.diff(g.subs(d,0),s,2).subs(s,0)/2-(sp.log(2)-sp.Rational(21,8))*w*w)==0
rng=np.random.default_rng(151)
for q in range(1,40):
    z=rng.integers(-20,21,size=q)+1j*rng.integers(-20,21,size=q)
    assert np.isclose(np.sum(abs(np.fft.fft(z))**2),q*np.sum(abs(z)**2),rtol=1e-12)
print('Symbolic Taylor derivatives and 39 numerical finite Parseval fixtures PASS',flush=True)
mp.mp.dps=35
for t in (30,60,120):
    l=mp.mpf(t)/3
    def gp(u):
        if u<mp.exp(-mp.mpf(t)/2):return mp.mpf(0)
        return 1/(t+mp.log(u))
    def gs(u):
        if u<mp.exp(-mp.mpf(t)/3):return mp.mpf(0)
        v=t+mp.log(u);return mp.log((v-l)/l)/v
    def conv(g,cut):return t*t*mp.quad(lambda u:g(u)*g(1-u),[cut,mp.mpf('.5'),1-cut])
    val=conv(gp,mp.exp(-mp.mpf(t)/2))-conv(gs,mp.exp(-mp.mpf(t)/3))
    a=mp.log(2);b0=1-a*a;b1=2+3*a-2*a*a;b2=6-mp.pi**2/6-4*a*(a-mp.mpf(21)/8)-(mp.mpf(3)/2-a)**2*(2-mp.pi**2/6)
    print('continuous t',t,'scaled third residual',mp.nstr(t**3*(val-b0-b1/t-b2/t**2),12),flush=True)
for X in (100000,200000):
    P,spf,omega=m.tables(X);groups=defaultdict(list)
    for N in range(X//2+2,X+1,2):groups[m.cutoff(N)].append(N)
    rows=m.packed(X,P,groups,'incremental'); nt=mod.ntt_counts(X,P,spf,omega,groups);assert rows==nt
    sample=defaultdict(list)
    for i,(N,pp,ss) in enumerate(rows):
        if X==100000 or i%101==0 or i==len(rows)-1:sample[m.cutoff(N)].append(N)
    expected={N:(p,s) for N,p,s in rows};direct=m.direct(P,spf,omega,sample)
    assert all(expected[N]==(p,s) for N,p,s in direct)
    h=[r for r in rows if not P[r[0]-1] and not P[r[0]//2]]
    primes=np.flatnonzero(P)[1:];C=exp(fsum(log1p(-1/(int(p)-1)**2) for p in primes))
    def factor(n):
        f=1.
        while n>1:
            p=int(spf[n]);
            if p>2:f*=(p-1)/(p-2)
            while n%p==0:n//=p
        return f
    errors=[[],[],[]]
    for N,p,s in h:
        t=log(N);v=(p-s)*t*t/(C*factor(N)*N)
        for a,b in zip(errors,[c0,c0+c1/t,c0+c1/t+c2/t**2]):a.append(abs(v-b))
    print('X',X,'rows',len(rows),'direct_checked',len(direct),'H',len(h),'PP',sum(p for _,p,s in h),'SS',sum(s for _,p,s in h),'J',sum(p<=s for _,p,s in h),'minDelta',min(p-s for _,p,s in h),'digest',sha256(repr(rows).encode()).hexdigest(),flush=True)
    print('C2 truncated',format(C,'.12g'),'relative tail bound',exp(2/(X-1))-1,'absolute error medians', [float(np.median(a)) for a in errors], '90th percentiles',[float(np.quantile(a,.9)) for a in errors],flush=True)
print('PASS: exact count comparisons; floating diagnostics are not certified error bounds.',flush=True)
