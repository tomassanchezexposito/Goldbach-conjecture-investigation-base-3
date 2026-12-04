# Research statement — intrinsic origin-3 formulation

**Status: OPEN.** Adopted as the primary working formulation in this review proposal, 3 December 2026. This is an equivalent presentation of the existing inclusive three-case conjecture, not a new conjecture, a change to the set H, or a proof of universal coverage. The prior version is preserved at commit 6d62ba1e31bd73613ef67aa9c58fd45539bc1559 (blob 5f6db91e3ef06ace6bea19a2dc82e0ee7e30b7eb).

## Definitions and statement

All variables denoting numbers or indices below are natural numbers unless specified. The unit 1 is not prime; composite means at least 2 and not prime. Let C(a)=3+2a for a>=0. For every odd prime r, define

\[
u_r=(r^2-3)/2,\qquad
B_r=\{u_r+kr:k\in\mathbb N_0\},\qquad
\mathcal B=\bigcup_{r\ {\rm odd\ prime}}B_r.
\]

For odd x>=3 the coordinate a=(x-3)/2 is unique, but that identity alone is not a compositeness test. Exactly C(a) is composite iff a belongs to \(\mathcal B\), and C(a) is prime iff a does not belong to \(\mathcal B\). Indeed, membership gives C(a)=r(r+2k); conversely a composite odd number has an odd least prime factor r with r^2<=C(a), and the quotient is odd and at least r. The square-start criterion is the odd-only Eratosthenes sieve in affine coordinates.

**Author's inclusive conjecture.** Every even N>=4 admits at least one of:

1. N=p+1 with p prime.
2. N=2p with p prime.
3. N=C(a)+C(b), where 0<=a<b and a,b are outside \(\mathcal B\), and the reflected distances satisfy \(N-2C(a)=2C(b)-N=C(b)-C(a)\) in the integers.

The three cases are not mutually exclusive. In case III the reflected distances follow from the sum and do not impose an independent primality constraint.

## Equivalent residual noncoverage formulation

\[
H=\{N\ge4:N\ {\rm even},\ N-1,\ N/2\ {\rm composite}\}.
\]

The first two cases fail exactly on H, whose least element is 16. For even N>=8 put

\[
s=N/2-3,\quad I_N=\{a\in\mathbb N_0:a<s-a\}
=\{0,\ldots,\lfloor(N-4)/4\rfloor-1\}.
\]

Here the first inequality is interpreted with integer subtraction, or equivalently 2a<s. On this interval b=s-a is nonnegative and C(a)<C(b). Define the exact clipped deletion sets

\[
D_r(N)=\{a\in I_N:a\in B_r\},\quad
F_r(N)=\{a\in I_N:s-a\in B_r\},\quad
C_N=\bigcup_{r\ {\rm odd\ prime},\ r^2\le N-3}(D_r(N)\cup F_r(N)).
\]

The conjecture is equivalent to

\[
\forall N\in H,\quad I_N\setminus C_N\ne\varnothing .
\]

With R(N) the number of unordered distinct genuine prime pairs p<q of sum N, the exact bijection gives \(R(N)=|I_N\setminus C_N|\) for even N>=8. This does not prove positivity. O78.1 is unchanged. The full square-root cutoff above must not be confused with the earlier cube-root cutoff used to classify prime and semiprime endpoints.

## Corrected modular constraints

For t dividing N-1, 2s+5=N-1, hence t divides 2s+5. In particular for t>=2 the congruence s=-2 mod t is impossible. The signed difference between the two raw residue classes satisfies \(2(s-2u_r)=N-2r^2\), so for an odd prime r the raw classes agree iff r divides N. The clipped sets still require a>=u_r and s-a>=u_r respectively; raw compatibility does NOT imply equality of the sets. For N=50 in H, r=5, s=22, u_r=11, I_N={0,...,10}, D_5 is empty and F_5={1,6}. This is a counterexample to equal anchored filters, not to the conjecture. Historical T79 results already record the clipped bounds and signed compatibility.

## Scope relative to strong Goldbach

Strong Goldbach requires a sum of two primes for every even N>=4 (equal primes allowed). It implies the author's inclusive conjecture. Define H1 by the same domain, N-1 prime and N/2 composite. Strong Goldbach is equivalent to the author's conjecture AND distinct prime-pair coverage of H1. No reverse implication from the author's conjecture alone or strict logical independence is proved. The investigation may focus methodologically on H, without ignoring related literature.

## Verification and admission gate

The exact reductions are recorded in REG-LOG-3CASE, REG-LOG-GOLDBACH, T78.1–T78.4, and T79. The new cross-formulation audit passed Lean 4.36.0 / pinned Mathlib at commit 8e10f94b9ea084f09690b8b298d4ee7f817b1b6f, run 47176463181, with 33 historical and 16 bridge declarations audited. See [evaluation addendum](../review/INTRINSIC_FORMULATION_EVALUATION.md). Finite statistics, syntactic reformulation, and exact covering identities do not establish noncoverage for every N. No previous analytic candidate is promoted.

The stage-9000 scientific stop remains in force. Before any new direct attack, check novelty against the ledger, identify a distinct prime-sensitive first missing lemma, and check its actual assumptions against deletion countermodels. Anchored covering, H partition, and reflected prime-prefix constraints are candidate topics for independent evaluation only; prior T79/T80 and the fixed-prefix obstruction must be considered. Do not start a new numbered block merely because the formulation changed. Progressions of difference 3, classes modulo 3, ternary notation and wheel 210 are distinct.
