#!/usr/bin/env python3
"""Independent exact checks for Stage 80; no external packages required."""
from __future__ import annotations
from math import isqrt
from typing import Iterable


def prime_trial(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def prime_miller_rabin_64(n: int) -> bool:
    """Deterministic Miller-Rabin for 0 <= n < 2^64."""
    if n < 2:
        return False
    small = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small:
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 325, 9375, 28178, 450775, 9780504, 1795265022):
        if a % n == 0:
            continue
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = (x * x) % n
            if x == n - 1:
                break
        else:
            return False
    return True


def crt_pairwise(residues: list[int], moduli: list[int]) -> tuple[int, int]:
    """Return the least nonnegative CRT solution and product modulus."""
    assert len(residues) == len(moduli) and moduli
    x, modulus = residues[0] % moduli[0], moduli[0]
    for residue, m in zip(residues[1:], moduli[1:]):
        assert modulus % m != 0
        assert all(__import__('math').gcd(m, old) == 1
                   for old in moduli[:moduli.index(m)])
        step = ((residue - x) * pow(modulus, -1, m)) % m
        x += modulus * step
        modulus *= m
        x %= modulus
    return x, modulus


def primes_upto(n: int) -> list[int]:
    return [k for k in range(2, n + 1) if prime_miller_rabin_64(k)]


def candidate_indices(N: int) -> list[int]:
    S = N // 2 - 3
    return [a for a in range(max(0, S + 1)) if a < S - a]


def sieve_survivors(N: int) -> list[int]:
    """The certified origin-3 reflected sieve, computed by exact divisibility."""
    if N < 8 or N % 2:
        return []
    S = N // 2 - 3
    odd_factors = [r for r in primes_upto(isqrt(N - 3)) if r % 2 == 1]
    survivors = []
    for a in candidate_indices(N):
        x = 3 + 2 * a
        y = 3 + 2 * (S - a)
        removed = any((r * r <= x and x % r == 0) or
                      (r * r <= y and y % r == 0) for r in odd_factors)
        assert (not removed) == (prime_miller_rabin_64(x) and
                                 prime_miller_rabin_64(y))
        if not removed:
            survivors.append(a)
    return survivors


def goldbach_pairs(N: int, prime_fn) -> list[tuple[int, int]]:
    return [(p, N - p) for p in range(2, N // 2 + 1)
            if prime_fn(p) and prime_fn(N - p)]


def ceil_div(a: int, b: int) -> int:
    return -((-a) // b)


def fixed_prime_obstruction(P: Iterable[int], r0: int = 5) -> dict:
    P = sorted(set(P))
    assert prime_trial(r0) and r0 % 2 == 1
    assert all(prime_trial(p) and p % 2 == 1 for p in P)
    aux = []
    n = max([r0, *P], default=r0) + 1
    while len(aux) < len(P):
        if n % 2 and prime_trial(n) and n != r0 and n not in P:
            aux.append(n)
        n += 1
    # N = 0 (mod 4), N = 1 (mod r0), N = p (mod q_p).
    residues = [0, 1, *P]
    moduli = [4, r0, *aux]
    x0, modulus = crt_pairwise(residues, moduli)
    threshold = max([8, r0 + 1, *(p + q for p, q in zip(P, aux))], default=8)
    k0 = max(0, ceil_div(threshold + 1 - x0, modulus))
    witnesses = [x0 + (k0 + j) * modulus for j in range(4)]
    for N in witnesses:
        assert N > threshold and N % 4 == 0 and N % r0 == 1
        assert (N - 1) % r0 == 0 and N - 1 > r0
        assert (N // 2) % 2 == 0 and N // 2 > 2
        for p, q in zip(P, aux):
            assert (N - p) % q == 0 and N - p > q
    return {"P": P, "r0": r0, "auxiliary_primes": aux,
            "residues": residues, "moduli": moduli,
            "base": x0, "period": modulus, "first_k": k0,
            "witnesses": witnesses}


def main() -> None:
    limit = 10_000
    assert limit < 2**64
    for n in range(limit + 1):
        assert prime_trial(n) == prime_miller_rabin_64(n), n
    print(f"PRIMALITY: trial division and deterministic Miller-Rabin agree for 0..{limit}.")

    domain = [N for N in range(4, limit + 1) if N % 2 == 0]
    three_failures, gb_failures, zero_residual = set(), set(), set()
    total_pairs = 0
    for N in domain:
        pairs = goldbach_pairs(N, prime_miller_rabin_64)
        total_pairs += len(pairs)
        case1 = prime_miller_rabin_64(N - 1)
        case2 = prime_miller_rabin_64(N // 2)
        # Equal pairs are case two; all distinct pairs are author case three.
        covered = case1 or case2 or any(p < q for p, q in pairs)
        if not covered:
            three_failures.add(N)
        if not pairs:
            gb_failures.add(N)
        residual = not case1 and not case2
        if residual and not sieve_survivors(N):
            zero_residual.add(N)
    assert three_failures == zero_residual
    assert three_failures <= gb_failures
    print(f"BOUNDED RANGE: even N in [4,{limit}], count={len(domain)}.")
    print(f"Goldbach pair count={total_pairs}; three-case exceptions={len(three_failures)}; "
          f"strong-Goldbach exceptions={len(gb_failures)}; residual zero-survivor targets={len(zero_residual)}.")
    print("SET CHECKS: E_three = E_residual-zero and E_three subset E_Goldbach: PASS.")
    print("Scope: finite calculation only; it asserts no universal existence theorem.")

    for P in ([], [3], [3, 5, 7], [3, 11, 17, 29]):
        result = fixed_prime_obstruction(P)
        print("CRT OBSTRUCTION:", result)
    print("Each printed family N = base + k*period satisfies the congruences for all k; "
          "the program checked four sufficiently large members per family.")


if __name__ == "__main__":
    main()
