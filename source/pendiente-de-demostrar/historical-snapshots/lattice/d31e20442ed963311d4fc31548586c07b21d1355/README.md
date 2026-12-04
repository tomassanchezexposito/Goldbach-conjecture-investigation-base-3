# The Sánchez Conjecture — prime progressions and reflected even-number representations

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


## Branch-local formal review dossier (3 December 2026)

- [Consolidated ResearchReport](results/2026-12-03/intrinsic-lattice-audit/ResearchReport.md)
- [Ledger delta and open obligations](results/2026-12-03/intrinsic-lattice-audit/LEDGER_DELTA.md)
- [Exact 57-declaration Lean audit manifest](results/2026-12-03/intrinsic-lattice-audit/formal_audit.json)
- [Successful pinned Lean 4.36.0 run](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/47172289449)

This appendix catalogues the verification branch only: 57 audited declarations, including 50 new declarations, no unapproved axioms. It is partial formalization, not a universal proof or an admission of new numbered research. Main and the POST9400 policy are unchanged.


## Exact-support separation review (3 December 2026)

[ResearchReport](results/2026-12-03/exact-support-separation/ResearchReport.md) · [Ledger delta](results/2026-12-03/exact-support-separation/LEDGER_DELTA.md) · [Audit manifest](results/2026-12-03/exact-support-separation/formal_audit.json). Nine additional declarations, 66 total in the pinned module; [successful strict CI](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/47175129301). Conditional separation is verified from exact prime support. Universal escape remains OPEN. This is a branch-local review, not a new numbered stage or admission revision.


## Anchored boundary and exact small-core review (3 December 2026)

[ResearchReport](results/2026-12-03/anchored-boundary-small-core/ResearchReport.md) · [Ledger delta](results/2026-12-03/anchored-boundary-small-core/LEDGER_DELTA.md) · [Audit manifest](results/2026-12-03/anchored-boundary-small-core/formal_audit.json) · [Regression code](results/2026-12-03/anchored-boundary-small-core/check.py). 18 additional declarations, 84 total; [successful strict CI](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/47179018101). Exact conditional compression and escape criteria are verified. Universal escape remains OPEN. Branch-local review, not a numbered stage or policy revision.
