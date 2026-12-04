"""Independent exact checks of the finite residual-counting identities.
Method 1: Eratosthenes. Method 2: trial division. No coverage scan.
"""
from math import isqrt
from fractions import Fraction
from itertools import accumulate

X = 100_000
def sieve(x):
    p = bytearray(b'\1') * (x+1)
    p[:2] = b'\0\0'
    for k in range(2, isqrt(x)+1):
        if p[k]:
            p[k*k::k] = b'\0' * ((x-k*k)//k+1)
    return list(map(bool,p))

def trial(x):
    return [False,False] + [all(n%d for d in range(2,isqrt(n)+1))
                              for n in range(2,x+1)]

def check(p):
    pi = list(accumulate(p))
    t = list(accumulate([False]+[p[n] and p[2*n-1] for n in range(1,X//2+1)]))
    a=b=i=h=0
    for x in range(4,X+1):
        if x%2==0:
            u,v=p[x-1],p[x//2]
            a+=u; b+=v; i+=u and v; h+=not(u or v)
        assert (a,b,i,h)==(pi[x-1]-1,pi[x//2],t[x//2],
                           x//2-pi[x-1]-pi[x//2]+t[x//2])
        assert a+(b-i)+h==x//2-1
    return a,b,i,h

p,q=sieve(X),trial(X)
assert p==q
counts=check(p)
assert counts==check(q)
print(f"Two exact methods: {X-3} thresholds PASS; A,B,A intersection B,H={counts}")
for r in range(2,100):
    if p[r]:
        bad=sum((n*(2*n-1))%r==0 for n in range(r))
        assert bad==(1 if r==2 else 2)
        assert r-bad>0
        local=(1-Fraction(bad,r))/(1-Fraction(1,r))**2
        assert local==(2 if r==2 else 1-Fraction(1,(r-1)**2))
print("Local residues and rational factors at primes below 100: PASS")
