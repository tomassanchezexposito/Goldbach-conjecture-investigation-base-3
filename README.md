# The Sánchez Conjecture — prime progressions and reflected even-number representations

## Sánchez v3.0 — Bounded Semiprime Factorization with Modular Filtering and Adaptive Execution (December 2026)

**Tomás Sánchez Expósito — provisional engineering research release, independent AI audit completed; human review pending.**

[Publication and reproducibility index](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/tree/c4e46072cab7172bde0337d3134ec376a595fc07/publications/semiprime-factorization-v3.0) · [Scientific manuscript (PDF)](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/c4e46072cab7172bde0337d3134ec376a595fc07/publications/semiprime-factorization-v3.0/Sanchez_v3_Engineering_Validation_Draft%20%281%29.pdf) · [Full archive (ZIP)](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/c4e46072cab7172bde0337d3134ec376a595fc07/publications/semiprime-factorization-v3.0/Sanchez_Stage15_Prepublication%20%281%29.zip) · [Source code and browser application](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/tree/c4e46072cab7172bde0337d3134ec376a595fc07/publications/semiprime-factorization-v3.0/candidate) · [Manuscript in Markdown](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/c4e46072cab7172bde0337d3134ec376a595fc07/publications/semiprime-factorization-v3.0/draft/Sanchez_v3_Engineering_Validation_Draft.md) · [Independent audit report](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/c4e46072cab7172bde0337d3134ec376a595fc07/publications/semiprime-factorization-v3.0/AUDIT_REPORT.md) · [Benchmark data (CSV)](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/c4e46072cab7172bde0337d3134ec376a595fc07/publications/semiprime-factorization-v3.0/Sanchez_v3_Opt12_Dual_Clock.csv) · [Industrial applications](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/c4e46072cab7172bde0337d3134ec376a595fc07/publications/semiprime-factorization-v3.0/INDUSTRIAL_APPLICATIONS.md) · [Citation](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/c4e46072cab7172bde0337d3134ec376a595fc07/publications/semiprime-factorization-v3.0/CITATION.cff) · [Machine-readable metadata](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/c4e46072cab7172bde0337d3134ec376a595fc07/publications/semiprime-factorization-v3.0/research-metadata.json).

The research artifact combines bounded Fermat midpoint factorization, modular quadratic-residue filtering, Pollard–Brent, prime-list validation, adaptive parallel execution, C/C++, WebAssembly, Lean 4 and Z3. The native input domain is unsigned 64-bit integers; separate known-pair multiprecision experiments extend to 256-bit products. Opt12 records 606,258 consistency checks over 56,669 distinct inputs. The independent AI audit reports 466,580 direct engine invocations with no observed invariant violation and 11,398 portable cases per module. On the original 10-core/20-thread test machine, balanced batch workloads achieved 4.83× end-to-end and approximately 5.11× search-only speedup at 20 workers; performance depends on workload and hardware, and some workloads slow down. The bounded multiprecision experiment reduced square-root evaluations by 96.56%. Proposed industrial applications include scientific computing, arithmetic-library quality assurance, prime-catalogue validation, multiprecision prefiltering and offline browser computation; no production deployment is claimed.

The historical cumulative count remains 56 model theorems; whole-executable refinement, strong Goldbach and the original universal three-case conjecture remain OPEN. Native and portable backends are not universally equivalent. Remote Stage13 CI was cancelled, not passed. No claim of arbitrary 256-bit factorization, universal speedup, or human peer review is made.

## Hybrid semiprime factorization software — Sánchez v2.0.1

[Download the browser application, benchmark data and reproducible code](publications/semiprime-factorization-hybrid-v2.0.1/README.md). In the selected eight large separated-factor semiprimes, the hybrid integer-square-root and modular-sieve method completed the workload in **13.930 ms**, versus **1,282.198 ms** for the original additive method (approximately **92.05× faster**) and **40.711 ms** for root-only (2.92× faster). Across 967 distinct semiprime fixtures, the wheel reduced candidate checks by 84.80%. Root-only remained faster for close factors. These are finite, hardware-specific measurements, not universal speed or new complexity claims. The mathematical model has 27 Lean 4 audited theorems; whole-program JavaScript certification remains open.


**Public mathematical research repository — Tomás Sánchez Expósito, independent researcher.**

> **Mathematical status: OPEN.** The author's conjecture asserts inclusive coverage by a prime plus one, twice a prime, or two distinct primes with reflected doubles. The name is the author's proposed designation; no established nomenclature, priority, or universal proof is claimed.

## Current working paper (v1.3, 1 December 2026)

**[The Sánchez Conjecture: Exact Reflected Sieving, Formal Verification and the Prime–Semiprime Balance](publications/2026-12-01-sanchez-v1.3/manuscript.md)**

- [Publication and reproducibility archive](publications/2026-12-01-sanchez-v1.3/README.md)
- [Lean 4 formal sources and build instructions](formalization/)
- [Independent CI run: 99 explicit axiom audits](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46629315628)
- [Canonical research ledger](LEDGER.md)

The consolidated paper reports exact finite identities, elementary obstructions, finite computations, and derived analytic consequences through Stage 86. The signed dyadic mean and lower asymptotic proportion of positive balances (at least 51.95%) await independent analytical review; neither establishes pointwise positivity for every residual target. SSRN v1.3 is **prepared for submission, not submitted or posted** at the time of this archive. The earlier v1.2 record is retained below.

