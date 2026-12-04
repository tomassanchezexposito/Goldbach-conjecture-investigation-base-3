# Reproducibility and evidence policy

Run from the repository root: `python3 -m unittest discover -s tests -v`. The computational CI also checks every tracked file named SHA256SUMS in its containing directory, using the exact archived bytes (no CRLF conversion), and checks v1.3's Git blob manifest against the Git tree. It runs the small exact local-factor checks for Stages 85/86 and compiles archived C++ verifiers to a temporary directory. Historical full experiments are manual, with a timeout; no new range or proof is inferred. A failed manifest is an integrity incident, not something to suppress or rewrite silently. Timings are not byte-identical across machines.

Lean uses the existing pinned Mathlib checkout and strict `verify-lean.sh` (Lean 4.36.0, Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842). A second Lake project is deliberately deferred until an equivalent build and audit is demonstrated: adding an untested lakefile would introduce a second source of dependency truth. The legacy lean/ directory is historical. New manifests use relative SHA-256 paths; older CoCalc manifests and evidence remain immutable. The Git blob SHA-1 and file SHA-256 are different identifiers. Duplicate filenames across stages are scoped by their full paths. Archived logs and original ZIPs are not removed.

Licence scope is in LICENSE. CITATION.cff does not invent a DOI, published SSRN listing or external peer review.

## First independent computational CI run

[Run 46722332146](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46722332146), job 142910814866, source commit 0c6103b00fec7aef7d3ff1ab109db76cb0833708: completed successfully. Python regression tests, all tracked SHA256SUMS at that snapshot, the v1.3 Git blob manifest, Stage 85/86 exact local checks and compilation of three C++ verifiers passed. The full historical C++ experiments were not rerun; the workflow input was false. CI also reports Node 20 action-runtime deprecation; pinned action revisions retained pending a separate compatibility test.
