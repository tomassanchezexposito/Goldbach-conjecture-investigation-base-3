---
title: "Exact Reflected Sieving and Formal Verification of a Three-Case Goldbach Formulation"
author: "Tomás Sánchez Expósito"
date: "2 December 2026 · Paper I · Reviewer copy r1"
geometry: margin=27mm
papersize: a4
fontsize: 11pt
lang: en-GB
---

**Affiliation:** Independent researcher

**Status:** Review draft, not submitted. Neither strong Goldbach nor the three-case conjecture is proved. This paper separates the exact, formal and computational results from the analytical programme (Paper II). The immutable v1.3.1 review copy remains available.

## Abstract

We present an inclusive three-case formulation of the Goldbach problem, a reflected square-start sieve on odd coordinates, exact cardinality and intersection identities, a partition by least eliminating prime, and elementary obstructions to bounded summands. A cube-root cutoff separates prime and semiprime endpoint pairs, leading to a signed sufficient criterion and an exact fixed-target cutoff-loss identity. The accompanying source archive contains 245 distinct explicit Lean axiom audits (244 theorems and one definition), verified in pinned CI, and independently reproduced finite computations using direct enumeration, packed integer convolution and number-theoretic transforms. The formal scope is elementary and does not include prime distribution or the circle method. No universal existence or priority claim is made.

**Keywords:** additive prime sieve; reflected prime pairs; exact computation; Lean 4; Goldbach problem. **MSC 2020:** 11P32, 11N35, 11Y11.

**AI disclosure.** ChatGPT and Codex substantially assisted with exploration, proof drafting, implementation and editorial consolidation. Two external AI-assisted reviews are recorded; neither constitutes human peer review.

# 1. Statement and scope

Write $\mathbb P$ for the ordinary primes and $\mathcal E=\{N\in\mathbb N:N\geq4,\ 2\mid N\}$. The author's proposed name, *Sánchez Conjecture*, is used here as a descriptive name for the following inclusive statement, not as a claim of established nomenclature or priority in the literature. For $N\in\mathcal E$, define

$$\begin{aligned}
A&=\{N\in\mathcal E:N=p+1,\ p\in\mathbb P\},\\
B&=\{N\in\mathcal E:N=2p,\ p\in\mathbb P\},\\
C&=\{N\in\mathcal E:N=p+q,\ p,q\in\mathbb P,\ p<q,\\
&\hspace{35mm}N-2p=2q-N\}.
\end{aligned}$$

**Conjecture (Sánchez).** $\mathcal E=A\cup B\cup C$.

The alternatives may overlap. The domain excludes 2, which is not covered with conventional primality. For ordered distinct endpoints, $p+q=N$ implies $2p<N<2q$ and $N-2p=2q-N=q-p$. Conversely the equidistance equality implies the sum equality over the integers. Thus the reflection is a coordinate identity, not an additional restriction on primality.

Define

$$H=\{N\in\mathcal E:N-1\ \text{and}\ N/2\ \text{are composite}\},\qquad
R(N)=\#\{p<q:\ p,q\in\mathbb P,\ p+q=N\}.$$

**Proposition 1 (exact logical reduction).** The conjecture holds if and only if $R(N)>0$ for every $N\in H$.

*Proof.* The first two cases are equivalent to primality of the predecessor and midpoint, respectively. On the given domain nonprimality of either integer is equivalent to compositeness. Outside $H$, one of the first two cases holds. On $H$, only the third case remains. This proves both implications. $\square$

The strong Goldbach conjecture asserts coverage by $B\cup C$, and implies this three-case conjecture. The converse requires in addition distinct-prime coverage on $H_1=\{N\in\mathcal E:N-1\in\mathbb P,\ N/2\text{ composite}\}$. No proof of that additional implication is asserted. The research target in this paper is solely $H\subseteq C$. The earlier working paper v1.2 [1] records the Type I reduction and the scoped Type II obstruction; the analytical programme is treated separately in Paper II.

# 2. Exact reflected sieve

Let $N\geq8$ be even, $s=N/2-3$, and $c(a)=3+2a$. The least element of $H$ is 16: the even targets 4, 6, 8, 10, 12 and 14 each have a prime predecessor or midpoint, while 15 and 8 are composite. Hence this domain includes every element of $H$. Distinct odd endpoint pairs correspond bijectively to

$$I_N=\{a\in\mathbb Z_{\geq0}:a<s-a\},\qquad (p,q)=(c(a),c(s-a)).$$

