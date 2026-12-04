# Stages 91–93 — Coprime survivors and the limit of common-factor elimination

## Gate
L0–L2 only. The canonical LEDGER and certified Stages 79, 87–90 were reviewed. O78.1 and O75.1 are unchanged; G75.0 is a scoped closure. Do not reopen the direct existence line. Coprimality of distinct primes and prime divisibility are classical. The specific missing formalization is preservation of PP under the coprime filter and the exact increase of the signed balance. Background: Mathlib Nat.coprime_primes, Nat.Prime.dvd_mul, and T. Tao's parity obstruction (2014), https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/ . No exhaustive novelty claim.

## 91. Coprime filter
For even N>=8, let z=floor(cuberoot(N-3)). Keep only late pairs (p,q) with gcd(p,q)=1. Since gcd(p,q)=gcd(p,N)=gcd(q,N) and distinct primes are coprime, PP is preserved exactly. Write SS_c for coprime SS and SS_g for noncoprime SS. The corrected balance Delta_c=PP-SS_c=Delta+SS_g is never smaller than Delta. It is sufficient, not necessary, for coverage that Delta_c>0. The proposed Lean module checks these finite identities and supporting divisor statements using genuine primality.

## 92. Structure and size of the gain
If a late pair has a common prime divisor r, then r divides N. The larger endpoint is composite since r divides the smaller endpoint and hence r<q. The least prime factor t of that composite satisfies t<=r and t^2<=q, so t>z by square-start survival. Thus r>z. If both endpoints are semiprime, p=ru and q=rv with u,v prime, z<u<v. The common prime is unique, since two distinct semiprimes cannot have two distinct common prime divisors (they would be equal). The gcd cannot contain r squared either, since then both endpoints would equal r squared. Conversely any such distinct prime pair of N/r, with r an odd prime divisor of N and r>z, lifts to a shared-factor late SS pair. Thus SS_g(N)=sum over odd prime divisors r>z of R_{>z}(N/r), where R_{>z}(m) counts distinct primes z<u<v, u+v=m. For N>=8 any such primes are odd (if one were 2, the other would be even and equal to 2). There are at most two eligible r: three distinct odd primes >z would have product >=(z+1)^3>N-3>=N/2, but their product divides N/2. For each r there are at most floor((N/r-1)/2) possible u. Hence SS_g(N)<=N/(z+1)=O(N^(2/3)), uniformly. This count and asymptotic argument is elementary analytical work pending separate universal review, not among the proposed Lean statements.

## 93. Stop gate
The gain is o(N/log^2 N). It does not supply a positive lower bound for PP-SS_c, or a mechanism to rule out R=0. Residual N=116 has N-1=5*23 and N/2=2*29, z=4, and a coprime surviving SS pair 25+91=116 (5^2 and 7*13). Thus H does not eliminate all coprime SS. N=116 is covered (3+113); this is a counterexample to automatic elimination, not to the conjecture. The proposed uniform lower margin remains unproved. The coprime reduction is safe but cannot defeat the deletion-stable coarse-model obstruction merely by counting local factors. Stop the direct line; record the next five stages as a bounded certification/tooling/review plan, not an automatic new existence attack.

## Evidence
Independent trial factorization on the previously used interval 8..10000: 3,211 residual targets, PP=284299, SS=37636, shared SS=6948, improvement in 1311 targets, shared PS=954. Direct gcd classification and divisor-quotient enumeration agree at every residual target. Exact integer bound checked; no range extension. Successful clean CI [run 46695826412](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46695826412), 2026-12-01, job 142815420433, immutable source commit 067fabbdb88bafea0e4f9434f2d89130c5d8224f. Ten new theorem audits passed, 167 total explicit audits (166 theorem audits and one definition); only propext, Classical.choice and Quot.sound. All nine earlier source hashes matched. New source SHA-256: 23c32a8da307ed5813d10644095009bf5150527aa826be70fb52b20b5dd8d587. This does not certify the full quotient counting identity or its asymptotic bound, which are separate mathematical deductions. Main and SSRN unchanged. No human peer review.


The archived trial-division verifier and log match their locally executed Git blob identifiers and SHA-256 values: verify_coprime.py 252bac99af869c8cd720880b85422d68e4171576cbea6cec6f0dbbddadfe24a2; Verification.log 18e0dfb4d5a7ac988a37ddcbeb1fb9a87a269f8c8ccd8636053e1a01a6148497. An independent SymPy prime enumeration and smallest-factor sieve reproduced H=3211, PP=284299, SS=37636, shared SS=6948, shared PS=954 and improved targets=1311. These bounded checks are not a universal proof.

The bound also implies an aggregate correction O(X^(5/3)) on dyadic residual targets, smaller than X^2/log^2 X. It does not change the leading mean term of K85.1 if that derivation is accepted.

Selected original CI output:
```text
2026-12-01T16:51:53.8537989Z 'ThreeCaseCoprimeBalance.shared_prime_divides_target' depends on axioms: [propext]
2026-12-01T16:51:53.8538741Z 'ThreeCaseCoprimeBalance.semiprime_prime_divisor' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T16:51:53.8539608Z 'ThreeCaseCoprimeBalance.late_composite_divisor_large' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T16:51:53.8540335Z 'ThreeCaseCoprimeBalance.shared_late_factor_large' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T16:51:53.8541037Z 'ThreeCaseCoprimeBalance.shared_semiprime_factorization' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T16:51:53.8541746Z 'ThreeCaseCoprimeBalance.pp_coprime_filter' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T16:51:53.8542328Z 'ThreeCaseCoprimeBalance.ss_split' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T16:51:53.8542914Z 'ThreeCaseCoprimeBalance.coprime_balance_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T16:51:53.8543547Z 'ThreeCaseCoprimeBalance.coprime_balance_improves' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T16:51:53.8544175Z 'ThreeCaseCoprimeBalance.coprime_balance_sufficient' depends on axioms: [propext, Classical.choice, Quot.sound]
2026-12-01T16:51:54.0255531Z ThreeCaseCoprimeBalance: 10 audits PASS
2026-12-01T16:51:54.0255872Z PASS: 167 audits; only Classical.choice, Quot.sound, propext permitted.
2026-12-01T16:51:54.0346814Z 23c32a8da307ed5813d10644095009bf5150527aa826be70fb52b20b5dd8d587  ThreeCaseCoprimeBalance.lean
2026-12-01T16:51:54.0348149Z PASS: clean compilation, 167 explicit axiom audits, source integrity verified.
```
