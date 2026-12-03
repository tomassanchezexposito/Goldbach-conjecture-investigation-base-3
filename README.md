# The Sánchez Conjecture — prime progressions and reflected even-number representations

**Public mathematical research repository — Tomás Sánchez Expósito, independent researcher.**

> **Mathematical status: OPEN.** The author's conjecture asserts inclusive coverage by a prime plus one, twice a prime, or two distinct primes with reflected doubles. The name is the author's proposed designation; no established nomenclature, priority, or universal proof is claimed.

## Primary intrinsic formulation — evaluation proposal (3 December 2026)

The [primary research statement](docs/research_statement.md) now uses the origin-3 square-start forbidden progressions and the equivalent residual noncoverage problem. The original inclusive three cases, the domain H, and R(N) are unchanged. The new [formal audit and evaluation addendum](review/INTRINSIC_FORMULATION_EVALUATION.md) records the successful Lean run, corrections to modular compatibility and anchored deletions, and finite statistics. This is a post-stage-9000 presentation and verification reconciliation, not a proof or a new numbered research block. The independent scientific evaluation scheduled for 12000 has been brought forward to the closure of stage 9000; no further direct attack is authorised before its decision. No prior manuscript is replaced by this working statement.

## Current archived working paper (v1.3.1, 1 December 2026)

- [v1.3.1 manuscript](publications/2026-12-01-sanchez-v1.3.1/manuscript.md) and [PDF](publications/2026-12-01-sanchez-v1.3.1/Sanchez_Conjecture_v1.3.1_EN.pdf). This is the immutable editorial review copy; submission or posting is not asserted.
- [Paper I — exact reflected sieving, formal verification and computation, reviewer copy r1](publications/stage201-review/Paper-I.md); [historical Stage 200 draft](publications/stages191-200-paper-I/manuscript.md).
- [Paper II — signed prime–semiprime balance, reviewer source r2](publications/stage201-review-r2/Paper-II.md); [previous r1 source](publications/stage201-review/Paper-II.md) and [historical Stage 200 draft](publications/stages191-200-paper-II/manuscript.md). r2 updates literature and endpoint explanations; PDF build and visual preflight pending. Existing r1 PDF evidence remains unchanged.
- [Stage 1000 audit reconciliation and v1.3.1 reference erratum](review/STAGE1000_RECEIVED_AUDIT_RECONCILIATION.md). The received audit matches the already archived Stage 190 second pass, not an external review of stages 191–1000.
- [External AI-assisted audit evidence](results/stages191-200/ExternalAudit.md), [canonical ledger](LEDGER.md), and [pinned cumulative CI, 245 distinct explicit audit targets](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46751259174). These cover 244 theorems and one definition, not the analytic circle-method proofs.
- [Complete 16-module SHA-256 manifest](formalization/SHA256SUMS.stage200): run sha256sum -c SHA256SUMS.stage200 inside formalization/. The original SHA256SUMS is retained because historical CI pins its blob. The three supplementary modules remain pinned by their Git blobs in stage181-cumulative-lean.yml.

The second external AI-assisted audit reports 64/64 source hashes and finite computational reproduction. Source inspection is not a local Lean rebuild; human peer review is pending. Paper I and Paper II are new review drafts, not published versions. Strong Goldbach and the three-case conjecture remain open; the signed exceptional estimate under GRH and fixed-order arithmetic expansion remain analytic candidates. No growing-order arithmetic result or effective numerical threshold is claimed.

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

## Repository organisation and reproducibility update (1 December 2026)

The historical `lean/` directory is retained as a pointer; active certified modules are in [formalization/](formalization/). Stage evidence lives in `results/` and versioned publication evidence directories; historical paths and manifests remain unchanged. The disposition of Stages 83–84 has not been established from the available trees. The canonical LEDGER's dated administrative entries supersede the original snapshot header. The computational CI distinguishes fast regression checks and full manually requested historical runs. See [REPRODUCIBILITY.md](REPRODUCIBILITY.md) for precise commands and evidence scope. New releases use relative-path SHA256SUMS and a build manifest; retain the archived v1.2 ZIP, rather than deleting provenance or duplicating future release directories.

## Current review bundle (1 December 2026)

[Editorial v1.3.1 archive](publications/2026-12-01-sanchez-v1.3.1/) and [Stages 119–130 research evidence](results/stages119-130/ResearchReport.md). Independent editorial and computational checks are recorded in their respective manifests. Cumulative integration is subject to CI and review; no universal or publication-status claim is promoted.
