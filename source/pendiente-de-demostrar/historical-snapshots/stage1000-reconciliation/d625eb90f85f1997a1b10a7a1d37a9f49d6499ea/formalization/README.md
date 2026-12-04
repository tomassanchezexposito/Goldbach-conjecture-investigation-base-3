# Independent Lean verification — Stages 77–80

The four original Lean sources are copied byte-for-byte from the certified CoCalc deliverables. SHA256SUMS records their original hashes. The Stage 77 header saying compilation was pending is preserved as historical text.

The GitHub-hosted workflow checks out the pinned Mathlib commit fc4f59e577feb1a4956671bc04ac18aaaf8cd842 (Lean 4.36.0), reuses upstream Mathlib's locked dependencies and cache, and recompiles the research modules into a fresh temporary directory. No CoCalc .olean files are used. Upstream Mathlib's own Lake project is used instead of resolving a new dependency graph.

The original 87 explicit axiom audits and three additional Stage 77 theorem audits are checked against the allowlist propext, Classical.choice, Quot.sound. There are 89 theorem audits and one definition audit. Compiler warnings are treated as errors. Logs and integrity checks are retained as a workflow artifact.

This is reproducible machine verification, not independent human peer review. Neither strong Goldbach nor the author's universal three-case conjecture is proved. O78.1 remains open. This branch is separate from main; the canonical ledger is not modified here.

To run locally, activate Lean 4.36.0, check out the pinned Mathlib revision, execute lake exe cache get in that checkout, then run lake env bash /absolute/path/to/formalization/verify-lean.sh from the Mathlib directory.

The workflow is triggered by pushes to verification/lean-stages77-80 and relevant pull requests. A manual workflow_dispatch normally requires the workflow on the default branch. The first run must succeed before claiming independent CI certification.

## Stage 81 and public snapshot update (1 December 2026)

The current CI includes ThreeCaseObstruction.lean and has successfully completed 99 explicit audits in [run 46629315628](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46629315628). The five mathematical source hashes are now listed in SHA256SUMS. The historical description above records the initial Stages 77–80 setup. The consolidated research manuscript is [v1.3](../publications/2026-12-01-sanchez-v1.3/manuscript.md); Stages 82–86 analytical deductions are not Lean-certified.

## Stage 87 verification update (1 December 2026)

Corrected CI run [46691507251](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46691507251) completed successfully on 2026-12-01 at source commit 381a72a3fcd3d2d96159b47792d438cdc7e4e470. All 26 new theorem audits passed, for 125 total explicit audits (124 theorems and one definition). Only propext, Classical.choice and Quot.sound are permitted by the checker. The five historical source hashes matched. New source SHA-256: 6b7259c5b9753af0ea846d20d16dddc7afe228c66f3273def17c20b970a156f5. The selected original CI lines are preserved in CI_AUDIT_EXTRACT.log. No independent human peer review is claimed.
The Stage 87 module uses Mathlib's standard prime-counting function, exact finite partitions and residue counts. The analytical estimates and infinite-product convergence in its report are not among the certified statements. See [Stage 87](../results/stage87/).

## Stages 88–90 verification update (1 December 2026)

Corrected CI run [46693878664](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46693878664) completed successfully on 2026-12-01 at source commit 92c876c22d6d40f4e3eb2e799f18ab2e9f8edc9a. All 32 new theorem audits passed (10+10+12), with 157 total explicit audits: 156 theorem audits and one definition. Allowed axioms only: propext, Classical.choice, Quot.sound. All six earlier mathematical source hashes matched. The three new source SHA-256 values were emitted by the successful build and are appended to formalization/SHA256SUMS. Original selected audit lines are archived in CI_AUDIT_EXTRACT.log.
These are exact finite identities, optimal abstract bounds and conditional coverage reductions; no pointwise analytic positivity or universal coverage is proved. See [grouped research report](../results/stages88-90/ResearchReport.md).

## Stages 94–98 verification update (1 December 2026)

Successful CI run [46703675920](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46703675920), job 142843819178, source commit f18687d29bd361d0f74880c129173ba72164d155, pinned Lean 4.36.0 and Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. All 21 new theorem audits passed, 178 total explicit audits (177 theorems and one definition). Only propext, Classical.choice and Quot.sound; all historical hashes matched. New source SHA-256 6d74770c43725066a29483fd5d2e736adcce53e5328b5c861f8f2eeb94dc633c. First run 46703012991 failed on an ambiguous C identifier and unused simp arguments in ordered_late_factors_large (an incomplete declaration was rejected). Corrected with explicit ThreeCaseSieve.C and omega; no historical source or audit rule was weakened.
See [grouped research report](../results/stages94-98/ResearchReport.md). Full counting and modular enumeration correctness are not yet formalized; no universal existence theorem is claimed.

