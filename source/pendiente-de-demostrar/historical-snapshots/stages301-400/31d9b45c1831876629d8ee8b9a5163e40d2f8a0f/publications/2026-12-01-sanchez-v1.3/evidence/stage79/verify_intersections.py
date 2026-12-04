#!/usr/bin/env python3
"""Stage 79 exact cross-checks. Standard library only; no floating-point arithmetic.
Progression bitsets are compared with CRT floor counts and independently trial-
factored endpoints. Every ordered pair of relevant odd primes is checked, plus
one prime beyond the square cutoff to exercise empty square-start intervals.
"""
import hashlib
import json
from math import isqrt
from time import perf_counter


def factors(n):
    out = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def prime_table(limit):
    flags = [True] * (limit + 1)
    flags[:2] = [False, False]
    for p in range(2, isqrt(limit) + 1):
        if flags[p]:
            for k in range(p * p, limit + 1, p):
                flags[k] = False
    return [p for p in range(3, limit + 1, 2) if flags[p]]


def icbrt(n):
    lo, hi = 0, n + 1
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**3 <= n:
            lo = mid
        else:
            hi = mid
    assert lo**3 <= n < (lo + 1)**3
    return lo


def count_residue(lo, hi, residue, modulus):
    """Signed floor division handles negative residues and empty intervals."""
    if lo > hi:
        return 0
    return (hi - residue) // modulus - (lo - 1 - residue) // modulus


def crt_count(lo, hi, a, r, b, t):
    if lo > hi:
        return 0
    if r == t:
        return count_residue(lo, hi, a, r) if (a - b) % r == 0 else 0
    c = (a + r * (((b - a) * pow(r, -1, t)) % t)) % (r * t)
    return count_residue(lo, hi, c, r * t)


def bits(indices):
    out = 0
    for a in indices:
        out |= 1 << a
    return out


def positions(mask):
    out = []
    while mask:
        low = mask & -mask
        out.append(low.bit_length() - 1)
        mask ^= low
    return out


