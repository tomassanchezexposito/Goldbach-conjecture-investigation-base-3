# An Additive Double Sieve for Twin Primes in Origin-3 Coordinates
## Formal Verification, Prime-Double Symmetry and Segmented Computation

**Tomás Sánchez Expósito — independent researcher, Spain — 29 December 2026.**

**Public research record; author-review draft. Human critical review and full overlap review are pending. Not peer reviewed, not submitted to SSRN, no new DOI assigned.** This record summarizes the draft and the existing certified research sources. It is not a proof of the twin-prime conjecture, strong Goldbach, or the Sánchez three-case conjecture.

## Abstract

We specialize the additive sieve on the odd arithmetic progression C(n)=3+2n to twin-prime candidates 6k−1 and 6k+1 (k≥1). Exact square-start exclusion progressions, interval intersections, the finite survivor criterion and prime-double symmetry connect this classical rank sieve to the author's origin-3 formalization and the residual set H. Eighteen named Lean 4 declarations were compiled and audited in a pinned GitHub Actions run. An archived equal-output benchmark compares a segmented rank sieve in C with monolithic and conventional segmented integer-sieve implementations. At K=10^7 the median end-to-end wall times were 66.431 ms and 270.247 ms for the rank sieve and conventional reference, respectively, and their observed peak resident memory was 1.625 MiB and 5.250 MiB. These are measurements of particular implementations, not a general speed guarantee or complexity breakthrough. The C program is not formally verified. Classical antecedents are explicitly acknowledged.

## Exact mathematical scope

For k≥1, p=6k−1=C(3k−2), q=6k+1=C(3k−1), N=12k. Then q−p=N−2p=2q−N=2, and pq=36k²−1. These identities do not imply primality. The exceptional twin pair (3,5) has sum 8.

For a prime r≥5, write s=2 if r≡5 (mod 6), and s=4 otherwise. Define A_minus=(r(r+s)+1)/6 and A_plus=(r²−1)/6. The exclusion sets are A_minus+r*t and A_plus+r*t for integers t≥0. Membership is equivalent to r²≤p and r|p, or r²≤q and r|q, respectively. Proof: write the divisible candidate as rv; v≥r and v≡−r or r modulo 6, respectively. The least compatible cofactors are r+s and r, followed by steps of six. Every composite endpoint has a prime divisor at most its square root, so avoiding the exclusions for all primes r≤sqrt(6K+1) is equivalent to simultaneous primality for 1≤k≤K. This is a finite decision criterion.

The two exclusions for a single prime are disjoint. Distinct-prime intersections are computed by CRT and clipped at the maximum anchor. Inclusion-exclusion counts the complement exactly. A fixed pure modular wheel W=product r has product(r−2) admissible classes and density product(1−2/r); square-start exclusions have a periodic tail. The fixed-wheel error does not provide a uniform lower bound at a growing square-root cutoff.

For N=12k, N/2=6k is composite; membership in H is equivalent to non-primality of 12k−1. A twin pair supplies a distinct-prime representation of N. The asymptotic prediction T(K)~12 C2 K/log²(6K) is conditional on Hardy–Littlewood. Classical sieve upper bounds give T(K)=O(K/log²K). The three forms 6k−1, 6k+1, 12k−1 have three distinct forbidden residues for each prime r≥5 and none modulo 2 or 3. The classical upper bound O(K/log³K) for simultaneous primality of the three forms, together with the twin-prime asymptotic **if assumed**, implies that the proportion of twin sums lying in H tends to one. This is not a statement that all H is covered.

## Machine-checked evidence

