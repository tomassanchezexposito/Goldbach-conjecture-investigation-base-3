# Hybrid semiprime factorization in JavaScript: integer square roots and a modular sieve (Sánchez v2.0.1)

**Research software by Tomás Sánchez Expósito | 28 December 2026 | Version 2.0.1**

A downloadable, offline browser application for factoring a known semiprime into two prime factors using the symmetry of their doubles, Fermat's difference-of-squares identity, exact integer square roots (BigInt), and a modular wheel of period 420. The input domain is 4 ≤ M < 2^64; search limits may yield inconclusive results. This is a reproducible experimental comparison, not a new general-purpose factoring complexity result.

## Main benchmark result: 92.05× speedup on eight large separated-factor semiprimes

On the eight selected large semiprimes in the 64-bit domain with more separated factors, the hybrid completed the group in **13.930 ms**, versus **1,282.198 ms** for the original additive implementation and **40.711 ms** for the integer-square-root implementation. That is approximately **92.05× faster than the original** and **2.92× faster than the root-only method** on this particular workload. The hybrid reduced candidate checks from 14,590 to 2,102. These are batch medians on the specified hardware and software, not universal speed guarantees or comparisons against state-of-the-art general-purpose factorization.

| Method | Wall time (ms) | CPU time (ms) | Peak process RSS (MiB) | Candidate checks |
|---|---:|---:|---:|---:|
| Original additive | 1282.198 | 1287.329 | 44.46 | 14590 |
| Integer square root | 40.711 | 45.898 | 37.34 | 14590 |
| **Hybrid: root + wheel 420** | **13.930** | **22.200** | 39.66 | **2102** |
| Additive + wheel 420 | 220.070 | 258.387 | 39.80 | 2102 |

Across all 967 distinct non-list semiprime fixtures, the wheel reduced the number of candidate checks by **84.80%** (49,607 → 7,542). The root-only method remained fastest on small and close-factor workloads; summed group medians were 117.09 ms for root-only versus 469.54 ms for hybrid. The hybrid is therefore a practical option for longer searches, not the best method for every input.

## Download and run the semiprime factorization calculator

- [Download corrected HTML v2.0.1](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/raw/main/publications/semiprime-factorization-hybrid-v2.0.1/Factorizacion_Simetrica_Sanchez_v2_0_1.html): save locally, then open in a modern browser. No installation or network connection required.
- [Inspect application source](Factorizacion_Simetrica_Sanchez_v2_0_1.html).
- [Benchmark script](benchmark_sanchez_v201.cjs) and [measured CSV results](Comparativa_Sanchez_v201.csv).
- [Historical benchmark fixtures](Pruebas_Sanchez_v2.csv) and [historical v2.0 HTML](Factorizacion_Simetrica_Sanchez_v2.html), included solely as reproduction dependencies. Use corrected v2.0.1 for actual calculations; v2.0 contains a stale asynchronous file-loading bug.

Example: M = 101909 = 101 × 1009. The midpoint of the doubled prime factors 202 and 2018 is N = 1110; each endpoint is at distance 908. The application accepts M or 2M, supports optional TXT/CSV prime lists, and provides an arithmetic trace. An incomplete list can exclude the correct answer.

## Mathematical method and formal verification in Lean 4

For odd factors p ≤ q, M = pq, m = (p+q)/2 and d = (q−p)/2, we have M + d² = m². With N = 2m, the Sánchez symmetry identity is N−2p = 2q−N = 2d. The hybrid searches permitted midpoint residues for a square difference m²−M and recovers p = m−d, q = m+d. The even factor case is handled separately.

The mathematical model, selected arithmetic invariants and an independent exact result checker have **27 audited theorems** in Lean 4.36.0:
- [Pinned Lean source](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/470a7ab86cced76018ca87ebb819a1a4b6f68db6/formalization/SemiprimeSymmetryV2.lean)
- [Successful CI compilation and axiom audit](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/52251890986)

The JavaScript implementation has finite regression tests; whole-program ECMAScript refinement and formal verification of its Miller–Rabin implementation remain open. The independent Lean checker is not integrated into the HTML. The historical HTML's embedded reference to 22 theorems predates the 27-theorem audit. No proof of the Sánchez Conjecture or strong Goldbach is claimed.

## Frequently asked questions

**How can I factor a semiprime using its product?** Enter the product M, choose a mode and run the calculator. It searches for a compatible difference of squares and checks the recovered factors. A limit status is inconclusive.

**Does modular sieving make Fermat factorization faster?** The measured hybrid improves the separated-factor workloads here, but wheel preparation can dominate shorter workloads. Modular sum sieving has known mathematical antecedents.

