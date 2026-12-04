"""Exact finite smoke test, independent of the Lean proof checker."""
from math import isqrt

LIMIT = 10000

def trial_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def sieve(n):
    flags = [True] * (n + 1)
    flags[0] = flags[1] = False
    for p in range(2, isqrt(n) + 1):
        if flags[p]:
            for m in range(p*p, n + 1, p):
                flags[m] = False
    return flags

def main():
    flags = sieve(LIMIT)
    independent = [trial_prime(n) for n in range(LIMIT + 1)]
    assert flags == independent
    primes = [n for n in range(2, LIMIT + 1) if flags[n]]
    h_count = pairs = 0
    for N in range(4, LIMIT + 1, 2):
        case1 = flags[N - 1]
        case2 = flags[N // 2]
        witnesses = [(p, N-p) for p in primes if p < N-p and flags[N-p]]
        R = len(witnesses)
        # Direct independent enumeration using trial-division classifications.
        R2 = sum(independent[p] and independent[N-p] for p in range(2, (N+1)//2))
        assert R == R2
        H = not case1 and not case2
        assert (case1 or case2 or R > 0) == (not H or R > 0)
        assert case1 or case2 or R > 0, N
        assert case2 or R > 0, ("strong Goldbach finite check", N)
        if H:
            h_count += 1
            assert R > 0, N
        for p,q in witnesses:
            assert N - 2*p == 2*q - N == q-p
        pairs += R
    print("FINITE PASS: even targets", LIMIT//2-1, "through", LIMIT)
    print("H targets", h_count, "distinct pair instances", pairs)
    print("Two exact primality implementations; no universal inference.")

if __name__ == "__main__":
    main()
