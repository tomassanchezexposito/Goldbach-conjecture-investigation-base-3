# Stages 114–118 — LEDGER delta

Base a20e614d0b9b0ab25d50e0b8c5cf856ea9adab22.
- A114.1 — Internal analytical source audit; no independent full review obtained. K111.1/K111.2 status unchanged.
- K115.1 — Internal candidate derived consequence: second-order normalized signed asymptotic on all but O_A(X/log^A X) dyadic residual targets, coefficient 2+3log(2)-2log^2(2), remainder O_A(1/log^2 X). Uniform cutoff grid and proof in AnalyticExtension.md. Pending independent review.
- T116.1 — Formally verified: derivative and endpoint logarithmic identities. Initial CI run 46717404969 failed on noncomputable real definition, derivative elaboration and strict tactic-style warnings; corrected at 223f92f97fd5d8a137e7d376e86eb875f19c7f7d. Second run [46718389738](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46718389738) status at reporting: completed, conclusion success. Five new theorem audits passed; 225 cumulative explicit audits (224 theorems and one definition). Only propext, Classical.choice and Quot.sound; historical source integrity verified. SHA-256 83117e9f54339b8f864c6360ebfc82ec456299f20b9994ca1d0ec0b991747e48. Not the full integral evaluation or analytical transfer.
- C117.1 — Computational observation: exact packed integer convolution matches direct factorization on 2,500 targets in (5000,10000]; 5 cutoff groups; identical counts and record hash; measured times and peak traced allocations in Verification.log. Symbolic expansion independently checked; not universal verification.
- C118.1 — Conditional analytical derivation under Dirichlet GRH, pending independent review: |J(X)|=O(X^(79/80)). No unconditional claim.
- G118.1 — Scoped closure of attempted unconditional polynomial major extension: no justified E2 exceptional-character comparison obtained. K111.2 minor-only; O78.1/O75.1 open. No deletion-breaking pointwise information.
- 119–120 prepared, not executed. Main/SSRN unchanged.

## CI extract
```
2026-12-01T18:47:38.9443410Z Compiling ThreeCaseContinuousDensity from source
2026-12-01T18:47:41.7573377Z 'ThreeCaseContinuousDensity.primitive_hasDerivAt' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:47:41.7574258Z 'ThreeCaseContinuousDensity.primitive_deriv' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:47:41.7575211Z 'ThreeCaseContinuousDensity.primitive_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:47:41.7576287Z 'ThreeCaseContinuousDensity.density_log_ratio' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:47:41.7577041Z 'ThreeCaseContinuousDensity.density_at_cubic' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:47:41.9699387Z ThreeCaseContinuousDensity 3 seconds
2026-12-01T18:47:41.9923697Z ThreeCaseContinuousDensity: 5 audits PASS
2026-12-01T18:47:41.9924502Z PASS: 225 audits; only Classical.choice, Quot.sound, propext permitted.
2026-12-01T18:47:42.0119083Z 83117e9f54339b8f864c6360ebfc82ec456299f20b9994ca1d0ec0b991747e48  /home/runner/work/Goldbach-conjecture-investigation-base-3/Goldbach-conjecture-investigation-base-3/formalization/ThreeCaseContinuousDensity.lean
2026-12-01T18:47:42.0120068Z PASS: clean compilation, 225 explicit axiom audits, source integrity verified.
```