- Lean 4.36.0, compiler commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9.
- Mathlib revision fc4f59e577feb1a4956671bc04ac18aaaf8cd842.
- [Pinned successful GitHub Actions run 52466606993](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/52466606993), commit [71a3dc2909ae8522e7e4d5d19672eb07212e2e09](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/commit/71a3dc2909ae8522e7e4d5d19672eb07212e2e09).
- [TwinOrigin3.lean](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/71a3dc2909ae8522e7e4d5d19672eb07212e2e09/formalization/TwinOrigin3.lean): seven declarations; [TwinOrigin3Audit.lean](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/71a3dc2909ae8522e7e4d5d19672eb07212e2e09/formalization/TwinOrigin3Audit.lean): eleven declarations.
- [Named axiom audit](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/71a3dc2909ae8522e7e4d5d19672eb07212e2e09/scripts/audit_twin_axioms.py) and [pinned CI configuration](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/71a3dc2909ae8522e7e4d5d19672eb07212e2e09/.github/workflows/twin-origin3-audit.yml).
- Allowed axioms only: propext, Classical.choice, Quot.sound. Warnings as errors; no sorryAx. The run certifies the named declarations, not the C implementation, general asymptotics, or universal existence.

## Computational evidence (archived observations)

| K | Twin ranks | Twin sums in H |
|---:|---:|---:|
| 100 | 26 | 16 |
| 1000 | 142 | 99 |
| 10000 | 810 | 646 |
| 100000 | 5330 | 4422 |
| 1000000 | 37915 | 32476 |
| 10000000 | 280557 | 245500 |
| 100000000 | 2166300 | 1928365 |

The 10^8 correctness experiment is separate from the benchmark; the new 10^8 timing study did not complete. The [benchmark CSV](benchmark.csv) records the archived 10^5–10^7 comparisons, with five independent measured runs after warm-up, equal binary output including H classification, and end-to-end wall time. At 10^7 the measured rank sieve was 4.07× faster than the conventional segmented reference, and its peak RSS was 3.23× lower. These ratios are environment- and implementation-specific; no claim of optimality is made. Full code distribution and raw evidence are deferred pending rights clearance; this public record alone is not a standalone reproduction package for the C benchmark.

## Prior art, related research and limitations

- H. J. Weber, *Twin Prime Sieve* (2012), [arXiv:1203.5240](https://arxiv.org/abs/1203.5240). The rank/non-rank construction, two forbidden residue classes and Legendre-type counting are prior art. No claim is made that square-start sieving itself is new. We do not adopt any purported resolution of the parity problem.
- Tomás Sánchez, *An Additive Sieve on an Arithmetic Progression for Prime Number Generation: Formal Verification in Lean 4*, [SSRN 5705571](https://ssrn.com/abstract=5705571).
- Tomás Sánchez, *Compressed Residue Sieve for Twin-Prime Candidate Verification: Formal Verification in Lean 4*, [SSRN 7489199](https://ssrn.com/abstract=7489199). Related earlier work on a shifted candidate pair and a complete prime-batch hypothesis. The full overlap review remains pending.
- Terence Tao, [Some sieve theory](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/), for classical sieve bounds and limitations.
- The first missing universal existence theorem is unchanged: for every K there exists k>K with both 6k±1 prime. The canonical ledger's O78.1 and strong Goldbach remain OPEN; G75.0 is a scoped no-go, not a theorem of impossibility. No new direct attack is undertaken.

## AI use and review status

ChatGPT assisted substantially with mathematical exploration, code, experiments, formalization, literature discovery and manuscript drafting; an independent AI session using Claude supplied a technical audit. The author has not yet completed human critical review. AI audit is not human peer review. This public record is provisional and may require correction. No software licence or manuscript reuse licence is granted by implication.

## Citation and discoverability

Suggested citation (research record, not journal article): Tomás Sánchez Expósito (2026), *An Additive Double Sieve for Twin Primes in Origin-3 Coordinates: Formal Verification, Prime-Double Symmetry and Segmented Computation*, GitHub research record, 29 December 2026.

Keywords: twin primes, twin-prime sieve, origin-3 coordinates, 3+2n, additive sieve, square-start sieve, segmented sieve, Eratosthenes, Lean 4, Mathlib, formal verification, prime pairs, prime-double symmetry, Goldbach conjecture, Sánchez conjecture, residual set H, computational number theory.

MSC 2020 (suggested): 11A41, 11N05, 11N35, 68V15.

**Resumen en español:** registro provisional de una criba aditiva doble de primos gemelos, con verificación formal de 18 teoremas en Lean 4 y evaluación de una implementación segmentada. No demuestra la infinitud de los gemelos ni Goldbach; revisión humana pendiente.
