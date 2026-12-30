---
title: "Sánchez v3.0: Bounded Semiprime Factorization with Modular Filtering and Adaptive Execution"
subtitle: "Engineering validation, independent computational audit, and proposed industrial applications"
author: "Tomás Sánchez Expósito — independent researcher"
date: "30 December 2026 — Prepublication draft for human review"
geometry: margin=25mm
fontsize: 11pt
colorlinks: true
linkcolor: blue
urlcolor: blue
---

# Abstract

We report the engineering development and evaluation of a bounded integer-classification and semiprime-factorization prototype combining Fermat midpoint search, modular residue filters, Pollard--Brent factorization, validated prime lists and adaptive parallel batch execution. The native implementation handles unsigned 64-bit inputs; a distinct portable WebAssembly backend implements bounded Fermat/Brent and direct list search. A frozen validation campaign (Opt12) includes 453,120 timed entries, 606,258 semantic/digest consistency checks and 3,840 known-pair multiprecision split attempts. These are counts of repeated checks, not distinct integers. On a single 10-core/20-thread host, the serial-to-20-worker median paired speedup on the balanced cohort is 4.83× end to end and 5.11× during the recorded search phase, with identical semantic outputs. Performance is workload-dependent, and some variants are slower. An independent AI audit found no incorrect result in its finite tests, reproduced the portable and multiprecision gates, and identified documentation, statistical and provenance corrections addressed in a separate candidate overlay. Three replayed Lean model lemmas and six Stage13 SMT obligations do not establish whole-executable refinement. We outline prospective industrial pilots in bounded arithmetic services, catalog validation, arithmetic quality assurance, modular prefiltering and offline computation. No general factorization superiority, cryptographic breakthrough, industrial deployment or proof of Goldbach is claimed. Independent human review and a successful hosted CI replay remain pending.

**Keywords:** integer factorization; semiprime; Fermat method; Pollard--Brent; modular wheel; quadratic residues; prime-list validation; parallel batch processing; WebAssembly; Lean; SMT; reproducibility; industrial arithmetic.

# 1. Scope and prior art

The project originated in a study of additive symmetry and odd integers of the form $3+2a$. For odd prime factors $p,q$, the sum $N=p+q$ is even. A known product $M=pq$ can be rewritten as a difference of squares. This identity is classical and is not an existence criterion for a prime representation of an arbitrary even number. We distinguish the practical factoring problem from strong Goldbach and the universal three-case conjecture, both of which remain open.

Fermat's difference-of-squares algorithm is especially relevant to close divisors. Brent's improved Pollard method [1] and modular sieving for integer factorization, including Hittmeir's treatment of special-purpose methods [2], are prior art. The present contribution is an engineering implementation and reproducible evaluation of a portfolio of such techniques, not a new asymptotic complexity theorem. The work is classified as L1 in the project's staged research programme.

# 2. Mathematical formulation

Let $M=pq$ be an odd semiprime, with odd primes $3\le p\le q$, and set

$$m=\frac{p+q}{2},\qquad d=\frac{q-p}{2}.$$

Then $M=m^2-d^2$ and $p=m-d$, $q=m+d$. In the coordinates $p=3+2a$, $q=3+2b$, one has $m=3+a+b$ and $d=b-a$. These are exact reparameterizations. They are distinct from base-three notation and from residue classes modulo three.

The midpoint satisfies $m\ge\lceil\sqrt M\rceil$. Since $(p-3)(q-3)\ge0$, we have $3(p+q)\le M+9$, so $m\le\lfloor(M+9)/6\rfloor$. The parity of $m$ is odd when $M\equiv1\pmod4$, and even otherwise; $d$ has the opposite parity. For an even wheel $w$, a necessary condition on $m\bmod w$ is that $m^2-M$ be congruent to a square with the required parity. Additional tests modulo 9, 16 and 13 are also necessary conditions. An actual integer solution cannot be removed by these tests, although passing them does not ensure a solution. No prime-existence claim follows from residue information alone.

The wheel table and the thread-local cache exploit repeated residues; every supported wheel is divisible by four, so $M\bmod w$ determines the parity key. If a valid list of allowed primes has maximum $C$, a candidate smaller factor must obey $\lceil M/C\rceil\le p\le\lfloor\sqrt M\rfloor$. That bound reduces restricted search without supplying unknown factors to the solver.

# 3. Implementation and contracts

The native C/C++ application uses short Fermat search, wheel-filtered midpoint search and bounded Brent, with exact uint64 inputs and wider arithmetic where required. The auto portfolio uses eight initial Fermat positions, 32 filtered candidates and at most 200,000 Brent evaluations; hybrid-only search permits up to 20,000 candidates. Even inputs have separate handling. Native lists are strictly increasing distinct primes, with an adaptive choice of segmented or individual/parallel validation; the list query path is serial. No-list batches may use 1--20 workers. The portable freestanding C/WASM implementation uses 64 initial positions and up to 200,000 Brent evaluations; its list path uses up to 20,000 eligible divisor checks. These work units and budgets are not interchangeable. The native application accepts up to one million entries per batch or list; the browser limits batches to 1,000 entries and lists to 200,000 entries/8 MB.

