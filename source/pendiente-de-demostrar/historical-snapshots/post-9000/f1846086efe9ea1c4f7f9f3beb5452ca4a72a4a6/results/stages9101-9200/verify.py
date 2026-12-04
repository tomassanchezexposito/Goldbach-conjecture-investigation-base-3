from fractions import Fraction as F
from math import gcd, prod
from itertools import product

def factors(n):
    out=[]; d=2
    while d*d<=n:
        while n%d==0:
            out.append(d); n//=d
        d+=1
    if n>1: out.append(n)
    return out

def lam(n): return (-1)**len(factors(n))
def f(p): return F(p-1,p-2)
def b(N,z,n):
    if n%2==0:return F(0)
    small=[p for p in range(3,z+1) if factors(p)==[p]]
    if any((N-n)%p==0 for p in small):return F(0)
    return prod([f(p) for p in small]+[f(p) for p in set(factors(n)) if p>z],start=F(1))
def expanded(N,z,m,k):
    if (m*k)%2==0:return F(0)
    small=[p for p in range(3,z+1) if factors(p)==[p]]
    if any((N-m*k)%p==0 for p in small):return F(0)
    pm={p for p in factors(m) if p>z}
    pk={p for p in factors(k) if p>z and p not in pm}
    divisors=[F(1)]
    for p in pk:divisors += [u/(p-2) for u in divisors]
    return prod([f(p) for p in small]+[f(p) for p in pm],start=F(1))*sum(divisors)
checks=prime_checks=box_checks=0
for N in (16,64,256,1024,4096):
    for z in (3,5,7,11):
        for m,k in product(range(1,31),repeat=2):
            v=b(N,z,m*k)
            assert v==expanded(N,z,m,k)
            assert lam(m*k)==lam(m)*lam(k)
            assert lam(m)*lam(k)*(lam(m*k)*v)==v
            checks+=1
        for p in range(N//3+1,2*N//3+1):
            if factors(p)==[p]:
                assert (1+lam(p))*b(N,z,p)==0
                prime_checks+=1
        ps=[p for p in range(3,z+1) if factors(p)==[p]]
        Q=2*prod(ps)
        # direct local enumeration
        for p in ps:
            allowed=sum((N-m*k)%p!=0 for m,k in product(range(p),repeat=2))
            assert allowed==p*p-p+1
            assert f(p)*F(allowed,p*p)>1
            box_checks+=1
print(f'factorizations={checks}; prime_weights_zero={prime_checks}; local_density_checks={box_checks}; PASS')
