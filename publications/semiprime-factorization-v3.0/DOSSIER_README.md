# Sánchez v3.0 — Stage15 correction and prepublication dossier

**Engineering validation artifact, draft for human review, not a final release.** Date 2026-12-30. The original Stage14 audit and its evidence are unmodified. `candidate/` is a separate Opt12-based correction overlay, not the frozen archive. `corrections/` contains the exact archived timing rows, old and new summaries, targeted regression logs, provenance follow-up and source diff. `workflow_drafts/` contains pinned drafts only. `draft/` contains an English manuscript and its industrial applications section.

## Reproduction

1. `sha256sum -c SHA256SUMS.txt` from this package root. The frozen original archives are nested in `evidence/Sanchez_Stage14_External_Audit.zip`; verify their own manifests at their documented roots. Audit evidence has its own 66-file manifest.
2. `python3 candidate/summarize_dual_clock.py corrections/timings.csv /tmp/summary_dual_clock_replay.csv` (fresh output); compare with the stored new summary. This is post-hoc reanalysis, not a new benchmark.
3. `bash candidate/tests/run_stage15.sh` on Linux with GCC, Clang and Node. Optional AVX2 is skipped explicitly if unavailable. The suite does not require user-specific paths, sudo or network access. The original Opt12 full replay remains separate and can be repeated from the frozen source archive.
4. Review the auditor's report, original logs and `scripts/` in `AUDIT_EVIDENCE.zip`, including the qualified Lean replay. Repeat provenance and computational checks as an independent human reviewer. Full executable refinement and a successful remote Actions gate are still open. The previous Actions run is cancelled, not passed.

## Disposition of findings

F-01 and F-03: documented and tested separately; historical fixtures unchanged. F-02: dual-clock ratios and explicit comparison exclusions; raw timings unchanged. F-04: all supported wheels, filter/adapt flags, optional AVX2 and forced allocation failures directly tested. F-05 and F-06: maintenance invariants and compilation context documented in source. F-07: branch and cancellation confirmed read-only. F-08: reproducible toolchain identified; semantic agreement not confused with bit equality. F-09: known-pair limitation attached to source and manuscript. F-10: canonical pinned SMT blob retained and historical variant identified. F-11: pinned draft workflows prepared, not installed, not hermetic.

No new speed claim from the targeted tests, no new theorem count, no deletion-stable Type II attempt, no publication or mutation of the canonical repository. Human review remains mandatory for the proposed final release. The manuscript is an AI-assisted draft for author review; it must not be submitted without review of data, authorship, disclosure and source distribution rights.
