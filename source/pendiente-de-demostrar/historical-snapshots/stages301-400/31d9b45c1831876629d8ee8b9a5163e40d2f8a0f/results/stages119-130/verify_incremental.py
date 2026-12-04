"""Exact moving-cutoff pair counts, independent vectorised baseline and packed updates.
Counts use only integer arithmetic; diagnostic normalisation is floating point.
"""
from bisect import bisect_right
from collections import defaultdict
from hashlib import sha256
from math import isqrt, log, log1p, exp, fsum
from statistics import median
from time import perf_counter
import tracemalloc
import numpy as np


def cutoff(n):
    z=1
    while (z+1)**3<=n-3: z+=1
    return z


def tables(X):
    P=np.ones(X+1,dtype=np.bool_); P[:2]=False
    for p in range(2,isqrt(X)+1):
        if P[p]: P[p*p::p]=False
    least=list(range(X+1))
    for p in range(2,isqrt(X)+1):
        if least[p]==p:
            for n in range(p*p,X+1,p):
                if least[n]==n: least[n]=p
    omega=np.zeros(X+1,dtype=np.uint8)
    for n in range(2,X+1): omega[n]=int(omega[n//least[n]])+1
    assert np.array_equal(P,omega==1)
    return P,np.array(least,dtype=np.int64),omega,[int(p) for p in np.flatnonzero(P) if p>2]


def direct(X,P,least,omega,targets):
    out=[]
    for N in targets:
        z=cutoff(N); x=np.arange(3,N//2,2,dtype=np.int64);y=N-x
        pp=np.count_nonzero(P[x]&P[y]);ss=np.count_nonzero((omega[x]==2)&(omega[y]==2)&(least[x]>z)&(least[y]>z))
        out.append((N,int(pp),int(ss)))
    return out


def pack(a,w):
    assert 256**w>len(a)
    b=bytearray(w*len(a));b[::w]=a
    return int.from_bytes(b,'little')


def digit(raw,w,k):return int.from_bytes(raw[w*k:w*(k+1)],'little')


def packed(X,P,least,omega,primes,targets,incremental):
    del least,omega  # product enumeration is independent of the baseline factor sieve
    groups=defaultdict(list)
    for n in targets:groups[cutoff(n)].append(n)
    L=(X-6)//2+1;w=max(1,(L.bit_length()+7)//8)
    assert 256**w>L
    a=bytearray(P[3:X-2:2].astype(np.uint8).tobytes());assert len(a)==L
    A=pack(a,w);pr=(A*A).to_bytes(w*(2*L-1),'little')
    buckets=defaultdict(list);minz=min(groups)
    for r in primes[bisect_right(primes,minz):bisect_right(primes,isqrt(X-3))]:
        for s in primes[bisect_right(primes,r-1):bisect_right(primes,(X-3)//r)]:
            buckets[r].append((r*s-3)//2)
    b=bytearray(L)
    for xs in buckets.values():
        for i in xs: assert not b[i];b[i]=1
    B=pack(b,w); C=B*B; prev=minz;out={};updates=0;removed=0
    for z,ns in sorted(groups.items()):
        d=bytearray(L)
        for r in range(prev+1,z+1):
            for i in buckets.get(r,()):assert b[i];b[i]=0;d[i]=1;removed+=1
        if z!=prev:
            if incremental:
                D=pack(d,w); C=C-2*B*D+D*D;B-=D;updates+=1
                assert B>=0 and C>=0
            else:
                B=pack(b,w);C=B*B
        prev=z
        raw=C.to_bytes(w*(2*L-1),'little')
        for N in ns:
            k=N//2-3;pd=int(k%2==0 and a[k//2]);sd=int(k%2==0 and b[k//2]);pc=digit(pr,w,k)-pd;sc=digit(raw,w,k)-sd
            assert pc>=0 and sc>=0 and pc%2==sc%2==0
            out[N]=(N,pc//2,sc//2)
    assert B==pack(b,w) and C==B*B
    return [out[n] for n in targets],updates,removed


def F(n,least):
    v=1.0
    while n>1:
        p=int(least[n]);
        if p>2:v*=(p-1)/(p-2)
        while n%p==0:n//=p
    return v


def diagnostic(rows,P,least,primes):
    X=len(P)-1; C=exp(fsum(log1p(-1/(p-1)**2) for p in primes));ell=log(2)
    h=[r for r in rows if not P[r[0]-1] and not P[r[0]//2]];J=[r for r in h if r[1]<=r[2]]
    print('H',len(h),'PP',sum(r[1] for r in h),'SS',sum(r[2] for r in h),'J',len(J),flush=True)
    if not J:print('Refined J* empty by Delta*>=Delta; no independent D counts claimed.')
    else:print('J* membership not computed for nonpositive targets:',J[:20])
    n=np.array([r[0] for r in h],dtype=float);m=np.array([C*F(r[0],least)*r[0]/log(r[0])**2 for r in h]);t=np.log(n)
    p=np.array([r[1] for r in h])/m;s=np.array([r[2] for r in h])/m
    for name,y,first,second in [('PP',p,1,1+2/t),('SS',s,ell**2,ell**2+(2*ell**2-3*ell)/t),('Delta',p-s,1-ell**2,1-ell**2+(2+3*ell-2*ell**2)/t)]:
        print(name,'normalised abs-error quantiles [0.5,0.9,0.99,1]',np.quantile(abs(y-first),[.5,.9,.99,1]).round(6).tolist(),np.quantile(abs(y-second),[.5,.9,.99,1]).round(6).tolist(),'largest second-order error target',int(n[np.argmax(abs(y-second))]))
    print('C2 truncated at',X,'=',format(C,'.12g'),'omitted relative error bounded by',format(exp(2/(X-1))-1,'.6g'),'; floating diagnostics only.')


def run(X):
    start=perf_counter();P,least,omega,primes=tables(X);setup=perf_counter()-start;targets=list(range(X//2+2,X+1,2));print('Range',targets[0],targets[-1],len(targets),'cutoffs',len({cutoff(n) for n in targets}),'common table setup seconds',round(setup,6),flush=True)
    funcs={'direct':lambda:direct(X,P,least,omega,targets),'packed':lambda:packed(X,P,least,omega,primes,targets,False)[0],'incremental':lambda:packed(X,P,least,omega,primes,targets,True)[0]}
    timings=defaultdict(list);expected=None
    modes=list(funcs)
    for i in range(3):
        for name in modes[i:]+modes[:i]:
            st=perf_counter();result=funcs[name]();timings[name].append(perf_counter()-st)
            if expected is None:expected=result
            else:assert result==expected,(X,name)
    for name in modes:
        if X<=10000:
            tracemalloc.start();r=funcs[name]();peak=tracemalloc.get_traced_memory()[1];tracemalloc.stop();assert r==expected
        else:peak='not measured'
        print(name,'seconds',list(map(lambda x:round(x,6),timings[name])),'median',round(median(timings[name]),6),'median+common setup',round(median(timings[name])+setup,6),'peak traced bytes',peak,flush=True)
    got,updates,removed=packed(X,P,least,omega,primes,targets,True);assert got==expected
    print('Exact ordered output SHA256',sha256(repr(expected).encode()).hexdigest(),'updates',updates,'removed endpoints',removed,flush=True)
    diagnostic(expected,P,least,primes)


def fixtures():
    count=0
    for L in range(1,11):
        w=1
        for m in range(1<<L):
            a=bytearray((m>>i)&1 for i in range(L));A=pack(a,w);raw=(A*A).to_bytes(w*(2*L-1),'little')
            assert all(digit(raw,w,k)==sum(a[i]*a[k-i] for i in range(L) if 0<=k-i<L) for k in range(2*L-1));count+=1
    print('Exhaustive binary radix fixtures',count,'PASS',flush=True)

if __name__=='__main__':
    import sys
    fixtures()
    for X in map(int,sys.argv[1:] or ['10000','100000']):run(X)
    print('PASS: exact finite counts; no universal or analytic proof inferred.')