**Is this a fast RSA factorization algorithm?** No such claim is made. The experiment is restricted to integers below 2^64 and selected workloads, with finite search limits. It does not establish an advantage over Pollard rho, ECM, the quadratic sieve or number field sieve.

**How can the benchmark be reproduced?** Download all five files in this directory into one folder and run `node benchmark_sanchez_v201.cjs` with Node.js 22 or compatible. It regenerates the JSON detail and summary CSV; observed times vary by machine. The exact original full JSON is not included in this deposit.

## Cite and find this research

Suggested citation: Sánchez Expósito, T. (2026). *Hybrid semiprime factorization in JavaScript: integer square roots and a modular sieve (Sánchez v2.0.1)*. Research software and benchmark, GitHub, 28 December 2026. Cite the repository path and pinned commit when reproducing.

Related literature: Markus Hittmeir (2023), *Integer factorization as subset-sum problem*, Journal of Number Theory, [doi:10.1016/j.jnt.2023.02.010](https://doi.org/10.1016/j.jnt.2023.02.010), [arXiv:2205.10074](https://arxiv.org/abs/2205.10074). The difference-of-squares approach and modular sum sieving are established techniques; this deposit reports an implementation and measured comparisons.

Research terms: semiprime factorization; integer factorization; Fermat factorization; difference of squares; prime factorization calculator; modular sieve; wheel factorization; integer square root; JavaScript BigInt; 64-bit semiprime; Lean 4 formal verification; reproducible benchmark; Sánchez Conjecture; prime symmetry; 3 + 2n.

Spanish discovery terms: factorización de semiprimos, método híbrido de factorización, criba modular, raíz cuadrada entera, simetría de los dobles de los primos, conjetura de Sánchez.

## Publication provenance and audit delta

The five deposited artifacts were verified byte-for-byte against the local originals by matching their Git blob identifiers. The default-branch publication does not merge research branches or change the canonical LEDGER. The historical performance audit follows, preserved as a dated record; its statement of no GitHub modification applies to that earlier benchmarking stage.

### Performance audit delta — Sánchez v2.0.1 — 2026-12-28

**Stage:** L1; experimental comparison, no new mathematical theorem. Existing audit `semiprime_js_refinement_audit_delta.md` supplies the duplicate/novelty gate (classical Fermat factorization and modular sum sieving, Hittmeir 2023) and the existing first missing theorem. This stage does not attempt Goldbach existence; deleting the actual factors from the optional list destroys completeness, as previously noted. No new Goldbach attack or universal speed claim.

## Method and exact validation

The unchanged engine of the corrected HTML is evaluated in a fresh Node VM in an isolated sequential process per group/method. Five measured batches, one warmup, garbage collection before each batch outside the timer; short groups use 20 traversals per batch, normalized to one. The measured wall/CPU times include wheel setup and filtering with a preloaded list, but not file I/O, parsing, browser rendering, or asynchronous UI scheduling. Peak RSS is whole-process high-water memory including runtime, VM, fixture data, list, JIT and GC; it is not incremental algorithm RAM or an estimate of browser requirements. Timing variability and fixed method ordering may affect comparisons. The run is single-threaded at the JavaScript level; no energy measurements. Node v22.16.0 / V8 12.4.254.21-node.26, Linux x64, AMD EPYC 9V74 80-Core Processor.

967 distinct non-list semiprime fixtures (951 historical, 16 new near 64-bit); two 24-case list variants reuse the uneven fixtures. Independent exact trial division checks all 172 distinct fixture primes. Each measured result is checked against the known product and factors. Across four methods and one traversal per workload, 4,060 expected correct factorizations and four expected inconclusive limit statuses; 4,064 scenario-method results. Repeated timing batches are not independent new semiprimes.

| Group | Method | Candidates | Median wall ms | Median CPU ms | Peak RSS MiB | Found / cases |
|---|---|---:|---:|---:|---:|---:|
| small | additive | 5005 | 87.366 | 94.486 | 43.20 | 903/903 |
| small | root | 5005 | 39.064 | 62.781 | 41.22 | 903/903 |
| small | hybrid | 1261 | 412.322 | 429.125 | 46.22 | 903/903 |
| small | additive-wheel | 1261 | 393.360 | 398.824 | 42.99 | 903/903 |
| balanced | additive | 27 | 2.102 | 2.202 | 36.91 | 24/24 |
| balanced | root | 27 | 1.331 | 1.697 | 33.34 | 24/24 |
| balanced | hybrid | 24 | 15.175 | 15.290 | 36.14 | 24/24 |
| balanced | additive-wheel | 24 | 12.063 | 12.177 | 35.83 | 24/24 |
| uneven | additive | 29975 | 377.605 | 380.733 | 43.10 | 24/24 |
| uneven | root | 29975 | 35.035 | 36.433 | 40.24 | 24/24 |
| uneven | hybrid | 4146 | 23.012 | 47.322 | 39.48 | 24/24 |
| uneven | additive-wheel | 4146 | 108.857 | 112.191 | 40.73 | 24/24 |
| near64 | additive | 10 | 3.397 | 4.019 | 35.32 | 8/8 |
| near64 | root | 10 | 0.954 | 1.209 | 34.51 | 8/8 |
| near64 | hybrid | 9 | 5.097 | 5.466 | 36.27 | 8/8 |
| near64 | additive-wheel | 9 | 10.595 | 11.380 | 37.97 | 8/8 |
| far64 | additive | 14590 | 1282.198 | 1287.329 | 44.46 | 8/8 |
| far64 | root | 14590 | 40.711 | 45.898 | 37.34 | 8/8 |
| far64 | hybrid | 2102 | 13.930 | 22.200 | 39.66 | 8/8 |
| far64 | additive-wheel | 2102 | 220.070 | 258.387 | 39.80 | 8/8 |
| list_short | additive | 23993 | 371.627 | 369.714 | 43.06 | 24/24 |
| list_short | root | 23993 | 25.337 | 31.979 | 40.07 | 24/24 |
| list_short | hybrid | 1049 | 13.159 | 16.870 | 36.33 | 24/24 |
| list_short | additive-wheel | 1049 | 18.981 | 21.320 | 36.76 | 24/24 |
| list_large | additive | 23993 | 327.262 | 339.262 | 53.69 | 24/24 |
| list_large | root | 23993 | 63.360 | 66.138 | 44.20 | 24/24 |
| list_large | hybrid | 3252 | 62.382 | 63.729 | 44.66 | 24/24 |
| list_large | additive-wheel | 3252 | 94.778 | 97.160 | 47.81 | 24/24 |
| limit | additive | 1000 | 12.917 | 14.743 | 35.48 | 0/1 |
| limit | root | 1000 | 3.202 | 5.065 | 32.24 | 0/1 |
| limit | hybrid | 1000 | 3.131 | 6.918 | 33.93 | 0/1 |
| limit | additive-wheel | 1000 | 16.854 | 18.609 | 35.52 | 0/1 |

## Findings and stopping rule

**Computational observation:** root wins small and close-factor workloads; hybrid wins the measured separated-factor workloads, although it has setup overhead and CPU-time comparisons for short noisy groups are not robust. The 63-entry complete fixture-specific list helps the hybrid; the 9,592-entry list costs more despite filtering. Four methods reach the 1,000-candidate limit for M=30,000,057; no global negative factorization conclusion follows. The aggregate of per-group medians is not a single measured runtime and the 903-small-case weighting is not a universal workload distribution. The current JS engine recomputes residues on every invocation; no caching/adaptive strategy was introduced or benchmarked.

**First missing theorem unchanged (JS-REFINEMENT-OPEN):** whole-program ECMAScript refinement, exact primality and complete status specification within resource limits; see the prior audit delta. An adaptive crossover policy is a future engineering task, not a proven optimal rule. Do not repeat finite benchmarks as a substitute for refinement or assume speed for arbitrary semiprimes. STOP_AND_ESCALATE maintained. No modification of main or any GitHub branch.

## Reproduction and hashes

Run `node benchmark_sanchez_v201.cjs` alongside the two HTML versions and the historical `Pruebas_Sanchez_v2.csv`. The script reproduces the fixtures and produces the JSON and summary CSV (timing values will differ).

```
f3025d14de119ad581c13ea3d390866546525292208331d8558a0dcb822c91d7  Factorizacion_Simetrica_Sanchez_v2.html
aaaa26953ed766bad97c7b8894aca30b0b01943d72b3f6b4d6ab1dcf87aa7419  Factorizacion_Simetrica_Sanchez_v2_0_1.html
0213da5c56242caadc6f4fb8dfe6b7bdbc02ef0e7941ba418c0ec3ee07bd1f8b  Pruebas_Sanchez_v2.csv
af2400a2e7187512f5c44f1f177c3ebef07034f1a039bf0a3c0ec1dfa62d347d  benchmark_sanchez_v201.cjs
f1bfaed031a92467f665d38e77c02bae19ca499ff55f5c4919074021ca1ce01a  Mediciones_Sanchez_v201.json
b478d854005776b015bbf316af626580ecfe195d084e39fe675c7b0070ece6eb  Comparativa_Sanchez_v201.csv
```