def main():
    start = perf_counter()
    fs = {n: factors(n) for n in range(3, 10000, 2)}
    primes = prime_table(103)
    assert all(fs[p] == [p] for p in primes)
    digest = hashlib.sha256()
    totals = dict(targets=0, ordered_prime_pairs=0, intersection_counts=0,
                  candidates=0, removed=0, survivors=0, late_survivors=0,
                  PP=0, PS=0, SP=0, SS=0, residual_targets=0,
                  residual_survivors=0, compatible_empty_DR=0, zero_survivor_targets=0,
                  zero_residual_survivor_targets=0)
    bad_pairwise_lower = None
    bad_congruence_nonempty = None
    bad_rough_identification = None
    union_bound_nonpositive = 0
    star_bound_nonpositive = 0
    counterexamples_to_pairwise_lower = 0
    inequality_counterexamples = []
    compatibility_empty_cases = []
    for N in range(8, 10001, 2):
        s = N // 2 - 3
        h = (s - 1) // 2
        size = h + 1
        universe = (1 << size) - 1
        cutoff = icbrt(N - 3)
        active = [p for p in primes if p * p <= N - 3]
        trial_primes = active + [next(p for p in primes if p * p > N - 3)]
        direct, reflected, eliminated = {}, {}, {}
        for p in trial_primes:
            u = (p * p - 3) // 2
            # Literal square-start enumeration, without CRT or divisibility tests.
            progression = list(range(u, s + 1, p))
            direct[p] = bits(a for a in progression if a <= h)
            reflected[p] = bits(s - a for a in progression if 0 <= s - a <= h)
            eliminated[p] = direct[p] | reflected[p]
        rows = []
        for r in trial_primes:
            u = (r * r - 3) // 2
            for t in trial_primes:
                v = (t * t - 3) // 2
                actual = [(direct[r] & direct[t]).bit_count(),
                          (reflected[r] & reflected[t]).bit_count(),
                          (direct[r] & reflected[t]).bit_count()]
                formula = [crt_count(max(u, v), h, u, r, v, t),
                           crt_count(0, min(h, s - u, s - v), s - u, r, s - v, t),
                           crt_count(u, min(h, s - v), u, r, s - v, t)]
                assert actual == formula, (N, r, t, actual, formula)
                if actual[2]:
                    assert r*r + t*t <= N
                if r == t:
                    compatible = (u - (s - u)) % r == 0
                    assert compatible == (N % r == 0), (N, r)
                    assert bool(actual[2]) == (N % r == 0 and 2*r*r < N), (N, r)
                    if compatible and not actual[2]:
                        totals['compatible_empty_DR'] += 1
                        compatibility_empty_cases.append([N, r])
                        if bad_congruence_nonempty is None:
                            bad_congruence_nonempty = dict(N=N, r=r, u=u, upper=min(h, s-u))
                rows.append([r, t, *actual])
                totals['ordered_prime_pairs'] += 1
                totals['intersection_counts'] += 3
        removed = 0
        classes = {}
        late_removed = 0
        for p in active:
            cls = eliminated[p] & ~removed
            assert not (cls & removed)
            classes[p] = cls
            removed |= eliminated[p]
            if p <= cutoff:
                late_removed |= eliminated[p]
        assert sum(c.bit_count() for c in classes.values()) == removed.bit_count()
        survivors = universe & ~removed
        late = universe & ~late_removed
        independent_survivors = []
        independent_late = []
        categories = {key: [] for key in ('PP', 'PS', 'SP', 'SS')}
        by_least = {p: [] for p in active}
        for a in range(size):
            x, y = 3 + 2*a, 3 + 2*(s-a)
            fx, fy = fs[x], fs[y]
            composite_minima = [f[0] for f in (fx, fy) if len(f) > 1]
            if not composite_minima:
                independent_survivors.append(a)
            else:
                by_least[min(composite_minima)].append(a)
            if all(p**3 > N-3 for p in composite_minima):
                independent_late.append(a)
                assert len(fx) in (1, 2) and len(fy) in (1, 2), (N, a, fx, fy)
                key = ('P' if len(fx) == 1 else 'S') + ('P' if len(fy) == 1 else 'S')
                categories[key].append(a)
            if bad_rough_identification is None and (x <= cutoff and len(fx) == 1) and (late >> a & 1):
                bad_rough_identification = dict(N=N, a=a, prime=x, cutoff=cutoff)
        assert positions(survivors) == independent_survivors
        assert positions(late) == independent_late
        assert all(positions(classes[p]) == by_least[p] for p in active)
        assert categories['PP'] == independent_survivors
        remaining = sum(classes[p].bit_count() for p in active if p > cutoff)
        assert remaining == sum(len(categories[k]) for k in ('PS','SP','SS'))
        assert late.bit_count() == survivors.bit_count() + remaining
        s1 = sum(eliminated[p].bit_count() for p in active)
        s2 = sum((eliminated[p] & eliminated[q]).bit_count()
                 for i,p in enumerate(active) for q in active[i+1:])
        root_saving = max((sum((eliminated[p] & eliminated[q]).bit_count()
                              for q in active if p != q) for p in active), default=0)
        lower, upper = size - s1, size - s1 + s2
        star_lower = lower + root_saving
        assert lower <= survivors.bit_count() <= upper
        assert star_lower <= survivors.bit_count()
        union_bound_nonpositive += lower <= 0
        star_bound_nonpositive += star_lower <= 0
        if upper > survivors.bit_count():
            counterexamples_to_pairwise_lower += 1
            inequality_counterexamples.append([N, size, s1, s2, survivors.bit_count()])
            if bad_pairwise_lower is None:
                witness = next(a for a in range(size)
                               if sum((eliminated[p] >> a) & 1 for p in active) >= 3)
                bad_pairwise_lower = dict(N=N, candidate_count=size, S1=s1, S2=s2,
                    proposed_lower=upper, actual_R=survivors.bit_count(),
                    triple_witness_a=witness,
                    eliminating_primes=[p for p in active if eliminated[p] >> witness & 1],
                    endpoints=[3+2*witness,3+2*(s-witness)],
                    prime_pairs=[[3+2*a,3+2*(s-a)] for a in independent_survivors])
        residual = len(factors(N-1)) > 1 and len(factors(N//2)) > 1
        totals['zero_survivor_targets'] += survivors == 0
        totals['zero_residual_survivor_targets'] += residual and survivors == 0
        totals['residual_targets'] += residual
        totals['residual_survivors'] += residual * survivors.bit_count()
        totals['targets'] += 1
        totals['candidates'] += size
        totals['removed'] += removed.bit_count()
        totals['survivors'] += survivors.bit_count()
        totals['late_survivors'] += late.bit_count()
        for key in categories:
            totals[key] += len(categories[key])
        record = [N, cutoff, rows, [[p, positions(classes[p])] for p in active],
                  positions(survivors), categories]
        digest.update((json.dumps(record, separators=(',',':'), sort_keys=True)+'\n').encode())
    # Abstract examples share universe, all singleton and pairwise cardinalities.
    families = [({0,1},{0,2},{1,2}), ({0,1},{0,2},{0,3})]
    assert [[len(s) for s in f] for f in families] == [[2]*3]*2
    assert [[len(f[i]&f[j]) for i in range(3) for j in range(i+1,3)]
            for f in families] == [[1]*3]*2
    assert [len(set.union(*f)) for f in families] == [3,4]
    print(json.dumps(dict(status='PASS', range='every even N from 8 through 10000 inclusive',
        totals=totals, discrepancies=0, record_sha256=digest.hexdigest(),
        actual_prime_counterexample_pairwise_lower=bad_pairwise_lower,
        number_of_pairwise_lower_failures=counterexamples_to_pairwise_lower,
        compatible_but_empty_example=bad_congruence_nonempty,
        small_prime_surviving_example=bad_rough_identification,
        union_bound_nonpositive_targets=union_bound_nonpositive,
        star_bound_nonpositive_targets=star_bound_nonpositive,
        abstract_union_sizes=[3,4], seconds=round(perf_counter()-start,3)),indent=2))
    print('ALL GENUINE-PRIME COUNTEREXAMPLES TO THE PROPOSED PAIRWISE LOWER BOUND')
    print('Each row is [N, candidate_count, S1, S2, actual_R].')
    for row in inequality_counterexamples:
        print(json.dumps(row, separators=(',',':')))
    print('ALL COMPATIBLE BUT EMPTY SAME-PRIME DIRECT-REFLECTED CASES [N,r]')
    for row in compatibility_empty_cases:
        print(json.dumps(row, separators=(',',':')))


if __name__ == '__main__':
    main()