## Previous paper and reproducibility archive

**SSRN preprint v1.2:** *Reflected prime pairs on 3 + 2a: exact sieving, a three-case conjecture and a Type II obstruction* (Tomás Sánchez Expósito; manuscript dated 22 November 2026). **Submitted to SSRN and under review according to the author's 23 November 2026 confirmation; the subsequent status has not been independently verified.** No public SSRN URL or DOI is assigned or verified here.

- [English preprint PDF](publications/2026-11-23-ssrn-v1.2/Goldbach_v1.2_EN_SSRN.pdf) (11 pages; byte-identical to the file supplied for SSRN).
- [Spanish PDF](publications/2026-11-23-ssrn-v1.2/Goldbach_v1.2_ES.pdf) (parallel translation).
- [Complete reproducibility ZIP](publications/2026-11-23-ssrn-v1.2/Goldbach_v1.2_suplemento.zip), also extracted under [supplement/](publications/2026-11-23-ssrn-v1.2/supplement/).
- [Publication record and source hashes](publications/2026-11-23-ssrn-v1.2/README.md).
- [Canonical research ledger](LEDGER.md) and [independent mathematical referee dossier](review/INDEPENDENT_REFEREE_DOSSIER.md).

All 17 deposited artifacts were matched to their exact Git object IDs. The ZIP's SHA-256 checklist passes, and the deterministic finite tests were run. **Reproducibility does not establish a proof of universal Goldbach.** Internal analytic derivations T73.5, T74.3 and T75.1 still await independent human scrutiny; [Stage 76 PR #27](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/pull/27) remains open, draft and unmerged.

## The Sánchez Conjecture (author's three-case statement)

The proposed statement is: **Every even integer N > 2 can be represented in at least one of these ways:**

1. **Prime plus one:** N = p + 1 for some prime p.
2. **Double of a prime:** N = p + p for some prime p.
3. **Two distinct primes with reflected doubles:** N = p + q, for primes p < q, such that N - 2p = 2q - N.

The reflection equation follows automatically from p + q = N. It explains the arrows in the original spreadsheet, but **does not** prove that the endpoints are prime.

### Open residual obligation

Let H contain the even integers N >= 4 such that both N - 1 and N/2 are composite. The first two representation types are unavailable on H; the unresolved task is to prove:

**For every N in H, there exist distinct primes p < q with p + q = N.**

This is not known to be true from a complete universal proof. The project studies this three-case formulation as its primary statement, without claiming its coverage has been demonstrated.

## Original coordinate system

Odd candidates are written 3 + 2a. For any even N >= 6, reflected positions satisfy:

    a + b = N/2 - 3

The wheel modulo 210 is used to encode local congruence compatibility. Such compatibility does not imply primality.

## Repository organization

| Path | Purpose |
| --- | --- |
| [docs/research_statement.md](docs/research_statement.md) | Exact statement, notation, residual set and relation to reflected arrows |
| [docs/research_roadmap.md](docs/research_roadmap.md) | Proof obligations, pointwise second-moment audit and success criteria |
| [docs/research_protocol.md](docs/research_protocol.md) | Rigorous evidence labels and reproducibility protocol |
| [docs/prior_research_register.md](docs/prior_research_register.md) | Staged intake of earlier research and source provenance |
| [src/](src/) | Reference algorithms and future computational implementations |
| [tests/](tests/) | Small deterministic regression tests |
| [experiments/](experiments/) | Reproducible experiments and parameter records |
| [lean/](lean/) | Historical Lean research files |
| [formalization/](formalization/) | Independently compiled Lean 4 / Mathlib modules for Stages 77–81 |
| [results/](results/) | Audited results and verified certificates |

## Run the reference checks

Python 3.9+ is sufficient for the initial reference code:

~~~bash
python -m unittest discover -s tests -v
~~~

These tests check exact calculations on finite examples. **Passing them does not establish universal coverage.**

## Current research focus

The first missing theorem O78.1 is nonemptiness of the exact reflected sieve at every residual target in H. A signed Type II margin (O75.1) or positivity of the prime–semiprime balance everywhere on H would suffice, but is stronger and has not been established. The Stages 85–86 averaged results do not close this obligation. The modeled-subset deletion no-go has a restricted domain and does not refute the actual-prime problem. See [current task status](tasks/NEXT_TASK.md).

## Provenance and caution

Earlier research stages (1–55), spreadsheet/video source materials, and supporting manuscripts have **not** been automatically imported or revalidated by the initial repository setup. Stages 56–76 are indexed by the canonical ledger using pinned commit references on historical research branches. Each source should be brought in with provenance, independently checked, and classified before being treated as a proved result.

All mathematical writing and commit messages within this repository are in English.

## Twin primes in origin-3 coordinates — December 2026 research record

[An Additive Double Sieve for Twin Primes in Origin-3 Coordinates: Formal Verification, Prime-Double Symmetry and Segmented Computation](publications/twin-origin3-segmented-sieve/README.md) — provisional research record, 18 named Lean 4 declarations verified, exact square-start exclusions and finite segmented-sieve benchmark. Human review pending; no claim of a proof of twin-prime infinitude or Goldbach. [Machine-readable metadata](publications/twin-origin3-segmented-sieve/metadata.json) · [Citation](publications/twin-origin3-segmented-sieve/CITATION.cff) · [Pinned CI](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/52466606993).
