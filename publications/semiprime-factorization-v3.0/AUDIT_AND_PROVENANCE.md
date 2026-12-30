# Audit and provenance

Independent AI audit dated 2026-12-30 (Claude, single session; not peer review). No critical defect observed. Portable gate and browser acceptance passed independently. Lean replay used narrower import Mathlib.Tactic.Linarith due to blocked cache; original local replay used the unmodified sources. Three model lemmas and six Stage13 SMT obligations reproduced; 63 partition and two portable SMT obligations also reproduced, without increasing the historical 56-theorem count.

Stage15 correction dossier addresses F-01–F-11: list status semantics, dual-clock measurements, cap misuse, broad-wheel tests, cache invariant, compilation context, provenance, WASM toolchain reproducibility, known-pair scope, canonical SMT source, and pinned workflow drafts. Targeted tests are reported as 81,920 wheel/configuration comparisons, 144 forced allocation-failure cases, 79 status checks. Additional independent-oracle replay timed out in the author-side environment; no PASS asserted for that attempt.

Remote provenance: verification/semiprime-v3-stage13 points to c9770a26c72971b69d5b17e04d9c7d4443731174 at the last confirmed inspection. Installed workflow .github/workflows/stage13-model.yml, not the broader handoff draft. Run 52798862490 was cancelled; both lean and smt jobs cancelled. No remote success claimed. The LEDGER on main was unchanged at blob aa634f1a082dfeb230a456f21717096225424b26. Human review, full executable refinement, and remote CI remain open.

The full signed-off-by-human publication is pending; this is a discoverable provisional summary of the research dossier.