For an odd prime $r$, put $u_r=(r^2-3)/2$ and $B_r=\{u_r+kr:k\in\mathbb Z_{\geq0}\}$. Then $a\in B_r$ exactly when $r^2\leq c(a)$ and $r\mid c(a)$. Every odd composite has a prime factor not exceeding its square root, so a coordinate survives all such filters precisely when its value is prime. Small prime endpoints are not removed by their own filters.

**Proposition 2 (cardinality identity).** With

$$D_r=I_N\cap B_r,\qquad F_r=\{a\in I_N:s-a\in B_r\},$$

$$R(N)=\left|I_N\setminus\bigcup_{\substack{r\ \mathrm{odd\ prime}\\r^2\leq N-3}}(D_r\cup F_r)\right|,\qquad |I_N|=\left\lfloor\frac{N-4}{4}\right\rfloor.$$

*Proof.* Each pair corresponds to one index; both endpoints survive if and only if both are prime. Both are at most $N-3$. The interval count follows from $2a<s$. $\square$

The underlying sieve is classical Eratosthenes in affine coordinates; the initial value 3 does not refer to ternary notation or a progression of difference 3. The wheel modulo 210 models local congruences, not primality.

**Intersection and partition (Stage 79).** A direct filter is a clipped arithmetic progression; a reflected filter is a clipped progression with the opposite residue. Intersections of distinct-prime filters are counted by the Chinese remainder theorem in the actual finite interval. A same-prime mixed intersection is nonempty exactly when $r\mid N$ and $2r^2<N$: both endpoints must be multiples of $r$ at least $r^2$, and the minimal distinct construction uses $p=r^2$ and $q=N-r^2$. Let $\mathcal P_N=\{r\in\mathbb P:r>2,\ r^2\leq N-3\}$. Assign each removed index to its least eliminating prime in $\mathcal P_N$, giving disjoint classes $K_r$ and the exact identity

$$R(N)+\sum_{r\in\mathcal P_N}|K_r|=|I_N|.$$

These are exact counts, not lower bounds of positive size. In particular, if $S_j$ denotes the sum of cardinalities of all $j$-fold intersections of the filter unions $D_r\cup F_r$ indexed by distinct primes in $\mathcal P_N$, Bonferroni gives $|I_N|-S_1\leq R(N)\leq |I_N|-S_1+S_2$. At $N=88$, the values are $|I_N|=21,S_1=23,S_2=7,R=4$; the right-hand expression is 5, so it cannot be used as a lower bound.

# 3. Exceptional sets and bounded summands

Let $E_S(X)$ be the set of uncovered even targets through $X$; let $E_G(X)$ be the corresponding strong-Goldbach exceptional set. Then $E_S(X)=\{N\in H:N\leq X,R(N)=0\}\subseteq E_G(X)$. Hence every established upper bound on $|E_G(X)|$ transfers to $|E_S(X)|$. For example, Pintz's $X^{0.72}$ bound for sufficiently large $X$ [2] has an ineffective threshold; it does not prove that the set is empty. Zhao's revised preprint [7] reports the stronger ineffective bound $O(X^{7/10})$; we cite it as a preprint, not as a claim about the latest best bound or its referee status. Neither bound controls the larger set of nonpositive signed balances. The published finite verification of strong Goldbach through $4\cdot10^{18}$ [3] implies coverage by the three cases throughout that range. This is a cited external computation, not a new verification or a bound on $\Delta$.

**Proposition 3 (explicit square obstruction).** For every integer $B\geq0$ and $k\geq2$, set $a=kB!$ and $N=(2a)^2$. Then $N\in H$, $N>k$, and for every integer $2\leq p\leq B$, $2p<N$ and $N-p$ is composite.

*Proof.* Since $a\geq2$, the factorizations $N-1=(2a-1)(2a+1)$ and $N/2=2a^2$ prove residual membership. Each $p$ in the given interval divides $a$ and $N$; hence it divides $N-p$. As $p\leq a$ and $N\geq4a$, it is a proper divisor of $N-p$. Taking $k$ arbitrarily large proves unboundedness. $\square$

Consequently no fixed finite collection of prime summands suffices on $H$. This is an obstruction to bounded-search strategies, not to the conjecture. More generally, fix an even wheel $W$ and any even residue $b$ modulo $W$. Choose distinct odd auxiliary primes $r,t,t_p$ coprime to $W$, for a fixed finite set $P$ of odd primes. The simultaneous congruences $N\equiv b\pmod W$, $N\equiv0\pmod r$, $N\equiv1\pmod t$, $N\equiv p\pmod{t_p}$ for $p\in P$ are solvable. Sufficiently large members of the resulting progression have composite predecessor, midpoint and all selected complements. Thus $H$ meets every even class of each fixed wheel in arbitrarily large integers. Neither construction prevents representations with larger primes.

