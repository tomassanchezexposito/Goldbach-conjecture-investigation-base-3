# ResearchReport — anchored boundaries and exact small-factor core

Date: 2026-12-03. Status: exploratory review and machine-verified conditional lemmas; universal conjecture OPEN. No numbered stage or L4 admission; POST9400 remains STOP_AND_ESCALATE.

## Boundary correction

For p=3+2a<q=N-3-2a, D_r requires r|p and p>=r²; F_r requires r|q and q>=r². If r|N, the residue classes coincide but D_r is only a subset of F_r on the half-domain, not necessarily equal. For N=50,r=5, a=0,...,10: D_5 is empty and F_5={1,6}. Distinct prime summands are coprime to N; globally discarding non-coprime candidates is exact, without identifying finite anchored filters.

## Exact compression and separation

Let B=floor(sqrt(N-1)). Each composite complement has at most one prime factor >B, with exponent one; if present its odd cofactor is at least 3 and <=B. Starting at the root 1 or a small prime, follow the unique large successor until a terminal, no successor, or repetition, retaining every small-factor exit. Transfers collect these exits; mark a start if its orbit contains a terminal. Every full path decomposes into such blocks, and transfers expand to full paths. Thus terminal reachability is equivalent on the compressed graph. The generic Lean path theorem is exact; it does not prove existence of a terminal. Small anchor count is at most 1+pi(B); large orbit generation still costs work.

For a two-cycle of distinct primes p,q, N=p+(2u+1)q=q+(2v+1)p yields u=kp,v=kq, hence N>=p+q+2pq. Two large labels cannot form a two-cycle. However N=136 has the reachable large cycle 13->41->19->13 with cofactors 3,5,9 and terminal 5 (complement 131). No universal cycle exclusion is valid.

For two paths of equal length with the same cofactor word, subtraction gives x0-y0=(-1)^k P(xk-yk), P=product of cofactors. For distinct odd small starts, P divides their half-difference, hence 3^k<=P<=(B-1)/2. Different words may merge: at N=172, 1->19->17 (9,9) and 13->53->17 (3,7). Distinct starts converging at the same prime must have distinct signed cofactor products mod N. For any large cycle P=(-1)^k mod N, so P>=N-1 (>=N+1 for even k). The N=136 example attains 135.

## Escape and the two-small-factor restriction

In a terminal-free closed support S containing all seeds let K be its small primes. Every composite supported on S and <=N-1 has a factor in K. If a belongs to S and 1<w<N-1 divides N-a but neither w nor N-w has a factor in K, the hypothesized closure is impossible: w must be prime, belongs to S, and its supposed composite complement would have a factor in K. The generic criterion is Lean verified.

If K={r,s}, r<s, self-factors are excluded. The two small anchors must form a two-cycle: N=r+s+2krs with k>=1. The root N-1 must be divisible by r, not s (else s|r-1), so s=1 mod 2r. If r divides neither k nor 2k+1, the divisor w=2ks+1 of N-s avoids r,s; N-w has residues -2k mod r and r-1 mod s, both nonzero. The escape criterion contradicts closure. Therefore r|k(2k+1), k>=(r-1)/2 and N>=(r-1)rs+r+s. Also s<=2kr+1: otherwise 2kr+1 is smaller than s and B, avoids both factors yet divides N-r, contradiction. This implies N>=2r^3-r^2+2r+1>r^3. These are written corollaries of the certified generic lemmas, not separately formalized statements, and do not exclude every two-small core. Example N=126,r=5,s=11,k=1: w=23 is prime, N-w=103 is prime. No assertion that this is a genuine closure.

## Finite reproducibility

Two distinct traversals sharing an exact smallest-prime-factor sieve compared complete reachable vertex sets and terminal sets on all 6,698 residual even targets up to 20,000. Zero discrepancies and no target without a reachable terminal. Total full vertices 220,745; small anchors 93,728 (roots included); maxima 93 and 31. Large cycles appear in 121 targets; 124 cycles counted per target, lengths 3:54,4:30,5:17,6:6,7:7,8:5,9:1,10:3,11:1. The separate anchored-filter check up to 1,000 covers 34,548 candidate positions, 412 odd-prime-divisor comparisons and 4,585 surviving pairs. This is a regression, not an extension of the previous verification frontier. See [check.py](check.py).

## Verification and next obligation

[Lean source](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/034d231e1557a3df274101041ca4ceef6d9d5f72/formalization/SanchezIntrinsicLatticeAudit.lean), [successful strict CI](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/47179018101), job 144512740514. Lean 4.36.0, Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. All 84 explicit axiom audits matched the source, 18 additions to the 66 baseline; only the allowed standard axioms. The boundary, generic exact path compression, cofactor identities and generic two-step escape statements are machine verified. The special modular corollary above remains a written proof; novelty and independent specialist review are not certified.

Next: prove that every reachable small core including the root exits must have an exterior small-factor transfer or a terminal, using actual prime labels, distinct cofactor words and exact factorization. The sufficient multiseed escape condition and the conjecture remain OPEN; no new decisive global obstruction claimed, no change to O78.1/O75.1/O351.1, no stage 12000 closure. Main, admission policy and merge status unchanged. Prior integral formalization obligations remain pending unless explicitly covered here.