\newpage

| Status | Unrestricted mode | Restricted list mode |
|:--|:--|:--|
| 0 | Out of domain; also invalid portable no-list cap | Out of domain |
| 1 | Verified prime pair | Verified pair, both admitted |
| 2 | Prime input | Not returned |
| 3 | Composite, not semiprime | Not returned |
| 4 | Inconclusive within budget | Inconclusive within budget |
| 5 | Not returned | No admissible pair (includes prime and non-semiprime inputs) |

Malformed input or lists are rejected separately. A limit is never a certificate of non-existence. The two backends may return different inconclusive results. The 80--256-bit module is a *known-pair split benchmark*, not a certified arbitrary multiprecision semiprime factorizer. Its even path returns a split without a primality check; primality evidence above 64 bits is probabilistic. The native 64-bit deterministic Miller--Rabin witness set is a known algorithmic component, not a new result of this project.

# 4. Frozen evaluation and corrected performance reporting

Opt12 is a fixed holdout campaign with 14 fixture groups. It uses the seed 2026123012, eight no-list timed cohorts, three list timed cohorts, and separate small, prime and boundary classification cohorts. Each timed cell is repeated 15 times in interleaved order. The reference factors are used after execution, not passed to the solver. The 885 timed batches contain 453,120 entries. The archived verifier's 606,258 checks are derived from 56,678 fixture rows spanning 56,669 distinct values of $M$; repeated rounds and variants are not new inputs. The separate multiprecision dataset contains 192 distinct products and 3,840 split attempts.

The Stage15 correction reanalyses the original timing rows without retiming or tuning on the holdout. A ratio is reported only when complete semantic digests match the serial auto baseline at every paired repetition. Seven cells with different digests and three list cells without a baseline are excluded. Both clocks are informative: `wall_ns` measures subprocess end-to-end latency, while `search_ns` measures the recorded search phase, including worker management where applicable. The latter is not a pure single-kernel timing. The former can be dominated by startup, parsing and validation. In fast cohorts up to 89.7% of the ratio-of-medians wall time is outside the search phase. Reported speedup is the median of baseline/variant paired times, not a ratio of unpaired averages.

| Cohort / variant | Wall ratio | Search ratio | Found / limit |
|:--|--:|--:|:--|
| Balanced / 20 workers | 4.83× | 5.11× | 501 / 11 |
| Unequal / 20 workers | 3.03× | 4.74× | 512 / 0 |
| Composite / 20 workers | 0.82× | 0.72× | 0 / 0 |
| Composite / Brent | 1.39× | 4.95× | 0 / 0 |
| Square / 4 workers | 1.16× | 1.75× | 512 / 0 |
| Upper64 / 16 workers | 1.19× | 1.68× | 512 / 0 |

*Table 1.* Selected same-output comparisons from `summary_dual_clock.csv` (Stage15 post-hoc reanalysis). A value below one is slower than baseline. A zero found count for the composite cohort reflects correct non-semiprimality classification, not failure to process the inputs.

For the balanced 20-worker cell the descriptive 95% paired-bootstrap intervals are 4.44--5.55 for wall time and 4.64--5.94 for search time. Each uses 4,000 resamples of 15 paired ratios, order-statistic indices 100 and 3899 (zero-based), with identical draws for both clocks. Forty-one nontrivial intervals are not adjusted for multiple comparisons; they are descriptive rather than confirmatory. This reanalysis may give different endpoints from earlier bootstrap conventions. The medians reproduce the archived wall ratios. The median multiplier of search/wall speedup across the 41 cells is 1.23. Thread-count results are hardware- and workload-specific; they do not justify selecting 20 workers universally. The auditor had only two vCPUs and could not independently reproduce the author's thread-scaling measurements.

## Multiprecision experiment

At equal position budgets, the filtered and unfiltered variants both examine 1,600,054 midpoint positions per full batch, recover 160 known pairs and leave 32 inconclusive. The filter reduces root extractions from 1,600,054 to 55,085 (96.56%). The archived WSL median paired time ratio is 9.24×; the ratio of medians is 9.29×. The independent audit reports a ratio of medians of 8.08× on a different host. These are results on a deliberately structured benchmark, not a general speedup for factoring arbitrary 256-bit numbers.

# 5. Independent computational audit and formal scope