## Stages 99–103 verification update (1 December 2026)

Successful CI run [46708844784](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46708844784), job 142862411824, source commit 4c8c0d8e9b0eb4c7c68c7d970219d386355d934c. All 23 new theorem audits passed, 201 total explicit audits (200 theorems and one definition); only propext, Classical.choice and Quot.sound. All historical SHA-256 checks passed. New source SHA-256: 188175eebffc88a0b3a3c25619ea73034c4ff9432a74659ded3db954166bc9f8. First run 46707642751 failed on tuple and Finset elaboration and strict unused binder warnings. Second run 46708346745 corrected these and audited the first 22 declarations, but the newly added divisor-pruning lemma used the wrong direction of Nat.dvd_add_iff_right. The third run corrected that lemma and passed the full strict audit. No accepted proof or audit setting weakened.
See [grouped research report](../results/stages99-103/ResearchReport.md). Finite bijection, bounds, clean-factor completeness and divisor pruning are certified. Executable modular/wheel correctness is not a Lean theorem, and universal existence is open.

## Stages 104–108 verification update (1 December 2026)

Successful CI run [46711298141](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46711298141), job 142871193852, exact certified source commit 1361d42d56aaa315e407ee4eaf14c63a3bb7f269. All 11 new theorem audits passed, 212 total explicit audits (211 theorem audits and one definition); only propext, Classical.choice and Quot.sound. All historical SHA-256 checks passed. ThreeCaseWheel.lean SHA-256: 69e6558f158c60df6237856754ce9fd2a2f67008c2e8c38bffc4227cabfdfd84. First run 46710765290 rejected two congruence projections and an unused binder warning; fixed without weakening any audit. Python script and log Git blobs on the research branch match the locally executed bytes.
See [grouped research report](../results/stages104-108/ResearchReport.md). The candidate almost-all signed-balance argument in AnalyticNote.md is separate, pending independent analytical review; no universal existence theorem is claimed.

## Stages 109–113 verification update (1 December 2026)

Successful CI run [46714268004](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46714268004), job 142881901288, exact certified source commit 3056831771de4d2650f3926cd99f2bae1f63f3f2. All eight new theorem audits passed, 220 total explicit audits (219 theorem audits and one definition); only propext, Classical.choice and Quot.sound. All historical SHA-256 checks passed. ThreeCaseMomentTransfer.lean SHA-256: eda1b287111491eb077311284bdfa72b1290b3774052357c35d49afce40d4967. First run 46713714916 failed on deprecated Real import, unused simp argument/binder and sum grouping; corrected without weakening strict audit rules. The Python verifier and log on this branch match the locally executed Git blobs.
See [grouped research report](../results/stages109-113/ResearchReport.md) and [analytic audit](../results/stages109-113/AnalyticAudit.md). Only finite moment-transfer statements are formally certified. K111.1/K111.2 remain pending independent analytical review. No universal existence claim.

## Stages 114–118
Initial CI run 46717404969 failed on noncomputable real definition, derivative elaboration and strict tactic-style warnings; corrected at 223f92f97fd5d8a137e7d376e86eb875f19c7f7d. Second run [46718389738](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46718389738) status at reporting: completed, conclusion success. Five new theorem audits passed; 225 cumulative explicit audits (224 theorems and one definition). Only propext, Classical.choice and Quot.sound; historical source integrity verified. SHA-256 83117e9f54339b8f864c6360ebfc82ec456299f20b9994ca1d0ec0b991747e48.
Only elementary calculus is formally certified; K115.1 and C118.1 await independent analytical review. See [report](../results/stages114-118/ResearchReport.md).


## Stage 130 — final integration evidence (1 December 2026)

Successful independent GitHub CI [46726027330](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46726027330), job 142924133016, exact source commit `b81a357b0cb5823b019aad5844e667c472e63d6f`: all eleven new theorem audits passed, 236 cumulative explicit audits (235 theorem audits and one definition). Only propext, Classical.choice and Quot.sound; all historical hashes matched. New source SHA-256 `4af5c15309b4b3a6377ca39ca864b61b919c2cdf47c9447249a42559c3c5cbb3`. Three preliminary failures concerned real-numeral elaboration, antidiagonal namespace and tuple projection elaboration; corrected without relaxing the checker. The Python program itself and analytical candidates are not Lean-certified. The cumulative computational workflow [46726027281](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46726027281) passed, including tracked manifests, Python regression tests, local rational checks and compilation of three C++ verifiers; full historical experiments were not rerun by that workflow. v1.3.1 independent build and visual preflight previously passed. Integrated editorial rebuild status at recording: in_progress/pending; PR-specific Lean run status: completed/success. Draft PR #34 is open, main unchanged. No SSRN/Zenodo publication. Evidence-only commit after the verified source snapshot; no mathematical source changes.
