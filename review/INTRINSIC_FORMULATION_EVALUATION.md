# Scientific evaluation addendum — intrinsic formulation (3 December 2026)

This is a post-stage-9000 L0–L1 reconciliation, not block 9001–10000 and not the independent global scientific evaluation. The stage-9000 snapshot remains 6d62ba1e31bd73613ef67aa9c58fd45539bc1559, ledger blob 30ab38d4b0e4b94b2cadb4bd2f38a9b318e987ad. The author approved the equivalent intrinsic wording as the primary research formulation. The previous definitions and manuscript versions remain historically intact. The proposal does not merge main, publish a manuscript, or start a new L4 attack.

## Evidence and scope

- Standalone core: commit 0453420d4e72e1947781fe945ca9baebc74dc4a6, successful run 47151022730, eight audited elementary declarations; duplicates with the historical library are possible.
- Bridge: commit 8e10f94b9ea084f09690b8b298d4ee7f817b1b6f, IntrinsicAudit.lean blob 81bbd84c68a69b0f74e5c766a10de82662d42a24; workflow blob 032efff320e04628369fe0d0ceec9204499c2437. [Source](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/8e10f94b9ea084f09690b8b298d4ee7f817b1b6f/formalization/sanchez-three-cases/IntrinsicAudit.lean).
- [Successful run 47176463181](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/47176463181); job 144503559155; artifact 15760961133 SHA-256 19017719f2d9ceb9b742cce025e0b89c4d0c46e9c7e6291050f9ad7717dbe8b5. Artifact digest is reported by Actions, not a local download. Lean 4.36.0, Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. 13 historical coverage and 20 historical sieve declarations recompiled; 16 bridge declarations certified. All 49 printed axiom lists restricted to propext, Classical.choice, Quot.sound. The 285 historical explicit audits remain a separate count; do not add 49 or 16 as new independent mathematical theorems without semantic deduplication.
- Failed runs 47175612506 (missing decidability after unfolding) and 47176068269 (redundant tactic combinator, warnings-as-errors) are retained. The corrected third run succeeded without weakening controls.
- [Statistics code](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/84c3d33ae39e5326e7e2adf67d4561c4d91a18fd/review/intrinsic_origin3_audit/verify_statistics.py), Git blob ddbcb2282cf12f907b94525a0f0dd08b134abc58. Local rerun 3 December, Eratosthenes and linear smallest-prime-factor classification agree through 500000. H counts 3211,35947,188868 at 10000,100000,500000; H1 counts 1119,8919,39087; D counts 4330,44866,227955. On [16,100000], H has 35947 targets, 14091 in class 4 mod6, 11860 multiples of 3; H1 has 8917 targets, 0 in class 4 mod6, 4804 multiples of 3. Mean of the product over odd prime divisors (r-1)/(r-2): H 1.5175077790, H1 1.7993005707 (rounded floating means, exact rational factors). This is a finite diagnostic, not a verification of prime-pair existence through 500000. No new asymptotic theorem was checked in Lean.

## Conclusions and required corrections

The primary [research statement](../docs/research_statement.md) retains the original inclusive three cases with case III expressed by square-start forbidden indices. Its equivalence to the original and the residual noncoverage proposition is kernel-checked. T78.1–T78.4 are historical precedents. The coordinate identity alone does not distinguish composites; 3 is a prime counterexample to such a test. The supplied modular formula s=-2 mod t is refuted under t divides N-1, t>=2; correct is 2s+5=0 mod t. The asserted equality of anchored filters when r divides N is refuted at N=50,r=5,a=1; direct and reflected raw congruences coincide but clipped sets need not. The historical T79 signed-compatibility and clipped-intersection results must be reused, not relabelled as discoveries.

The implication strong Goldbach -> author's conjecture and the exact boundary conjunction are certified. Strict logical independence or strict non-implication has NOT been shown. Density of H does not quantify proof difficulty. The claimed asymptotic refinement, infinite fixed-wheel assertions and exceptional-zero discussion in the supplied text were not independently certified by this audit.

## Instructions to the independent evaluator

1. Preserve and evaluate the frozen 1–9000 dossier, including all its outstanding recovery limitations. Add the post-9000 audit as new evidence, not as the evaluator's verdict.
2. First reconcile REG-LOG-3CASE, REG-LOG-GOLDBACH, T78/T79/T80 and the 16 bridge declarations with the current exact statement. Check domains, clipped bounds, natural subtraction, parity and the two corrections. Check source hashes, CI logs and actual allowlisted axioms. Separate new declaration names from mathematically new results.
3. Examine the proposed anchored finite covering, H partition, and reflected prime-prefix approaches only after a novelty gate. The prefix condition for a hypothetical exception is already an exact necessary condition in T80; a finite fixed prefix cannot suffice (historical fixed-prefix obstruction). Demand a specific new quantified consequence that uses actual primes, not just renamed noncoverage or preserved marginal data. Test its assumptions under target-specific support deletion. Residue collapse does not eliminate anchor effects. No covering literature priority is asserted here. No new such lower input was identified by this reconciliation.
4. Keep O78.1, O75.1 and O951.1 open. Independent analytic review of stages 191–1000 and subsequent candidates remains pending. Earlier evaluation checkpoint 12000 was brought forward at stage 9000. The scientific evaluation has not been performed. Do not start a new direct block unless the independent evaluation justifies a distinct prime-sensitive first lemma; otherwise validate existing L0–L3 results or stop and escalate.

## Direct log extract (filtered; not full log)