# 4. Cube-root cutoff and the signed criterion

Put $z=\lfloor(N-3)^{1/3}\rfloor$ and let $T_N$ be the set of distinct odd pairs surviving only filters with odd primes $r\leq z$. A composite surviving endpoint has no prime divisor at most $z$ (its least divisor satisfies the square-start condition). Three prime factors, counted with multiplicity, would then have product greater than $N-3$. Every survivor is therefore prime or a semiprime, the latter including prime squares. Denote the four classes, ordered by endpoint size, by $PP,PS,SP,SS$, using the same letters for their cardinalities.

$$\begin{aligned}
R&=PP,\quad V=PP+PS+SP+SS,\\
U&=2PP+PS+SP,\quad \Delta=U-V=PP-SS.
\end{aligned}$$

With the Liouville function $\lambda(n)=(-1)^{\Omega(n)}$,

$$\Delta(N)=-\frac12\sum_{(p,q)\in T_N}(\lambda(p)+\lambda(q)),\qquad R(N)=\Delta(N)+SS(N).$$

**Corollary 4 (sufficient majority criterion).** If $\Delta(N)>0$ for every $N\in H$, then the Sánchez Conjecture holds. The implication is one-way: a positive number of prime pairs need not outnumber semiprime pairs. This signed expression uses genuine factor parity; introducing it does not itself break the parity barrier [4].

**Fixed-target cutoff identity (K187.1).** For even $N$ and integer $k\geq1$, let $S_k(N)$ consist of distinct unordered odd semiprime pairs summing to $N$ with both least prime factors greater than $k$. Writing $P^-(n)$ for the least prime factor,
$$S_{k-1}(N)\setminus S_k(N)=\{(x,y)\in S_{k-1}(N):\min(P^-(x),P^-(y))=k\}.$$
Indeed both integer least factors exceed $k-1$ exactly when both are at least $k$; failure of the strict inequality at $k$ is then equality of at least one factor. No loss occurs at composite $k$. This identity compares cutoffs at fixed $N$, not distinct targets at a cubic transition. The Boolean component and finite pair sets received independent tool checks.

# 5. Formal verification and exact algorithms

The archived cumulative CI run [46751259174](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46751259174), job 143014700781, on the pinned Stage 190 revision, compiled 16 historical and three supplementary Lean modules with Lean 4.36.0 and Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. Its checker reported 245 distinct explicit audit targets, 244 theorems and one definition (CompositeNat), with permitted axioms propext, Classical.choice and Quot.sound. The 99 audits in v1.3.1 refer to its original narrower scope [5]. The external reviewer inspected all 19 modules but did not rebuild Lean locally. No analytic distribution theorem is certified.

For binary endpoint indicator coefficients $a_i$, write $A(z)=\sum_i a_i z^i$. At $s=N/2-3$, the coefficient of $A^2$ counts ordered pairs; subtract the diagonal indicator at $s/2$ if $s$ is even, then divide by two. This yields distinct unordered pairs exactly. For a smaller support $B=A-D$, $A^2-B^2=D(A+B)$, so only removed indices contribute to the coefficient update. Radix packing is exact when the base exceeds the largest coefficient. An NTT square is exact with zero-padding to length at least $2L-1$ for an indicator of length $L$, supported transform length dividing the modulus minus one, and modulus exceeding $L$. The archived implementation uses prime 998244353, primitive root 3, length at most $2^{23}$; products fit signed 64-bit arithmetic. These are arithmetic identities, not performance or existence guarantees.

| Finite test | Verified scope | Result |
|:--|:--|:--|
| Stage 134 | 52,500 selected even targets | Four exact methods agree per row |
| Stage 168 | 10,000 even targets in (200000,220000] | Independent C++ and Python NTT agree per row |
| Stage 178 | 370 selected cubic-transition targets | 740 adjacent loss counts agree |
| Stage 188 | 36 selected targets | 144 complete pair sets agree; 72 set differences checked |

Stage 168 has 7,598 residual targets, 12,727,182 PP and 3,197,630 SS memberships, no nonpositive balances and minimum signed balance 736. Stage 188 reports 39,072 memberships across the tested sets, not unique pairs globally. Its selected range 28–389022 is not contiguous. The second external AI-assisted audit reports exact finite reproduction, including previously unrun incremental and benchmark scripts. Timing depends on hardware; no general speed crossover is claimed.

