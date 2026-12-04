# Stage 87 ledger delta

- T87.1 — Formally verified: exact finite-domain cardinalities, prime-counting bijections and overlap count.
- T87.2 — Formally verified: disjoint partition equality and explicit pairwise disjointness, inclusion-exclusion and integer-valued residual identity (with additive natural-number version).
- K87.3 — Formally verified finite part: local forbidden residue counts and rational factors. Infinite product convergence is an elementary analytic argument, not Lean-certified.
- K87.4 — Classical-theorem consequence: T(Y)=O(Y/log^2 Y), yielding first-order residual expansion with O(X/log^2 X) remainder.
- C87.5 — Conditional on Hardy–Littlewood/Bateman–Horn: second-order residual expansion with coefficient C2-(3+log 2)/2.
- O78.1 and O75.1 remain open; G75.0 remains closed in its scoped model. No pointwise positive estimate. No new universal existence claim.
- Evidence: Corrected CI run [46691507251](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46691507251) completed successfully on 2026-12-01 at source commit 381a72a3fcd3d2d96159b47792d438cdc7e4e470. All 26 new theorem audits passed, for 125 total explicit audits (124 theorems and one definition). Only propext, Classical.choice and Quot.sound are permitted by the checker. The five historical source hashes matched. New source SHA-256: 6b7259c5b9753af0ea846d20d16dddc7afe228c66f3273def17c20b970a156f5. The selected original CI lines are preserved in CI_AUDIT_EXTRACT.log. No independent human peer review is claimed.