```text
2026-12-03T18:41:02.8310915Z Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
2026-12-03T18:41:53.8126452Z Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
2026-12-03T18:41:57.6852904Z 'ThreeCaseCoverage.coverage_iff_set_union' depends on axioms: [propext, Quot.sound]
2026-12-03T18:41:57.6853861Z 'ThreeCaseCoverage.reflection_iff_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:41:57.6854505Z 'ThreeCaseCoverage.case_three_iff_sum' depends on axioms: [propext, Quot.sound]
2026-12-03T18:41:57.6855499Z 'ThreeCaseCoverage.case_one_iff' depends on axioms: [propext, Quot.sound]
2026-12-03T18:41:57.6856324Z 'ThreeCaseCoverage.case_two_iff' depends on axioms: [propext, Quot.sound]
2026-12-03T18:41:57.6856936Z 'ThreeCaseCoverage.coverage_at_iff_residual' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:41:57.6857634Z 'ThreeCaseCoverage.coverage_iff_residual' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:41:57.6858382Z 'ThreeCaseCoverage.goldbach_iff_coverage_and_boundary' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:41:57.6859037Z 'ThreeCaseCoverage.two_not_covered' depends on axioms: [propext, Quot.sound]
2026-12-03T18:41:57.6859631Z 'ThreeCaseCoverage.fourteen_all_cases' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:41:57.6860309Z 'ThreeCaseCoverage.sixteen_residual' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:41:57.6861180Z 'ThreeCaseCoverage.sixteen_case_three' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:41:57.6861852Z 'ThreeCaseCoverage.bounded_coverage_100' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3874160Z 'ThreeCaseSieve.oddPrime_three_le' depends on axioms: [propext, Quot.sound]
2026-12-03T18:42:03.3875700Z 'ThreeCaseSieve.anchor_exact' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3876640Z 'ThreeCaseSieve.forbidden_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3877493Z 'ThreeCaseSieve.prime_iff_survives' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3878374Z 'ThreeCaseSieve.prime_iff_finite_sieve' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3879279Z 'ThreeCaseSieve.reflected_geometry' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3880184Z 'ThreeCaseSieve.simultaneous_primes_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3881053Z 'ThreeCaseSieve.finite_cutoff' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3881851Z 'ThreeCaseSieve.pair_odd' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3882655Z 'ThreeCaseSieve.pair_unique_index' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3883522Z 'ThreeCaseSieve.caseThree_iff_survivor' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3884383Z 'ThreeCaseSieve.four_six_covered' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3885451Z 'ThreeCaseSieve.four_six_not_residual' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3886112Z 'ThreeCaseSieve.residual_ge_eight' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3886772Z 'ThreeCaseSieve.coverage_iff_residual_sieve' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3887455Z 'ThreeCaseSieve.pair_unique_finite_index' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3888053Z 'ThreeCaseSieve.mem_I' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3888617Z 'ThreeCaseSieve.mem_unremoved' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3889212Z 'ThreeCaseSieve.mem_primePairs' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:03.3889835Z 'ThreeCaseSieve.cardinality_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:09.1097306Z 'IntrinsicAudit.elementary_prime_iff' depends on axioms: [propext, Quot.sound]
2026-12-03T18:42:09.1098101Z 'IntrinsicAudit.standalone_H_iff' depends on axioms: [propext, Quot.sound]
2026-12-03T18:42:09.1099005Z 'IntrinsicAudit.standalone_third_iff' depends on axioms: [propext, Quot.sound]
2026-12-03T18:42:09.1099562Z 'IntrinsicAudit.standalone_residual_iff' depends on axioms: [propext, Quot.sound]
2026-12-03T18:42:09.1100117Z 'IntrinsicAudit.coordinate_identity' depends on axioms: [propext, Quot.sound]
2026-12-03T18:42:09.1100751Z 'IntrinsicAudit.coordinate_not_composite_test' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:09.1101441Z 'IntrinsicAudit.composite_iff_forbidden' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:09.1102102Z 'IntrinsicAudit.intrinsic_third_iff' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:09.1102736Z 'IntrinsicAudit.candidate_interval' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:09.1103383Z 'IntrinsicAudit.candidate_interval_card' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:09.1104068Z 'IntrinsicAudit.original_iff_intrinsic' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:09.1104721Z 'IntrinsicAudit.original_iff_noncover' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:09.1105791Z 'IntrinsicAudit.residual_shift_correct' depends on axioms: [propext, Quot.sound]
2026-12-03T18:42:09.1106362Z 'IntrinsicAudit.residual_shift_not_minus_two' depends on axioms: [propext, Quot.sound]
2026-12-03T18:42:09.1106974Z 'IntrinsicAudit.anchored_sets_not_equal' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:09.1107656Z 'IntrinsicAudit.goldbach_boundary_equivalence' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-03T18:42:09.3578246Z PASS: ThreeCaseCoverage 13 explicit axiom audits
2026-12-03T18:42:09.3578767Z PASS: ThreeCaseSieve 20 explicit axiom audits
2026-12-03T18:42:09.3579206Z PASS: IntrinsicAudit 16 explicit axiom audits
2026-12-03T18:42:09.3579902Z PASS: original/intrinsic/noncoverage equivalences, scope corrections; universal existence remains OPEN.
2026-12-03T18:42:09.9014672Z SHA256 digest of uploaded artifact zip is 19017719f2d9ceb9b742cce025e0b89c4d0c46e9c7e6291050f9ad7717dbe8b5
2026-12-03T18:42:10.2488834Z Artifact intrinsic-origin3-audit.zip successfully finalized. Artifact ID 15760961133
```
