# Stages 109–113 — LEDGER delta

Base 55f027c39f9cf764f712a772bd18ecdf9230159f. Canonical LEDGER unchanged.
- A109.1 — Internal analytical audit: K106.1 checked against Salmensuu Lemmas 4.2–4.3 and Siegel–Walfisz; no substantive gap identified in this audit. Independent complete analytical review still pending.
- T110.1 — Formally verified in Lean: finite real second-moment cardinality and division bounds, stronger variable-margin inequality, transfer to BadBalance and ThreeCaseExceptions, strict budget forces empty. Dependencies T88–90, T104; no analytic estimates assumed.
- C110.1 — Computational observation: 4,851 exact scalar and 6,561 exact rational vector checks; threshold equality fixture; symbolic antiderivative and 36 numerical quadratures. No new coverage range or complete analytic certification.
- K111.1 — Internal derived classical consequence, independent analytical review pending: outside O_A(X/log^A X) residual dyadic targets, PP/M=1+O_A(1/log X), SS/M=log^2(2)+O_A(1/log X). Stronger tolerance than K106.1; sign exceptional set remains log-power order.
- K111.2 — Internal derived minor-arc bound pending independent analytical review: for fixed 0<rho<1/3, polynomial Q=X^rho semiprime minor energy O(X^(3-rho)log^5 X), fixed-threshold exceptions O(X^(1-rho)log^9 X). Not a bound on J. First missing analytical theorem: polynomial-range major-arc treatment controlling exceptional character contributions and compatible prime estimate.
- G112.1 — Scoped closure, no novel deletion-breaking pointwise input. Strict energy budget not obtained, sparse exceptional sets need not be empty; prior no-go entries remain closed. O78.1/O75.1 open.
- C113.1 — Successful CI run [46714268004](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46714268004), job 142881901288, exact certified source commit 3056831771de4d2650f3926cd99f2bae1f63f3f2. All eight new theorem audits passed, 220 total explicit audits (219 theorem audits and one definition); only propext, Classical.choice and Quot.sound. All historical SHA-256 checks passed. ThreeCaseMomentTransfer.lean SHA-256: eda1b287111491eb077311284bdfa72b1290b3774052357c35d49afce40d4967. First run 46713714916 failed on deprecated Real import, unused simp argument/binder and sum grouping; corrected without weakening strict audit rules. The Python verifier and log on this branch match the locally executed Git blobs. Reproducibility and prepared programme 114–120 in ResearchReport.md. No main/SSRN changes.

## Selected original CI audit lines
```
2026-12-01T18:25:36.6189626Z ThreeCaseCoverage.lean: OK
2026-12-01T18:25:36.6190060Z ThreeCaseSieve.lean: OK
2026-12-01T18:25:36.6193913Z ThreeCaseIntersections.lean: OK
2026-12-01T18:25:36.6194398Z ThreeCaseExceptional.lean: OK
2026-12-01T18:25:36.6194758Z ThreeCaseObstruction.lean: OK
2026-12-01T18:25:36.6195143Z ThreeCaseResidualCounting.lean: OK
2026-12-01T18:25:36.6195542Z ThreeCaseSignedBalance.lean: OK
2026-12-01T18:25:36.6195945Z ThreeCaseBalanceDeficit.lean: OK
2026-12-01T18:25:36.6196320Z ThreeCaseBalanceCoverage.lean: OK
2026-12-01T18:25:36.6196688Z ThreeCaseRefinedBalance.lean: OK
2026-12-01T18:25:36.6197047Z ThreeCaseFactorCounting.lean: OK
2026-12-01T18:25:36.6197387Z ThreeCaseWheel.lean: OK
2026-12-01T18:26:33.7263423Z 'ThreeCaseMomentTransfer.bad_error_square' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:26:33.7264654Z 'ThreeCaseMomentTransfer.bad_error_stronger' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:26:33.7265959Z 'ThreeCaseMomentTransfer.square_count_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:26:33.7267233Z 'ThreeCaseMomentTransfer.square_count_div' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:26:33.7268532Z 'ThreeCaseMomentTransfer.bad_balance_square_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:26:33.7269978Z 'ThreeCaseMomentTransfer.coverage_exception_square_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:26:33.7271509Z 'ThreeCaseMomentTransfer.strict_budget_forces_empty' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:26:33.7272847Z 'ThreeCaseMomentTransfer.bad_refined_square_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T18:26:33.9997100Z ThreeCaseMomentTransfer: 8 audits PASS
2026-12-01T18:26:33.9997740Z PASS: 220 audits; only Classical.choice, Quot.sound, propext permitted.
2026-12-01T18:26:34.0056058Z ThreeCaseCoverage.lean: OK
2026-12-01T18:26:34.0056496Z ThreeCaseSieve.lean: OK
2026-12-01T18:26:34.0056889Z ThreeCaseIntersections.lean: OK
2026-12-01T18:26:34.0057307Z ThreeCaseExceptional.lean: OK
2026-12-01T18:26:34.0057707Z ThreeCaseObstruction.lean: OK
2026-12-01T18:26:34.0060385Z ThreeCaseResidualCounting.lean: OK
2026-12-01T18:26:34.0061013Z ThreeCaseSignedBalance.lean: OK
2026-12-01T18:26:34.0061435Z ThreeCaseBalanceDeficit.lean: OK
2026-12-01T18:26:34.0061890Z ThreeCaseBalanceCoverage.lean: OK
2026-12-01T18:26:34.0062178Z ThreeCaseRefinedBalance.lean: OK
2026-12-01T18:26:34.0062438Z ThreeCaseFactorCounting.lean: OK
2026-12-01T18:26:34.0062697Z ThreeCaseWheel.lean: OK
2026-12-01T18:26:34.0209617Z eda1b287111491eb077311284bdfa72b1290b3774052357c35d49afce40d4967  /home/runner/work/Goldbach-conjecture-investigation-base-3/Goldbach-conjecture-investigation-base-3/formalization/ThreeCaseMomentTransfer.lean
2026-12-01T18:26:34.0211468Z PASS: clean compilation, 220 explicit axiom audits, source integrity verified.
```
