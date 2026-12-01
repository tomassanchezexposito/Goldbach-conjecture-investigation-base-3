# Stage 81 — Explicit square obstruction (L0)

## Scope and gate

Stage 80 proved the fixed finite-prime obstruction on paper using CRT but left its Lean certification incomplete. Stage 81 uses a simpler square construction, proving a stronger elementary statement. This is completion of a formalization task, not reopening the direct existence line. The canonical LEDGER and Stage 80 delta were reviewed; no literature novelty is claimed. Related work on minimal Goldbach partitions: https://sweet.ua.pt/tos/goldbach.html . The pinned Mathlib factorial, divisibility and primality API was inspected.

## Argument

For any B >= 0 and k >= 2 put a = B! k and N = (2a)^2. Then N >= 4, N is divisible by 4, N-1 = (2a-1)(2a+1) and N/2 = 2a^2, so N is residual. Every p in [2,B] divides a, hence N and N-p. Since p <= a and N >= 4a, p is a proper divisor of N-p and 2p < N. Taking k=M+2 yields arbitrarily large N > M. A finite set P is bounded by its maximum (sup, with empty-set convention 0). If a Goldbach pair exists at the constructed target, both prime summands exceed B. This is not a proof of pair existence. The formula does not require the CRT or primality of excluded summands.

## Verification

ThreeCaseObstruction.lean imports the certified Stage 80 module. All nine theorem audits are included in GitHub CI, which rebuilds all stages with the pinned Lean and Mathlib versions and rejects unapproved dependencies. The four historical source hashes are unchanged. Certification is pending until CI succeeds; consult the immutable run record. No independent human review claimed.

## No-go and stop

Avoidance of a bounded set is deletion-stable; the construction neither forces nor excludes prime pairs beyond B. No new uniform positive margin or propagation of exceptions is obtained. O78.1 remains the first missing existence theorem; O75.1 and G75.0 remain unchanged. Do not restart the direct existence line. Neither universal conjecture is proved.