The Stage14 audit by Claude was independent of the author-side campaign, but produced by one AI system in one session and not peer-reviewed by a human. It verified all original archive manifests, regenerated 22 fixture files byte-for-byte, and used its own Baillie--PSW oracle for an additional finite check. Its recorded results include 466,580 direct engine invocations over 23,329 distinct inputs, 300,018 primality comparisons, 150,386 integer-root comparisons, 183,346 stored result rows and 60,457 rechecked status-1 factor pairs. No unsound output was detected in those samples. BPSW is a probable-prime test, not a universal proof of primality. The audit reports zero errors/leaks in the two Valgrind tests and zero ThreadSanitizer warnings in 16 runs; neither result proves the absence of all future defects.

The portable gate passed on 11,398 cases per module, and browser acceptance passed seven scenarios. Clang/LLD 17.0.0 rebuilt the bundled WASM byte-for-byte; clang/LLD 18.1.3 generated different bytes with identical tested outputs. Native and WASM agreed on the 11,398-case sample, but the auditor constructed two divergences in 360 additional cases, both sound differences in budget exhaustion. Therefore full native/portable equivalence is not asserted.

The pinned Lean 4.36.0 model replay concerns three lemmas (interval splitting, modular addition and short Fermat delta bound), with the standard axiom dependencies `propext` and `Quot.sound`. The independent auditor used a narrower Mathlib import due to blocked cache access; the original local replay used the untouched sources. Six Stage13 SMT obligations were replayed, and the audit checked non-vacuity and separate machine-arithmetic bitvector properties. The historical project count of 56 model theorems does not increase from these replays. The executable's primality routines, root exactness, parsing, memory ownership, cache coherence, concurrency, cancellation, status semantics and cross-backend refinement are not thereby formally certified.

The first missing theorem is a refinement result from the actual executable to the specified status/factor/work-bound contract for every representable input and valid immutable prime list. Finite testing cannot replace that theorem. The Stage13 model workflow is associated with commit `c9770a26c72971b69d5b17e04d9c7d4443731174` on the observed `verification/semiprime-v3-stage13` branch. Run 52798862490 was directly confirmed cancelled; no remote CI pass is claimed. The broader CI remains a draft.

# 6. Industrial applications and technology transfer

The following are proposed applications of the validated components, not industrial adoption claims. The transfer criterion is a measurable improvement on an independently collected, representative workload while preserving the applicable result contract. Each candidate should be benchmarked against suitable existing libraries and algorithms (e.g. GMP/FLINT/PARI and established factoring methods, including ECM where appropriate). Such comparisons are future work, not reported results.

## 6.1 Bounded integer-factorization and classification services

A service processing large batches of unsigned 64-bit integers can combine fast classification, verified factor pairs and explicit inconclusive states. The demonstrated batch parallelism is relevant to scientific computing pipelines and arithmetic-intensive data-processing services. On the synthetic balanced cohort, both the end-to-end 4.83× and search-phase 5.11× figures are directly applicable only to the measured host and protocol. A pilot should track completed classifications per second, p50/p95/p99 end-to-end latency, CPU-seconds per resolved item, peak memory, failure rates and reproducible outputs across worker counts. Use an adaptive worker policy; the composite cohort shows that parallelism may be counterproductive.

## 6.2 Catalog-constrained arithmetic and data validation

Where a system already has a trusted domain-specific catalog of admissible primes, restricted pair validation can determine whether a product belongs to the catalog product set, without first solving an unconstrained factorization in every case. Candidate contexts include mathematical datasets, synthetic test-data generation, arithmetic rule validation and controlled number-theoretic workflows. The list mode accepts only validated prime sets and distinguishes absence from exhaustion. A pilot should compare total ingest/validation/query time, cold versus reused-list costs, memory and exact agreement with a direct list oracle. The value depends on genuine catalog constraints; it does not extend to an arbitrary product whose factors need not belong to the catalog. No general database indexing benefit has been demonstrated.

## 6.3 Arithmetic quality assurance and defensive testing

The boundary fixtures, pseudoprime cases, root tests, cross-compiler comparisons, allocation-failure probes and SMT models are reusable in test suites for numerical libraries. A practical application is regression detection for overflow, factor-product consistency and incorrect status reporting in fixed-width arithmetic. Success should be measured by defect detection against seeded mutations and coverage of documented edge cases, not by the number of repeated calls alone. In security-adjacent contexts, restrict testing to owned or explicitly authorized systems and synthetic or legacy test inputs. This research does not establish a method for breaking modern RSA, deriving wallet secrets or recovering encryption keys. NIST's published key-management guidance [3] illustrates that production RSA modulus sizes are far beyond the demonstrated 64-bit solver domain and the structured 256-bit split benchmark. No security certification or real-world cryptographic vulnerability is claimed.

## 6.4 Modular prefiltering in scientific arithmetic

