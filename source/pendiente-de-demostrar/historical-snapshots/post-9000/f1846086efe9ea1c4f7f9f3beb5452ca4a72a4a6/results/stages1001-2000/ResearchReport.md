# Block 1001–2000 — review gate, bounded reproducibility work, early stop

Base d625eb90f85f1997a1b10a7a1d37a9f49d6499ea (PR #53). The user changes the planning cadence to 1000 slots per block. This does not override the scientific stop criteria or certify unexecuted slots. Budget: one bounded review-gate pass, one exact finite cross-check, at most five deliverables plus an append-only ledger delta. L0–L2 only.

## Novelty and first missing theorem

Reopened LEDGER blob 46c674b7f2a7a435e09861c495397fc2023ae52d and the Stage 1000 report blob 1305be8fb630f74b6f22fe9416b4a991c4d884c7. The first missing universal theorem is O78.1: for every even N>=4 with N-1 and N/2 composite, there are distinct primes p<q summing to N. O75.1 remains open. The first missing input for the stratified transfer is O951.1: E_strat=o(L(mu)) for growing mu along an explicitly justified actual-prime regime, where E_strat is the coefficient-weighted sum of joint binomial-moment discrepancies including j=0, as defined in C946.1. It is the same unresolved correlation family as O851.1. G960.1 already stops dependent attempts; no new candidate is opened under a different name. Fixed target-erasing deletion in the enlarged support leaves singular factors unchanged and can preserve the zero-density asymptotic when O(1/log X)=o(L(mu)); do not assert that all stronger moment premises are deletion-stable. Even a relative zero-density law is not a universal existence result.

Literature gate: DLMF Sections 18.19 and 18.22 (HTML reopened, classical orthogonality and recurrences); A. Prekopa, Boole-Bonferroni Inequalities and Linear Programming, DOI 10.1287/opre.36.1.145 (abstract search result, not a full proof review); Oliveira e Silva, Herzog and Pardi, Math. Comp. 83 (2014), 2033–2060, DOI 10.1090/S0025-5718-2013-02787-1 (published abstract/search extract, verification through 4*10^18); Pintz arXiv:1804.09084v2 (abstract, ordinary Goldbach exceptional set E(X)<X^0.72 for sufficiently large X); Chen's p+P2 theorem corroborated by explicit-version abstract arXiv:2207.09452 and MathWorld; Helfgott arXiv:1312.7748v2 (abstract, every odd N>5). These are baseline results, not claims of latest records. No new theorem or priority claim. No new L4 route.

## Actual gate checks

- PRs #52 and #53 list no pull-request reviews. The received external transcript is the previously reconciled Stage 190 second pass; no external report covering 191–1000 was supplied. Absence of PR reviews does not establish absence of private correspondence. The review-dependent gate is blocked.
- At pinned Stage 1000 commit d656a554a19e6d773bb03e8e5670a80384b8433f, every one of the 48 paths in review/STAGE1000_SELECTED_GIT_BLOBS.txt returned the expected Git blob identifier via the connector. Four groups of 12 were used after a larger single batch exceeded the tool-call budget (no result counted for it). This is identifier comparison, NOT local SHA-1 recomputation, complete tree coverage, or the verification of the absent 112-path package.
- All eight historical CI jobs succeeded. Original job logs were retrieved, timestamps and ANSI colors stripped, and multiline axiom lists parsed. An initial single-line parser missed two wrapped declarations; the corrected parser found the following distinct targets, no duplicates across jobs, and no unapproved axioms (only propext, Classical.choice, Quot.sound). No new CI or local Lean build.

| Run | Job | Distinct declarations |
| --- | --- | ---: |
| 46751259174 | 143014700781 | 245 |
| 46836895456 | 143307454855 | 2 |
| 46840052424 | 143318063198 | 3 |
| 46842402816 | 143326055785 | 3 |
| 46845410359 | 143336306274 | 3 |
| 46848326863 | 143346229474 | 2 |
| 46854396202 | 143367058253 | 2 |
| 46856102916 | 143372945504 | 2 |
| Total | eight separate jobs | 262 |

Historical aggregate 261 theorem audits and one definition (CompositeNat). CI evidence only, not a single 262-target build. Analytic distribution results not certified.

## Finite cross-check (computational observation)

Instead of the Stage 1000 monomial/Touchard implementation, evaluate the monic Charlier polynomials by C_(j+1)(x)=(x-lambda-j)C_j(x)-lambda*j*C_(j-1)(x). For a degree-D polynomial, use the D+1 integer values and Newton forward differences to compute its exact expectation under Poisson(b) via E binom(Z,j)=b^j/j!. This is a separate implementation of the same mathematical identities, not an external referee report. No floating arithmetic. Test lambda=1,2,4,8,16 and d=0..8 (historical), then lambda=1/3,5/2,17/2,32 and d=9..12 (additional), b=lambda,lambda+1/2,lambda+1, x=0..64. All tests pass: 61 intensity-degree fixtures, 183 widths, 409 orthogonality checks (for C_d against C_j, j<=d), 3965 integer brackets, 3904 shifts, 61 majorant means. Reproduces these historical polynomial fixtures, not the arithmetic factor rows, all archived verifiers, or asymptotic model estimates. No primality tests required.

Command: Python 3.13.5, python verify_newton.py, standard library only; /usr/bin/time reported elapsed 1.76 s, exit 0. Source blob d9e4a540bb6fe457ee1bb9e7c811d790511f4587, SHA-256 756dc12366f98135b212d93ef983d7641f5e5289411111173da93e76d5321bff. Log blob 388b6dddab9f5ea2e9a747f3c41ddecb800c91b8, SHA-256 3e749deff3a44855d2e543632760dc8167cd461c4e4f860ca0dc0753267d6068. Both local Git hashes matched the returned remote blob identifiers and read-back texts. No new theorem certification or novelty claim.

## Stop and planning cadence

Stage 1001 review gate opened; the above support tasks were actually executed during it. The external review remains missing, and the first missing theorem did not change. Therefore the gate has NOT passed and the remaining 1002–2000 slots are NOT EXECUTED. In particular do not turn the following planning windows into completed achievements: 1002–1100 reconcile a genuine external review and address challenged proofs; 1101–1200 audit exact definitions and formal scope; 1201–1300 reproduce challenged computations; 1301–1400 review model tail and coefficient bounds; 1401–1500 examine arithmetic joint-moment hypotheses; 1501–1600 parity/novelty gate; 1601–1700 pursue only a genuinely new admissible lemma; 1701–1800 independent verification; 1801–1900 manuscript revisions if justified; 1901–2000 integration. All are conditional planning windows, subject to early stop and reallocation after review. Do not start a later block merely by renumbering. Human review, full pinned archive verification, local Lean rebuild and r2 PDF build remain pending. No new analytic status promotion or main merge. Both conjectures open.
