# Independent Lean verification — Stages 77–80

The four original Lean sources are copied byte-for-byte from the certified CoCalc deliverables. SHA256SUMS records their original hashes. The Stage 77 header saying compilation was pending is preserved as historical text.

The GitHub-hosted workflow checks out the pinned Mathlib commit fc4f59e577feb1a4956671bc04ac18aaaf8cd842 (Lean 4.36.0), reuses upstream Mathlib's locked dependencies and cache, and recompiles the research modules into a fresh temporary directory. No CoCalc .olean files are used. Upstream Mathlib's own Lake project is used instead of resolving a new dependency graph.

The original 87 explicit axiom audits and three additional Stage 77 theorem audits are checked against the allowlist propext, Classical.choice, Quot.sound. There are 89 theorem audits and one definition audit. Compiler warnings are treated as errors. Logs and integrity checks are retained as a workflow artifact.

This is reproducible machine verification, not independent human peer review. Neither strong Goldbach nor the author's universal three-case conjecture is proved. O78.1 remains open. This branch is separate from main; the canonical ledger is not modified here.

To run locally, activate Lean 4.36.0, check out the pinned Mathlib revision, execute lake exe cache get in that checkout, then run lake env bash /absolute/path/to/formalization/verify-lean.sh from the Mathlib directory.

The workflow is triggered by pushes to verification/lean-stages77-80 and relevant pull requests. A manual workflow_dispatch normally requires the workflow on the default branch. The first run must succeed before claiming independent CI certification.

## Stage 81 and public snapshot update (1 December 2026)

The current CI includes ThreeCaseObstruction.lean and has successfully completed 99 explicit audits in [run 46629315628](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46629315628). The five mathematical source hashes are now listed in SHA256SUMS. The historical description above records the initial Stages 77–80 setup. The consolidated research manuscript is [v1.3](../publications/2026-12-01-sanchez-v1.3/manuscript.md); Stages 82–86 analytical deductions are not Lean-certified.


## Intrinsic lattice / multiseed audit (3 December 2026; separate verification branch)

The [new audit module](SanchezIntrinsicLatticeAudit.lean) is separate from the historical Stage 77–81 hash manifest and build script. Its pinned source commit is `5168dbba651533f12dda1e5e76aec2ecfb5f5c66`, independently rebuilt by [run 47172289449](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/47172289449). All 57 explicit axiom audits were matched to the source and allowlist. See [ResearchReport](../results/2026-12-03/intrinsic-lattice-audit/ResearchReport.md), [declaration-level manifest](../results/2026-12-03/intrinsic-lattice-audit/formal_audit.json), and [open obligations](../results/2026-12-03/intrinsic-lattice-audit/LEDGER_DELTA.md). The historic hashes and formal sources remain unchanged. The full group-order and shared-core theorems and universal coverage are not certified by these auxiliary statements.


## Exact-support separation review (3 December 2026)

[ResearchReport](../results/2026-12-03/exact-support-separation/ResearchReport.md) · [Ledger delta](../results/2026-12-03/exact-support-separation/LEDGER_DELTA.md) · [Audit manifest](../results/2026-12-03/exact-support-separation/formal_audit.json). Nine additional declarations, 66 total in the pinned module; [successful strict CI](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/47175129301). Conditional separation is verified from exact prime support. Universal escape remains OPEN. This is a branch-local review, not a new numbered stage or admission revision.


## Anchored boundary and exact small-core review (3 December 2026)

[ResearchReport](../results/2026-12-03/anchored-boundary-small-core/ResearchReport.md) · [Ledger delta](../results/2026-12-03/anchored-boundary-small-core/LEDGER_DELTA.md) · [Audit manifest](../results/2026-12-03/anchored-boundary-small-core/formal_audit.json) · [Regression code](../results/2026-12-03/anchored-boundary-small-core/check.py). 18 additional declarations, 84 total; [successful strict CI](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/47179018101). Exact conditional compression and escape criteria are verified. Universal escape remains OPEN. Branch-local review, not a numbered stage or policy revision.
