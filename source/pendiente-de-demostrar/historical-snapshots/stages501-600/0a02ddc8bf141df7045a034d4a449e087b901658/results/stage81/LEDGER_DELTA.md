# Stage 81 ledger delta

- K81.1 — Known elementary arithmetic: factorial divisibility, difference of squares and proper divisors. No literature novelty asserted.
- T81.1 — Formally verified theorem: every even square of root >= 4 is residual; a nontrivial divisor of the half-root yields a composite complement strictly beyond the midpoint.
- T81.2 — Formally verified theorem: for each B,M, there exists residual N>M excluding every integer summand in [2,B]; explicit square family N=(2kB!)^2, k>=2.
- T81.3 — Formally verified theorem: every fixed finite set of primes is excluded at arbitrarily large residual targets; at those targets all Goldbach summands, if any, exceed B.
- O78.1 — Open obligation unchanged. No universal existence claim. G75.0 and O75.1 unchanged. The bounded avoidance argument is deletion-stable, not an obstruction to actual prime pairs beyond the bound.
- Evidence: ThreeCaseObstruction.lean and the CI audit logs on this separate branch. Prior sources and main unchanged. Verified 2026-12-01 in GitHub Actions run 46629315628: https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46629315628 . Certified source commit bdcb82691fe89f5615ff3648035534ac52d12ba9. ThreeCaseObstruction.lean SHA-256: 771c914347163fca37362b614808a63bb2e34afc35920052c267cfd9dcbe0888. Nine new theorem audits passed, 99 total explicit audits (98 theorems and one definition); only propext, Classical.choice and Quot.sound. All four historical source hashes matched before and after compilation. Artifact 15479586778 retains the verification logs through 2026-12-31.
- C81.1 — Computational observation: exact Python verification of 1,479 square-family members and 35,525 complements, zero discrepancies. Independent trial division for 44,100 found 1,007 distinct prime pairs; minimum prime summand 11. No universal existence inferred.
- Human peer review remains pending.
