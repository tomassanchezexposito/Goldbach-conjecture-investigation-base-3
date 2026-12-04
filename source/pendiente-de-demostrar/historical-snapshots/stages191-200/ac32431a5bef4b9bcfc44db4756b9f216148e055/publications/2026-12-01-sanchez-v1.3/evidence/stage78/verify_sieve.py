#!/usr/bin/env python3
"""Stage 78 finite verification; standard library, exact integer arithmetic.

Run: python3 verify_sieve.py
The two prime generators share no primality data. A successful finite check
does not prove universal coverage or the existence of survivors beyond 10,000.
Classification: Computational observation.
"""

import hashlib
import json
import math
import platform
import sys
import time


def additive_sieve(limit):
    """Flags for C(a)=3+2a <= limit; cross out a=(r*r-3)//2 + k*r.

    Odd primes r are discovered from earlier surviving positions, without
    calling trial_prime. The square cutoff is tested with integers.
    """
    flags = bytearray([1]) * max(0, (limit - 3) // 2 + 1)
    for a in range(len(flags)):
        r = 3 + 2 * a
        if r * r > limit:
            break
        if flags[a]:
            for position in range((r * r - 3) // 2, len(flags), r):
                flags[position] = 0
    return flags


def trial_prime(n):
    """Independent exact division by every integer from 2 through isqrt(n)."""
    if n < 2:
        return False
    return all(n % d for d in range(2, math.isqrt(n) + 1))


def verify():
    started = time.perf_counter()
    lower, upper = 8, 10_000
    trial = [trial_prime(n) for n in range(upper + 1)]
    discrepancies = []
    counters = {
        "even_targets": 0,
        "candidate_indices": 0,
        "surviving_pairs": 0,
        "residual_targets": 0,
        "residual_surviving_pairs": 0,
        "odd_candidate_classifications": 0,
        "pair_set_mismatches": 0,
        "identity_or_correspondence_failures": 0,
        "prime_classification_mismatches": 0,
    }
    empty_targets, empty_residual_targets = [], []
    pair_digest = hashlib.sha256()

    def discrepancy(kind, **data):
        discrepancies.append({"kind": kind, **data})

    for n in range(lower, upper + 1, 2):
        counters["even_targets"] += 1
        s = n // 2 - 3
        # Regenerate for this target: every crossing uses r*r <= n-3.
        flags = additive_sieve(n - 3)
        for a, flag in enumerate(flags):
            counters["odd_candidate_classifications"] += 1
            if bool(flag) != trial[3 + 2 * a]:
                counters["prime_classification_mismatches"] += 1
                discrepancy("primality", N=n, a=a)

        sieve_pairs, surviving_indices = set(), set()
        for a in range((s + 1) // 2):
            b = s - a
            counters["candidate_indices"] += 1
            p, q = 3 + 2 * a, 3 + 2 * b
            identities = (
                0 <= a < b and a + b == s and p < q and p + q == n
                and n - 2 * p == 2 * q - n == q - p == 2 * (b - a)
                and a == (p - 3) // 2 and b == (q - 3) // 2
                and max(p, q) <= n - 3
            )
            if not identities:
                counters["identity_or_correspondence_failures"] += 1
                discrepancy("reflection", N=n, a=a, b=b)
            if flags[a] and flags[b]:
                sieve_pairs.add((p, q))
                surviving_indices.add(a)

        # Independent generation: all possible smaller summands, including 2;
        # this uses only exact trial-division flags, not the additive sieve.
        trial_pairs = {
            (p, n - p) for p in range(2, (n + 1) // 2)
            if trial[p] and trial[n - p]
        }
        if sieve_pairs != trial_pairs:
            counters["pair_set_mismatches"] += 1
            discrepancy("pair_sets", N=n, missing=sorted(trial_pairs - sieve_pairs),
                        extra=sorted(sieve_pairs - trial_pairs))
        inverse = {(p - 3) // 2 for p, q in trial_pairs}
        if inverse != surviving_indices or len(inverse) != len(trial_pairs):
            counters["identity_or_correspondence_failures"] += 1
            discrepancy("index_bijection", N=n)
        for p, q in sorted(sieve_pairs):
            pair_digest.update(f"{n}:{p}:{q}\n".encode("ascii"))
        counters["surviving_pairs"] += len(sieve_pairs)
        if not sieve_pairs:
            empty_targets.append(n)
        if not trial[n - 1] and not trial[n // 2]:
            counters["residual_targets"] += 1
            counters["residual_surviving_pairs"] += len(sieve_pairs)
            if not sieve_pairs:
                empty_residual_targets.append(n)

    result = {
        "classification": "Computational observation",
        "range": {"first": lower, "last": upper, "step": 2, "inclusive": True},
        "algorithms": {
            "sieve": "origin-3 additive crossing; discovered odd primes; square starts; per-target regeneration",
            "independent": "trial division by every integer d with 2 <= d <= isqrt(n), cached for 0..10000",
            "comparison": "complete sets of ordered representatives p<q of unordered distinct pairs",
        },
        "counts": counters,
        "discrepancies": discrepancies,
        "targets_without_distinct_pairs": empty_targets,
        "residual_counterexamples": empty_residual_targets,
        "pair_records_sha256": pair_digest.hexdigest(),
        "small_boundaries": {"4": {"case_I": [3, 1], "case_II": [2, 2]},
                             "6": {"case_I": [5, 1], "case_II": [3, 3]}},
        "python": platform.python_version(),
        "elapsed_seconds": round(time.perf_counter() - started, 6),
        "universal_proof": False,
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return 1 if discrepancies or empty_residual_targets else 0


if __name__ == "__main__":
    sys.exit(verify())
