"""Independent finite audit of the supplied residual-set statistics.
Counts and factor products are exact; displayed means are rounded floats.
No universal prime-pair claim or asymptotic verification is made.
"""
from fractions import Fraction
from math import fsum, isqrt

LIMIT = 500_000


def eratosthenes(limit):
    p = bytearray(b'\1') * (limit + 1)
    p[:2] = b'\0\0'
    for r in range(2, isqrt(limit) + 1):
        if p[r]:
            p[r*r::r] = b'\0' * ((limit-r*r)//r+1)
    return p


def linear_spf(limit):
    spf = [0] * (limit + 1)
    primes = []
    for n in range(2, limit + 1):
        if not spf[n]:
            spf[n] = n
            primes.append(n)
        for p in primes:
            if p > spf[n] or p*n > limit:
                break
            spf[p*n] = p
    return spf


def factor(n, spf):
    value = Fraction(1)
    while n > 1:
        r = spf[n]
        if r > 2:
            value *= Fraction(r-1, r-2)
        while n % r == 0:
            n //= r
    return value


def main():
    p = eratosthenes(LIMIT)
    spf = linear_spf(LIMIT)
    assert all(bool(p[n]) == (spf[n] == n) for n in range(2, LIMIT+1))
    for X in (10_000, 100_000, 500_000):
        H = sum(not p[n-1] and not p[n//2] for n in range(4, X+1, 2))
        H1 = sum(bool(p[n-1]) and not p[n//2] for n in range(4, X+1, 2))
        D = H + H1
        print(X, H, H1, D, f'{100*H/(X//2-1):.2f}%', f'{100*H/D:.2f}%')
    assert [n for n in range(4, 17, 2) if not p[n-1] and not p[n//2]] == [16]
    for kind in (False, True):
        ns = [n for n in range(16, 100_001, 2) if not p[n//2] and bool(p[n-1]) == kind]
        values = [factor(n, spf) for n in ns]
        # Independent factor-product calculation by prime multiples.
        alt = [1.] * 100_001
        for r in range(3, 100_001, 2):
            if p[r]:
                for n in range(r, 100_001, r):
                    alt[n] *= (r-1)/(r-2)
        assert all(abs(float(v)-alt[n]) < 1e-12 for v,n in zip(values,ns))
        print('H1' if kind else 'H', len(ns), sum(n%6==4 for n in ns),
              sum(n%3==0 for n in ns), f'{fsum(map(float,values))/len(ns):.10f}', min(values))
    N, r = 50, 5
    s, u = N//2-3, (r*r-3)//2
    I = range((N-4)//4)
    D = [a for a in I if a>=u and (a-u)%r==0]
    F = [a for a in I if s-a>=u and (s-a-u)%r==0]
    assert D == [] and F == [1,6] and r != 1 and N%r == 0
    assert not p[49] and not p[25]
    print('PASS: independent classifications, residual counts, factor diagnostics and anchored witness')

if __name__ == '__main__':
    main()
