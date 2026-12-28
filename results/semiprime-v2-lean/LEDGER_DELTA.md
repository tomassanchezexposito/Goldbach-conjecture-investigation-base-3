# Semiprime symmetry v2 — verification delta (2026-12-28)

Level L0/L1. Scope: mathematical specification, not JavaScript refinement or performance certification.

- SPV2-T01–T13: the 13 named declarations in `formalization/SemiprimeSymmetryV2.lean` were elaborated and their axiom dependencies printed in [run 52244623289](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/52244623289), Lean 4.36.0, pinned Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. Only propext, Classical.choice and Quot.sound were reported. The overall run failed on the separate concrete Nat.sqrt example because decide did not reduce. No clean module build claimed for that revision.
- Source commit of first attempt: 3803b31fe192092bbd5a3bc1342ab61499da053b.
- Corrected example uses the general exact_root_recovers theorem rather than decide; no theorem statement changed. Corrected source commit bebf8a485517d331b5f97901ca3fbc722493d9cd; source blob 6b246dbf7c2bc88452289f88a132529a4affee5e. [Run 52244989366](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/52244989366) was in progress at last check before this delta. Consult its actual conclusion before claiming a clean build.
- First missing theorem SPV2-O01: a refinement and termination proof connecting the actual implementation (including residue-table construction, candidate traversal, square test, bounds, and resource limits) to the Lean mathematical specification. Current finite tests are not such a proof.
- No-go: a fixed modular wheel is a necessary-condition filter, not a direct solution for the midpoint. No Goldbach existence theorem or parity-barrier bypass follows. The formalization assumes an existing odd factor pair; it does not prove existence of prime pairs for arbitrary even targets. No new mathematical novelty claimed.
- Canonical LEDGER on main remains unchanged; this delta is on the isolated verification branch.
