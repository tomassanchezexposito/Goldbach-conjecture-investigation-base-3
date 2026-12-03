from fractions import Fraction as F
from math import gcd, prod, isqrt, comb
from itertools import combinations

def fac(n):
    out=[]; d=2
    while d*d<=n:
        while n%d==0: out.append(d); n//=d
        d+=1
    if n>1: out.append(n)
    return out

def prime(n): return n>=2 and fac(n)==[n]
def weight(N,z,n):
    if gcd(n,N)>1: return F(0)
    small=[p for p in range(3,z+1) if prime(p) and N%p]
    if any((N-n)%p==0 for p in small): return F(0)
    return prod([F(p-1,p-2) for p in small]+[F(p-1,p-2) for p in set(fac(n)) if p>z],start=F(1))

partition=brackets=triples=0
for N in (16,28,40,64,100,256,1024,4096):
    ts=range(N//3+1,2*N//3+1)
    for z in (3,5,7):
        for y in (3,5,7,11,13):
            ps=[p for p in range(2,y+1) if prime(p)]
            W=prod(ps)
            for weights in ({t:F(int(prime(N-t))) for t in ts},{t:weight(N,z,t) for t in ts}):
                rough=sum((weights[t] for t in ts if gcd(t,W)==1),F(0))
                pp=sum((weights[t] for t in ts if prime(t) and t>y),F(0))
                co=F(0)
                for p in range(y+1,isqrt(2*N//3)+1):
                    if prime(p):
                        for k in range(p,2*N//(3*p)+1):
                            t=p*k
                            if t in weights and all(k%r for r in range(2,p) if prime(r)):
                                co+=weights[t]
                assert rough==pp+co
                partition+=1
                sums=[sum((weights[t] for t in ts if t%d==0),F(0)) for d in [1]]
                for r in range(0,len(ps)+1):
                    v=sum((F((-1)**len(S))*sum((weights[t] for t in ts if t%prod(S)==0),F(0)) for k in range(r+1) for S in combinations(ps,k)),F(0))
                    assert (v>=rough if r%2==0 else v<=rough)
                    brackets+=1
                odd=sum((weights[t] for t in ts if gcd(t,W)==1 and len(fac(t))%2),F(0))
                correction=sum((weights[t] for t in ts if gcd(t,W)==1 and len(fac(t))>=3 and len(fac(t))%2),F(0))
                assert odd==pp+correction
                triples+=1
print(f'partition={partition}; bonferroni={brackets}; odd_factor_correction={triples}; PASS')
