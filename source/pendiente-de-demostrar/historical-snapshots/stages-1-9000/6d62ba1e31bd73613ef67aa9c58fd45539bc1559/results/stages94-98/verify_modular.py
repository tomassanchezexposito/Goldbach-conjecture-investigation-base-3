"""Stages 94–98: independent exact endpoint and factor-progression enumeration.
Finite experiment only; no universal existence or speed claim.
"""
from collections import Counter
from hashlib import sha256
from math import isqrt, gcd
from time import perf_counter
import json
import sys

X = int(sys.argv[1]) if len(sys.argv)>1 else 10_000
assert X>=8 and X%2==0

def trial(n):
    factors=[]
    d=2
    while d*d<=n:
        while n%d==0:
            factors.append(d); n//=d
        d+=1
    if n>1: factors.append(n)
    return tuple(factors)

def prime_sieve(n):
    p=bytearray(b'\1')*(n+1); p[:2]=b'\0\0'
    for r in range(2,isqrt(n)+1):
        if p[r]: p[r*r::r]=b'\0'*((n-r*r)//r+1)
    return p

def direct(N,z,F):
    pp=0; shared=set(); squares=set(); clean=set()
    for x in range(3,N//2,2):
        y=N-x; a,b=F[x],F[y]
        if len(a)==len(b)==1: pp+=1
        if len(a)==len(b)==2 and a[0]>z and b[0]>z:
            if set(a)&set(b): shared.add((x,y))
            if a[0]==a[1] or b[0]==b[1]: squares.add((x,y))
            if len(set(a+b))==4: clean.add((x,y))
    return pp,shared,squares,clean

def modular(N,z,P,primes):
    # Each semiprime is written with its smaller factor first; x<y fixes orientation.
    # s>=r+2, u>=t+2, and 2*r*s<N. Keep the four factors distinct.
    clean=set(); blocks=terms=0
    for r in primes:
        if r<=z: continue
        if 2*r*(r+2)>=N: break
        for t in primes:
            if t<=z or t==r: continue
            if t*(t+2)+r*(r+2)>N: break
            lo=r+2
            hi=min((N-1)//(2*r),(N-t*(t+2))//r)
            if hi<lo: continue
            blocks+=1
            residue=N*pow(r,-1,t)%t
            s0=lo+(residue-lo)%t
            if s0%2==0:s0+=t
            for s in range(s0,hi+1,2*t):
                terms+=1
                if not P[s] or s==t:continue
                y=N-r*s
                assert y%t==0
                u=y//t
                assert u>t and 2*r*s<N and u%2==1
                if not P[u] or u==r or u==s:continue
                key=(r*s,y)
                assert key not in clean, (N,key,r,s,t,u)
                clean.add(key)
    return clean,blocks,terms

def shared_via_quotient(N,z,P,primes):
    shared=set(); bound=0; large=[]
    for r in primes:
        if r<=z:continue
        if r*(z+1)*2>=N:break
        if N%r:continue
        large.append(r)
        m=N//r
        # Number of odd integers >= z+1 and strictly below m/2.
        hi=(m-1)//2
        lo=z+1 if (z+1)%2 else z+2
        bound+=max(0,(hi-lo)//2+1)
        for s in range(lo,hi+1,2):
            t=m-s
            if P[s] and P[t]:
                x,y=r*s,r*t
                assert (x,y) not in shared
                shared.add((x,y))
    return shared,bound,large

def square_via_primes(N,z,P,F,primes):
    out=set()
    for r in primes:
        if r<=z:continue
        if r*r>N-3:break
        y=N-r*r
        if y!=r*r and len(F[y])==2 and F[y][0]>z:
            out.add(tuple(sorted((r*r,y))))
    return out

def main():
    F=[trial(n) for n in range(X+1)]
    P=prime_sieve(X)
    assert all(bool(P[n])==(len(F[n])==1) for n in range(X+1))
    primes=[p for p in range(3,X+1,2) if P[p]]
    digest=sha256(); totals=Counter(); first={}; z=1
    td=tm=tq=0.0
    for N in range(8,X+1,2):
        while (z+1)**3<=N-3:z+=1
        residual=not P[N-1] and not P[N//2]
        t=perf_counter(); pp,shared,squares,clean=direct(N,z,F); td+=perf_counter()-t
        t=perf_counter(); generated,blocks,terms=modular(N,z,P,primes); tm+=perf_counter()-t
        t=perf_counter(); shared2,bound,large=shared_via_quotient(N,z,P,primes); squares2=square_via_primes(N,z,P,F,primes); tq+=perf_counter()-t
        assert clean==generated and shared==shared2 and squares==squares2,(N,clean^generated,shared^shared2,squares^squares2)
        all_large={r for r in F[N//2] if r>z and r%2}
        assert len(all_large)<=2 and set(large)<=all_large
        assert len(shared)<=bound and 2*(z+1)*bound<=N
        assert len(squares)<=sum(P[r] for r in range(z+1,isqrt(N-3)+1))
        assert all(gcd(x,y)==1 and len(set(F[x]+F[y]))==4 for x,y in clean)
        assert all(N%8==2 for x,y in squares if isqrt(x)**2==x and isqrt(y)**2==y)
        D=len(shared|squares); ss=D+len(clean); delta=pp-ss; star=pp-len(clean)
        assert star==delta+D and (pp>0)==(star>-len(clean))
        if residual:
            totals.update(residual=1,PP=pp,SS=ss,shared=len(shared),squares=len(squares),overlap=len(shared&squares),D=D,SS0=len(clean),J=int(delta<=0),J_star=int(star<=0),improved=int(D>0))
            if clean and 'first_clean' not in first:first['first_clean']=[N,*min(clean)]
        totals.update(targets=1,endpoint_positions=(N//2-2)//2,modular_blocks=blocks,modular_terms=terms)
        digest.update((json.dumps([N,pp,sorted(shared),sorted(squares),sorted(clean)],separators=(',',':'))+'\n').encode())
    print('Exact trial factorization and Eratosthenes primality agree on all integers through',X)
    print('All complete pair-set comparisons PASS (direct vs modular / quotient / square).')
    print('Totals:',json.dumps(dict(totals),sort_keys=True)); print('Witness:',first)
    print('Record SHA256:',digest.hexdigest())
    print('Local timings (seconds, non-deterministic): direct=%.6f modular=%.6f quotient+square=%.6f'%(td,tm,tq))
    print('Scope: finite verification only; no universal existence assertion.')

if __name__=='__main__':main()
