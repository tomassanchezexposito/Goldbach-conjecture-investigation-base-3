# Sánchez v3.0: Bounded Semiprime Factorization with Modular Filtering and Adaptive Execution

**Tomás Sánchez Expósito · 2026-12-30 · engineering validation prepublication · human review pending**

## Abstract
A bounded semiprime classification and factorization research artifact combining Fermat midpoint search, modular quadratic-residue filtering, Pollard–Brent, segmented prime-list validation, adaptive parallel execution, and a portable WebAssembly backend. The native implementation handles unsigned 64-bit inputs. The separate multiprecision known-pair benchmark evaluates products up to 256 bits under fixed position budgets. This is not a general-purpose factoring breakthrough, a proof of Goldbach, or a formally verified executable.

## Results and independent AI audit
Opt12 contains 56,669 distinct input values and 606,258 semantic consistency checks across variants and repetitions. The independent single-session AI audit reports 466,580 direct engine invocations over 23,329 distinct values, 300,018 primality comparisons, 150,386 integer-square-root comparisons, 183,346 stored output rows reviewed, 60,457 found-factor certificates checked, no observed unsound output, and 11,398 portable cases per module. Human review remains pending. Model verification is not executable refinement.

## Performance
Paired ratios are only calculated for equivalent complete semantic outputs. On the original 10-core/20-thread WSL machine, balanced batch workloads at 20 workers achieved 4.83× end-to-end and approximately 5.11× search-only speedup versus the single-worker automatic baseline. Composite workloads may slow down. The 256-bit known-pair experiment reduced square-root evaluations from 1,600,054 to 55,085 per arm (96.56% reduction); the independent auditor measured 8.08× wall-time speedup on its host for that bounded experiment. These measurements do not establish universal speedup or arbitrary 256-bit factoring capability.

## Industrial applications
Potential transfer: scientific computing and batch integer classification; constrained prime-catalogue validation; arithmetic-library regression and verification; modular prefilters for expensive multiprecision operations; offline browser computation with WebAssembly. These are proposed pilot applications, not production deployments. See [industrial applications](INDUSTRIAL_APPLICATIONS.md).

## Evidence and status
- [Audit and provenance summary](AUDIT_AND_PROVENANCE.md)
- [Machine-readable metadata](research-metadata.json)
- [Citation](CITATION.cff)
- [Stage13 published model sources](../../validation/stage13/source/)
- [Actual Stage13 workflow](../../.github/workflows/stage13-model.yml)
- [Cancelled remote run](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/52798862490)
- [Full reproducibility archive (ZIP)](Sanchez_Stage15_Prepublication%20%281%29.zip)
- [Scientific manuscript (PDF)](Sanchez_v3_Engineering_Validation_Draft%20%281%29.pdf)
- [Complete independent AI audit report](AUDIT_REPORT.md)
- [Corrected paired benchmark data (CSV)](Sanchez_v3_Opt12_Dual_Clock.csv)
- [Artifact inventory](ARTIFACTS.md): the ZIP and PDF are deposited and their Git object hashes match the original local files. Extracted sources and documentation are now publicly deposited.

## Source code and reproducibility
- [Native and portable source, HTML application, tests and Lean models](candidate/)
- [Scientific manuscript in Markdown](draft/Sanchez_v3_Engineering_Validation_Draft.md)
- [Corrected performance data and regression logs](corrections/)
- [Pinned workflow drafts (not installed or executed)](workflow_drafts/)

## Keywords
Integer factorization; semiprime; Fermat factorization; Pollard rho; Pollard–Brent; modular sieving; quadratic residues; segmented sieve; adaptive parallelism; C/C++; WebAssembly; multiprecision arithmetic; integer square root; Lean 4; Mathlib; Z3; reproducible computational mathematics; industrial arithmetic optimization.

## Related work
R. P. Brent, An improved Monte Carlo factorization algorithm, BIT 20 (1980), 176–184. M. Hittmeir, Integer factorization as subset-sum problem, Journal of Number Theory 249 (2023), 93–118, DOI: 10.1016/j.jnt.2023.02.010. No novelty over these methods is claimed merely by combining them.

## Scientific status
Historical cumulative model theorem count: 56; no new theorem claimed. Whole-executable refinement, strong Goldbach and the original universal three-case conjecture remain OPEN. Scoped deletion-stable Type II line remains NO-GO. This record is a provisional research deposit, not peer review or a final release.
