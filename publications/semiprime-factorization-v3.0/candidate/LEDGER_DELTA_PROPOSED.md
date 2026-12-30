# Proposed append-only ledger delta — Opt12 (not applied)

| ID | Statement | Label | Dependencies/evidence |
|---|---|---|---|
| OPT11-RESULT-AUDIT | 74 result hashes and source manifest match; stored semantic outputs and 322,560 batch + 46,080 mode + 15,360 list attempts via repeated digests agree with fixtures. 800 split outputs reviewed. | Computational observation | Opt11 result archive, original source manifest, evidence/audit11.py |
| OPT11-MODEL-56 | Two portable arithmetic declarations compiled in pinned Lean with propext and Quot.sound; two new Z3 checks unsat; partition lemma/checks replayed. Cumulative reported model total 56. | Verified model lemmas, not executable refinement | PortableArithmeticDraft.log, lean_status.txt, z3_status.txt |
| OPT11-MP | Median unfiltered/filtered wall-time ratio 9.3194 on equal 640,176 position batches; roots 640,176 vs 22,026; 64 found, 16 limits. | Computational observation | evidence/big_bench.csv; original split outputs |
| OPT11-WASM-SKIP | WSL skipped Node execution and local wasm compilation due unavailable Node/linker. Exit 0 does not close these gates. | Open obligation | evidence/wasm_checks.log, wasm_build.log |
| OPT12-FROZEN | Existing native and portable source/binaries unchanged; independent seeded fixtures plus boundary cases and independent output/digest review. | Implementation / computational experiment | Input SHA256SUMS.txt, prepare12.py, validate12.py, validate_wasm12.cjs, review12.py |
| OPT12-PREFLIGHT | 21,014 native oracle calls in reduced campaign; 2,174 per portable module (bundled and newly built; identical outputs); 48 split attempts, independent review PASS. Full fixture generation checked. Full WSL campaign pending. | Computational observation | evidence/preflight/ |
| OPT12-REFINEMENT | Actual integrated executable refines status/factor/budget specification universally. | OPEN | Whole-program proof missing; 56 model lemmas do not establish it |
| OPT12-STOP | Fixed implementation validation only; stop routine WSL runs after acceptance; remaining CI gates, external audit, documentation. No automatic release on missing tools. | Plan / obligation | README.md, AUDIT_REQUEST.md, ci-opt12.yml (draft) |

No new branch/commit or main edit in this stage. No new theorem count; immutable OPEN and scoped NO-GO statuses retained. Proposed delta only. Source and result package hashes recorded in manifests; future ledger entry must pin actual reviewed commit and artifact hashes.
