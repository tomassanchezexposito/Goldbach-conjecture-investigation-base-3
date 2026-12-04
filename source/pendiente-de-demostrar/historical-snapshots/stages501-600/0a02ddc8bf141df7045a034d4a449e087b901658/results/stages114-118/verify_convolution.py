"""Exact packed-integer convolutions, independent trial factor baseline.
No floating point arithmetic in counts; no universal coverage claim.
"""
from collections import defaultdict
from math import isqrt, log
from hashlib import sha256
from time import perf_counter
from statistics import median
import tracemalloc
import sympy as sp
import mpmath as mp

X=10000

def trial(n):
    out=[]
    p=2
    while p*p<=n:
        while n%p==0:out.append(p);n//=p
        p+=1
    if n>1:out.append(n)
    return tuple(out)

def cutoff(n):
    z=1
    while (z+1)**3<=n-3:z+=1
    return z

def tables():
    P=bytearray(b'\1')*(X+1);P[:2]=b'\0\0'
    for r in range(2,isqrt(X)+1):
        if P[r]:P[r*r::r]=b'\0'*((X-r*r)//r+1)
    # Independent factor table for direct count; product enumeration for packed count.
    F=[trial(n) for n in range(X+1)]
    assert all(bool(P[n])==(len(F[n])==1) for n in range(X+1))
    primes=[p for p in range(3,X+1,2) if P[p]]
    return P,F,primes

def direct(F,targets):
    out=[]
    for N in targets:
        z=cutoff(N);pp=ss=0
        for x in range(3,N//2,2):
            a,b=F[x],F[N-x]
            pp+=len(a)==len(b)==1
            ss+=len(a)==len(b)==2 and a[0]>z and b[0]>z
        out.append((N,pp,ss))
    return out

def square_coeff(a):
    # a[i] in {0,1}; coefficient of square <= len(a), strictly below base.
    w=max(1,(len(a).bit_length()+7)//8)
    assert 256**w>len(a)
    b=bytearray(w*len(a));b[::w]=a
    x=int.from_bytes(b,'little'); raw=(x*x).to_bytes(w*(2*len(a)-1),'little')
    return raw,w

def coefficient(raw,w,i):return int.from_bytes(raw[w*i:w*(i+1)],'little')

def packed(P,primes,targets):
    groups=defaultdict(list)
    for N in targets:groups[cutoff(N)].append(N)
    # coordinates x=3+2a, convolution index is N/2-3.
    a=bytearray(P[3:X-2:2]);raw,w=square_coeff(a)
    out={}
    for z,ns in groups.items():
        top=max(ns);b=bytearray((top-6)//2+1)
        for r in primes:
            if r<=z:continue
            if r*r>top-3:break
            for s in primes:
                if s<r:continue
                if r*s>top-3:break
                idx=(r*s-3)//2
                assert b[idx]==0
                b[idx]=1
        sr,sw=square_coeff(b)
        for N in ns:
            k=N//2-3
            pd=int(N%4==2 and P[N//2]);sd=int(k%2==0 and b[k//2])
            pc=coefficient(raw,w,k)-pd;sc=coefficient(sr,sw,k)-sd
            assert pc>=0 and sc>=0 and pc%2==sc%2==0
            out[N]=(N,pc//2,sc//2)
    return [out[n] for n in targets]

def run():
    P,F,primes=tables(); targets=list(range(X//2+2,X+1,2))
    expected=direct(F,targets);assert packed(P,primes,targets)==expected
    times={'direct':[],'packed':[]}
    for i in range(3):
        for m in (('direct','packed') if i%2==0 else ('packed','direct')):
            t=perf_counter();r=direct(F,targets) if m=='direct' else packed(P,primes,targets);times[m].append(perf_counter()-t);assert r==expected
    peaks={}
    for m in times:
        tracemalloc.start();r=direct(F,targets) if m=='direct' else packed(P,primes,targets);peaks[m]=tracemalloc.get_traced_memory()[1];tracemalloc.stop();assert r==expected
    h=[r for r in expected if not P[r[0]-1] and not P[r[0]//2]]
    print('Exact counts:',len(targets),'targets; cutoff groups',len({cutoff(n) for n in targets}),'; H',len(h))
    print('PP,SS on H:',sum(r[1] for r in h),sum(r[2] for r in h),'; nonpositive balances',sum(p<=s for _,p,s in h))
    print('Record SHA256:',sha256(repr(expected).encode()).hexdigest())
    for m in times:print(m,'seconds', [round(t,6) for t in times[m]],'median',round(median(times[m]),6),'peak traced bytes',peaks[m])
    print('Table setup excluded equally; all per-cutoff product construction and output included; peak traced allocations measured separately (not RSS).')
    # Independent symbolic expansion in h=1/log N, w=log(v/N), d=log L-log N/3.
    hvar,w,d=sp.symbols('h w d', real=True)
    g=hvar/(1+w*hvar)*sp.log((sp.Rational(2,3)+(w-d)*hvar)/(sp.Rational(1,3)+d*hvar))
    series=sp.series(g,hvar,0,3).removeO().expand()
    ell=sp.log(2)
    assert sp.simplify(series-(ell*hvar+((sp.Rational(3,2)-ell)*w-sp.Rational(9,2)*d)*hvar**2))==0
    assert sp.integrate(sp.log(sp.Symbol('u',positive=True)),(sp.Symbol('u',positive=True),0,1))==-1
    c=2+3*ell-2*ell**2
    print('Symbolic second-order coefficient:',c,'=',sp.N(c,16))
    # Continuous convolution at target-scaled cutoff L=N^(1/3); no actual prime prediction test.
    mp.mp.dps=35;ellm=mp.log(2)
    for T in (30,60,120):
        ep=mp.exp(-mp.mpf(T)/2);es=mp.exp(-mp.mpf(T)/3)
        gp=lambda v:1/(T+mp.log(v))
        gs=lambda v:mp.log((T+mp.log(v)-mp.mpf(T)/3)/(mp.mpf(T)/3))/(T+mp.log(v))
        Pn=2*T*T*mp.quad(lambda v:gp(v)*gp(1-v),[ep,mp.mpf('0.5')])
        Sn=2*T*T*mp.quad(lambda v:gs(v)*gs(1-v),[es,mp.mpf('0.5')])
        print('Continuous T=',T,'scaled PP correction',mp.nstr(T*(Pn-1),10),'scaled SS correction',mp.nstr(T*(Sn-ellm**2),10),'scaled Delta correction',mp.nstr(T*(Pn-Sn-1+ellm**2),10))
    print('PASS: exact convolution and symbolic expansion; analytic number theory not independently certified.')
if __name__=='__main__':run()
