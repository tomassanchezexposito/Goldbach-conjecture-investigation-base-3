# Stage 81 ledger delta (candidate)

- K81.1 — Known elementary arithmetic: factorial divisibility, difference of squares and proper divisors. No literature novelty asserted.
- T81.1 — Candidate formalization pending CI: every even square of root >= 4 is residual; a nontrivial divisor of the half-root yields a composite complement strictly beyond the midpoint.
- T81.2 — Candidate formalization pending CI: for each B,M, there exists residual N>M excluding every integer summand in [2,B]; explicit square family N=(2kB!)^2, k>=2.
- T81.3 — Candidate formalization pending CI: every fixed finite set of primes is excluded at arbitrarily large residual targets; at those targets all Goldbach summands, if any, exceed B.
- O78.1 — Open obligation unchanged. No universal existence claim. G75.0 and O75.1 unchanged. The bounded avoidance argument is deletion-stable, not an obstruction to actual prime pairs beyond the bound.
- Evidence: ThreeCaseObstruction.lean and the CI audit logs on this separate branch. Prior sources and main unchanged. Update evidence label only after successful CI.
