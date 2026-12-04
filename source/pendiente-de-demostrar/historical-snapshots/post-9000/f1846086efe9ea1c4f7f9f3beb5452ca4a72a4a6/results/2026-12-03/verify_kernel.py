"""Finite exact cross-check of T74.1/2/3 local algebra. No asymptotic verification."""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd, prod
import hashlib, json, sys, time
import sympy as sp
@lru_cache(None)
def fac(n):
    out={}; d=2
    while d*d<=n:
        while n%d==0: out[d]=out.get(d,0)+1; n//=d
        d+=1
    if n>1: out[n]=out.get(n,0)+1
    return out
@lru_cache(None)
def mu(n):
    f=fac(n); return 0 if any(e>1 for e in f.values()) else (-1)**len(f)
@lru_cache(None)
def phi(n): return sum(gcd(n,k)==1 for k in range(1,n+1))
def g(N,n,removed=0):
    if removed and n%removed==0: return F(0)
    return prod((F(1,p**j) if N%p==0 else F(-1,p**j*(p-1)) for p,j in fac(n).items()),start=F(1))
@lru_cache(None)
def A(N,U):return sum((F(mu(d),phi(d)) for d in range(1,U+1) if gcd(d,N)==1),F(0))
@lru_cache(None)
def smu(n): return int(sp.mobius(n))
@lru_cache(None)
def sphi(n): return int(sp.totient(n))
def conv(N,n,p=0):
    return sum((F(smu(n//k),n//k)*g(N,k,p) for k in sp.divisors(n)),F(0))
Ns=[2,6,16,28,210,2310,510510,9699690,prod([2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]),2**80]
ps=[3,5,7,11,13,17,19,23]
rows=[]; counts={'convolution':0,'shared_prime':0,'kernel_coefficients':0,'boundary':0}
for N in Ns:
    for n in range(1,129):
        a=F(mu(n),phi(n)) if gcd(n,N)==1 else F(0)
        assert a==conv(N,n)
        counts['convolution']+=1
    for p in ps:
        if N%p==0:continue
        for j in (1,2,3):
            for U in (1,2,3,5,8,13,16):
                # Direct denominator by independently implemented totient on the other route.
                direct=sum((F(smu(d),sphi(d*p**j)) for d in range(1,U+1) if gcd(d,N)==1),F(0))
                removed=sum((conv(N,d,p) for d in range(1,U+1)),F(0))/phi(p**j)
                split=A(N,U)/phi(p**j)+A(N*p,U//p)/((p-1)**2*p**j)
                assert direct==removed==split
                rows.append(f'{N},{p},{j},{U},{direct}\n');counts['shared_prime']+=1
    for U in (1,2,3,5,8,13,16):
        for V in (1,2,3,5,8,13,16):
            for p in [2]+ps:
                if N%p==0 or p>V:continue
                powers=[]; m=p
                while m<=V:powers.append(m);m*=p
                direct=sum((F(smu(d),sphi(d*m)) for d in range(1,U+1) if gcd(d,N)==1 for m in powers),F(0))
                corrected=A(N,U)*sum((F(1,phi(m)) for m in powers),F(0))+F(1-F(1,powers[-1]),(p-1)**3)*A(N*p,U//p)
                assert direct==corrected
                counts['kernel_coefficients']+=1
assert A(16,3)==F(1,2)
assert F(1,phi(3))-F(1,phi(9))==F(1,3)
assert A(16,3)/phi(3)==F(1,4)
counts['boundary']=3
print(json.dumps({'counts':counts,'sha256_shared_prime_rows':hashlib.sha256(''.join(rows).encode()).hexdigest(),'python':sys.version.split()[0],'sympy':sp.__version__,'status':'PASS'},sort_keys=True))