The 80--256-bit known-pair experiments demonstrate a reusable pattern: perform inexpensive necessary residue tests before expensive exact square-root operations. This is potentially useful in number-theoretic experiments, search kernels and mathematical software whose candidate predicates admit sound modular filters. The 96.56% reduction in root extractions is a concrete experimental observation, not a transferable percentage for other algorithms. A pilot should count candidate visits, expensive operations avoided, total runtime, allocation cost and correctness against an independent oracle. Compare with standard modular-sieving implementations before claiming novelty or commercial value.

## 6.5 Offline and edge-side computation

The standalone WebAssembly/HTML prototype can execute bounded 64-bit arithmetic locally in a browser, accept prime lists, cancel work and export CSV. It is suitable as a prospective educational, diagnostic or QA tool where installation and data transfer are undesirable. Pilot evaluation should include browser/device compatibility, responsiveness, memory limits, cancellation semantics and explicit inconclusive handling. The portable implementation is not a full native port; the audited budget divergences must be disclosed. No production service-level agreement or security sandbox certification has been established.

## 6.6 Transfer gates

Before deployment, select a real workload and an incumbent baseline; freeze an independent acceptance corpus; measure both search and end-to-end costs under equal output semantics; require independent human review and a maintained reproducibility pipeline; and test failure handling, resource limits and portability. The current evidence supports investigation of these pilots but not a claim of market readiness, energy savings, compression gains, GPU acceleration, arbitrary-precision superiority or cryptographic disruption. Integration of PRMC and comparison against ECM are open work.

# 7. Corrections, limitations and availability

Stage15 addresses the audit findings without changing the factoring algorithm: it clarifies list and portable status contracts; reports both clocks; adds targeted wheel and allocation-failure regressions; documents the cache invariant, compilation context and WASM toolchain; identifies the known-pair limitation and canonical SMT source; and prepares pinned workflow drafts. In the correction environment, 81,920 wheel/flag comparisons across four builds/configurations, 144 forced allocation-failure checks, 52 native edge cases and 27 portable edge/cap cases passed. The original Opt12 reviewer was rerun successfully (606,258 and 3,840 checks). An additional attempt to rerun the auditor's own oracle timed out and is not a new successful result. All original archives are preserved; the new candidate is separate. The pinned CI drafts have not been installed or executed, and the host image and dependency installers are not hermetically pinned.

The research materials are intended for public deposit after human review. The canonical project repository is [Goldbach-conjecture-investigation-base-3](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3). The Stage15 dossier contains the frozen source/result archives, the independent audit report and evidence, revised candidate, raw timing rows, regenerated dual-clock summary, correction tests, workflow drafts and proposed append-only ledger delta. The existing SSRN submission of the earlier factorization research is a separate version (abstract identifier 7877178); this manuscript has not been submitted. No merge or update to the canonical ledger is implied. Source distribution rights, authorship and AI-assistance disclosures should be checked by the author before deposit.

# 8. Conclusion

The evidence supports a bounded engineering validation artifact that combines known factorization and sieving techniques with adaptive software execution. The independently audited measurements support specific performance advantages, not universal superiority. The most credible industrial transfer paths involve controlled batch arithmetic, validated catalogs, arithmetic QA and sound prefiltering. A final release remains conditional on human review of provenance and computational evidence, review of the correction overlay and accurate disclosure of remote CI limitations. Strong Goldbach and the universal three-case conjecture remain open; the scoped deletion-stable Type II route remains NO-GO, and whole-executable refinement remains open.

# References

1. R. P. Brent, “An improved Monte Carlo factorization algorithm,” *BIT* 20 (1980), 176--184. [Author's publication](https://maths-people.anu.edu.au/~brent/pd/rpb051i.pdf).
2. M. Hittmeir, “Integer factorization as subset-sum problem,” *Journal of Number Theory* 249 (2023), 93--118. [doi:10.1016/j.jnt.2023.02.010](https://doi.org/10.1016/j.jnt.2023.02.010), [arXiv:2205.10074](https://arxiv.org/abs/2205.10074).
3. NIST, *Recommendation for Key Management: Part 1 -- General*, SP 800-57 Part 1 Rev. 5 (2020), Table 2. [doi:10.6028/NIST.SP.800-57pt1r5](https://doi.org/10.6028/NIST.SP.800-57pt1r5). Cited as historical guidance for scale, not a current compliance determination.
4. Stage14, *Independent external audit report* (Claude, AI auditor, 30 December 2026), supplied report, ledger delta and 66-file evidence manifest in the prepublication dossier. Not a human peer review.
5. Opt12 archived validation results; Stage13 local replay and Stage15 dual-clock reanalysis, accompanying reproducibility dossier, 30 December 2026.

**Draft disclosure:** AI-assisted research, coding, statistical reanalysis and manuscript preparation; an independent AI audit is available. The author has not yet completed the required human review of this draft and the reported evidence. No new theorem, peer-review acceptance or industrial deployment is claimed.
