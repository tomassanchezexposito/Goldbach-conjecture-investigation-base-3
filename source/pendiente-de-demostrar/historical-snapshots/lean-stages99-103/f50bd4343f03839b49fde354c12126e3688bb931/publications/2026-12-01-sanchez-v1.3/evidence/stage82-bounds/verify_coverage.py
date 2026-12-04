"""Independent exact coverage check, without the cube-cutoff classification."""
from math import isqrt
from collections import Counter
from hashlib import sha256
X = 100_000

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

P = {n for n in range(2, X + 1) if prime(n)}
primes = sorted(P)
counts = Counter()
digest = sha256()
for N in range(4, X + 1, 2):
    if N - 1 in P:
        p,q,case = N-1,1,1
    elif N//2 in P:
        p,q,case = N//2,N//2,2
    else:
        p = next(p for p in primes if 2*p < N and N-p in P)
        q,case = N-p,3
        assert p<q and prime(p) and prime(q) and N-2*p==2*q-N
    assert p+q==N and prime(p) and (q==1 or prime(q))
    counts[case] += 1
    digest.update(f'{N},{case},{p},{q}\n'.encode())
assert sum(counts.values())==X//2-1
print('Independent trial-division coverage:', dict(counts))
print('Canonical witness record SHA-256:',digest.hexdigest())
# Strict rational inequalities for the finite separated-constant obstruction.
# ln(188)<6 since e>5/2, and ln(60060)>10 since e<3.
assert 5**6 > 188*2**6 and 3**10 < 60060
assert 14*36*60060 < 3447*100*188
print('Exact rational separation: 14*36/188 < 3447*100/60060: PASS')