Reproduction: consult the pinned [source snapshot](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/tree/c54fbadac297abb756f2030cebdf8df8bbe2359d), the stage reports and the cumulative workflow. Compile results/stages161-170/direct.cpp with g++ -std=c++17 -O3 -Wall -Wextra -Werror and redirect its output to results/stages161-170/direct.csv; run its verify.py with the archived dependencies. Run results/stages181-190/verify.py for the set-level checks (its C++ reference compiles in a temporary directory). Use the pinned Mathlib environment for the historical formal checker. The separate complete SHA-256 manifest adds the previously omitted AuditStage77.lean without changing the historical SHA256SUMS used by past workflows.

# 6. Remaining obligation and limitations

The exact open obligation O78.1 is $R(N)>0$ for every $N\in H$, equivalently the nonemptiness of the exact reflected sieve. The stronger sufficient target is $\Delta(N)>0$ throughout $H$. Neither averaged positivity nor any finite computation proves this. In an enlarged model one can remove 11 and 13 from prime support, leaving all asymptotic prime-distribution and averaged estimates unchanged but eliminating both prime pairs of $N=16\in H$. This is a countermodel to an inference from such deletion-stable data, not a counterexample for the genuine primes or an impossibility theorem for all methods. The target-dependent matching deletion in Stages 70–71 [1,6,8] strengthens this obstruction: for fixed smooth nonnegative weight $w$ supported in $(0,1)$, uniformly for residual $N\in[X/2,X]$, one can erase the target coefficient of a modified prime-supported polynomial with deleted weighted mass $O_w(X\log\log X/\log X)=o(X)$, retaining first-order fixed-modulus distribution and not increasing full fourth-moment energy. The supports may depend on $X$ and $N$; this obstructs a uniform eventual inference from these deletion-stable premises in the enlarged model, not an assertion about a single infinite modified support with infinitely many failures. Exact primality and the certified full sieve are not preserved by that deletion. The inherited Type II obligation O75.1 and scoped closure G75.0 remain as recorded in [1,6].

A genuinely independent, parity-sensitive pointwise estimate, for example $\Delta(N)\geq\varepsilon F(N)N/\log^2N$ on all sufficiently large $N\in H$ with $\varepsilon>0$, plus an effective threshold and finite bridge, would suffice. This is not established. We do not infer a pointwise estimate from a mean, an admissible residue, or a computation. The present contribution is an explicit formulation and a reproducible formal and computational framework. The universal conjecture remains open.

# References and reproducibility

[1] T. Sánchez Expósito, *Reflected prime pairs on 3 + 2a: exact sieving, a three-case conjecture and a Type II obstruction*, working paper v1.2, 22 November 2026. [Archived manuscript and supplement](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/tree/main/publications/2026-11-23-ssrn-v1.2). SSRN posting status is not asserted here.

[2] J. Pintz, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084v2 (2018). <https://arxiv.org/abs/1804.09084>.

[3] T. Oliveira e Silva, S. Herzog and S. Pardi, *Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18*, Mathematics of Computation **83** (2014), 2033–2060. [DOI: 10.1090/S0025-5718-2013-02787-1](https://doi.org/10.1090/S0025-5718-2013-02787-1).

[4] T. Tao, *A general parity problem obstruction* (2014). <https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/>.

[5] GitHub Actions, [Lean verification, Stages 77–81, run 46629315628](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46629315628), 1 December 2026, certified source commit `bdcb82691fe89f5615ff3648035534ac52d12ba9`.

[6] T. Sánchez Expósito, [public research repository](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3), including canonical LEDGER, pinned formal sources, research deltas and verification scripts. The immutable review copy is under `publications/2026-12-01-sanchez-v1.3.1/` (the v1.3 archive is retained).

[7] G. Zhao, *The exceptional set of Goldbach problem and Linnik's constant*, arXiv:2511.05631v2 (revised 2026), preprint. <https://arxiv.org/abs/2511.05631v2>.

[8] T. Sánchez Expósito, historical Stage 70 and 71 reports, [Stage 70](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/d9e0ac05247f2f220423c444d30561645c747c4c/results/stage70/final_report.md), [Stage 71](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/blob/d9e0ac05247f2f220423c444d30561645c747c4c/results/stage71/final_report.md). Internal deductions and explicitly scoped modified-support countermodels.
