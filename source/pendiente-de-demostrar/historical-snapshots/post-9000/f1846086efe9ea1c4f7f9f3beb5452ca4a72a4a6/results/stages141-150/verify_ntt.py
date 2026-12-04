"""Exact binary NTT, third-order calculus fixtures, and rotated benchmark."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
from statistics import median
from time import perf_counter
from fractions import Fraction as F
import importlib.util, sys, tracemalloc
import numpy as np
import sympy as sp
import mpmath as mp
P=998244353; ROOT=3
assert sp.isprime(P) and sp.factorint(P-1)=={2:23,7:1,17:1}
assert all(pow(ROOT,(P-1)//q,P)!=1 for q in (2,7,17))
assert (P-1)**2 < 2**63
source=Path(__file__).parent.parent/'stages131-135'/'verify_sparse.py'
assert sha256(source.read_bytes()).hexdigest()=='f754fabf33cee9406278316fe789673f7010be4fec938b3294ada78de17f9ad4'
spec=importlib.util.spec_from_file_location('previous',source)
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)

def square(a):
    L=len(a); assert 0<L<P and np.all((a==0)|(a==1))
    n=1<<(2*L-2).bit_length(); assert n<=2**23
    # Bit reversal and exact modular butterflies; all products fit signed int64.
    v=np.zeros(n,dtype=np.int64);v[:L]=a
    rev=np.zeros(n,dtype=np.int64); idx=np.arange(n,dtype=np.int64)
    for _ in range(n.bit_length()-1):rev=(rev<<1)|(idx&1);idx >>= 1
    v=v[rev]
    def butterflies(v,inverse):
        h=1
        while h<n:
            r=pow(ROOT,(P-1)//(2*h),P)
            if inverse:r=pow(r,P-2,P)
            w=np.empty(h,dtype=np.int64);w[0]=1
            for i in range(1,h):w[i]=int(w[i-1])*r%P
            blocks=v.reshape(-1,2*h);u=blocks[:,:h].copy();t=blocks[:,h:]*w%P
            blocks[:,:h]=(u+t)%P;blocks[:,h:]=(u-t)%P;h*=2
        return v
    v=butterflies(v,False);v=v*v%P;v=butterflies(v[rev],True)*pow(n,P-2,P)%P
    assert np.all(v[2*L-1:]==0) and np.all(v[:2*L-1]<=L)
    return v[:2*L-1]

def ntt_counts(X,prime,spf,omega,groups):
    a=prime[3:X-2:2].astype(np.uint8); pp=square(a);out=[]
    idx=np.arange(3,X-2,2);prev=None
    for z,ns in groups.items():
        b=((omega[idx]==2)&(spf[idx]>z)).astype(np.uint8)
        if prev is None or not np.array_equal(b,prev):ss=square(b);prev=b
        for N in ns:
            k=N//2-3;p=int(pp[k])-int(k%2==0 and a[k//2]);s=int(ss[k])-int(k%2==0 and b[k//2]);assert p>=0 and s>=0 and p%2==s%2==0;out.append((N,p//2,s//2))
    return out

def calculus():
    t,w=sp.symbols('t w'); ell=sp.log(2)
    g=sp.log(2+3*w*t)/(1+w*t)
    assert sp.simplify(sp.diff(g,t,2).subs(t,0)/2-(ell-sp.Rational(21,8))*w*w)==0
    mp.mp.dps=40; log2=mp.log(2); cross=2-mp.pi**2/6
    q=mp.quad(lambda u:mp.log(u)*mp.log(1-u),[0,.5,1]);assert abs(q-cross)<mp.mpf('1e-35')
    c2=6-mp.pi**2/6-4*log2*(log2-mp.mpf(21)/8)-(mp.mpf(3)/2-log2)**2*cross
    print('Third-order coefficient c2',mp.nstr(c2,25),'log-cross integral verified',flush=True)
    for eps in [F(1,1000),F(1,100),F(1,20),F(1,10)]:
        rho=F(1,6)-eps/2
        assert 0<rho<F(1,6) and F(1,2)+3*rho<1 and F(2,3)+2*rho<1 and 1-rho<F(5,6)+eps
    print('Exact rational parameter checks PASS',flush=True)

if __name__=='__main__':
    calculus(); count=0
    for L in range(1,10):
        for k in range(1<<L):
            a=np.array([(k>>i)&1 for i in range(L)],dtype=np.int64)
            assert np.array_equal(square(a),np.convolve(a,a));count+=1
    print('Exhaustive binary NTT squares',count,'PASS',flush=True)
    for X in (10000,50000):
        st=perf_counter();prime,spf,omega=m.tables(X);setup=perf_counter()-st
        groups=defaultdict(list)
        for N in range(X//2+2,X+1,2):groups[m.cutoff(N)].append(N)
        expected=m.direct(prime,spf,omega,groups)
        f={'incremental':lambda:m.packed(X,prime,groups,'incremental'),'sparse':lambda:m.packed(X,prime,groups,'sparse'),'NTT':lambda:ntt_counts(X,prime,spf,omega,groups)}
        times=defaultdict(list);names=list(f)
        for i in range(3):
            for name in names[i:]+names[:i]:
                st=perf_counter();r=f[name]();times[name].append(perf_counter()-st);assert r==expected
        h=[r for r in expected if not prime[r[0]-1] and not prime[r[0]//2]]
        print('X',X,'targets',len(expected),'cutoffs',len(groups),'H',len(h),'PP',sum(r[1] for r in h),'SS',sum(r[2] for r in h),'J',sum(r[1]<=r[2] for r in h),'SHA256',sha256(repr(expected).encode()).hexdigest(),'setup',round(setup,6),flush=True)
        for name in names:
            tracemalloc.start();r=f[name]();_,peak=tracemalloc.get_traced_memory();tracemalloc.stop();assert r==expected
            print(name,'runs',list(map(lambda x:round(x,6),times[name])),'median',round(median(times[name]),6),'peak traced bytes',peak,flush=True)
    print('PASS: all per-target count rows identical; timings implementation-specific',flush=True)
