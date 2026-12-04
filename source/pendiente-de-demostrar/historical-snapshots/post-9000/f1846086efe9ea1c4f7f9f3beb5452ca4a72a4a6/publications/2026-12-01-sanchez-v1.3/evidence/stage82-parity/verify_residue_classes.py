"""Finite CRT checks; the proof of infinitude is in the ledger delta."""
from math import gcd, isqrt

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def crt(residues, moduli):
    a, m = 0, 1
    for r, q in zip(residues, moduli):
        assert gcd(m, q) == 1
        a += m * (((r-a) * pow(m, -1, q)) % q)
        m *= q
    return a, m

P = [3, 5, 7]
count = 0
for W in (30, 210, 2310):
    qs = []
    j = 11
    while len(qs) < len(P) + 2:
        if prime(j) and gcd(j, W) == 1:
            qs.append(j)
        j += 2
    for a in range(0, W, 2):
        x, M = crt([a, 0, 1, *P], [W, *qs])
        N = x + 2*M
        assert N % W == a and N % 2 == 0
        assert N//2 % qs[0] == 0 and N//2 > qs[0]
        assert (N-1) % qs[1] == 0 and N-1 > qs[1]
        assert all((N-p) % r == 0 and N-p > r and 2*p < N
                   for p,r in zip(P, qs[2:]))
        count += 1
print('CRT verified residue classes:', count)
