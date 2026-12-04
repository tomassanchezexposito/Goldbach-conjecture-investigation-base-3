"""Equal-task benchmark: complete clean SS pair enumeration, with precomputed tables.
No universal runtime or asymptotic superiority claim.
"""
from verify_modular import trial, prime_sieve, modular
from hashlib import sha256
from statistics import median
from time import perf_counter
from math import isqrt
import sys

X = int(sys.argv[1]) if len(sys.argv)>1 else 10000
F=[trial(n) for n in range(X+1)]
P=prime_sieve(X)
primes=[p for p in range(3,X+1,2) if P[p]]

def direct_clean(N,z):
    out=set()
    for x in range(3,N//2,2):
        y=N-x; a,b=F[x],F[y]
        if len(a)==len(b)==2 and a[0]>z and b[0]>z and len(set(a+b))==4:
            out.add((x,y))
    return out

def mod_clean(N,z):return modular(N,z,P,primes)[0]

# Bitset convolution by reflection is an optional third baseline for candidate
# semiprimes. A common-factor check is still necessary to ensure four distinct factors.
# For this experiment the two comparable methods below are sufficient.

def batch(fn):
    z=1; total=0; digest=sha256(); start=perf_counter()
    for N in range(8,X+1,2):
        while (z+1)**3<=N-3:z+=1
        pairs=fn(N,z); total+=len(pairs)
        digest.update((str(N)+':'+str(sorted(pairs))+'\n').encode())
    return perf_counter()-start,total,digest.hexdigest()

# Alternate order to reduce systematic warm-up bias.
a=[];b=[]; reference=None
for i in range(5):
    order=[('direct',direct_clean),('modular',mod_clean)]
    if i%2:order.reverse()
    for label,fn in order:
        elapsed,count,digest=batch(fn)
        if reference is None:reference=(count,digest)
        assert reference==(count,digest)
        (a if label=='direct' else b).append(elapsed)
print('Identical task: full clean-SS pair sets on every even N from 8 to',X)
print('Precomputation excluded; both perform identical output serialization and hashing.')
print('Clean pairs:',reference[0],'SHA256:',reference[1])
print('Direct seconds:',[round(v,6) for v in a]);print('Modular seconds:',[round(v,6) for v in b])
print('Median direct %.6f s, modular %.6f s, measured ratio %.3f'%(median(a),median(b),median(a)/median(b)))
print('Timing is machine- and implementation-specific; no asymptotic claim.')
