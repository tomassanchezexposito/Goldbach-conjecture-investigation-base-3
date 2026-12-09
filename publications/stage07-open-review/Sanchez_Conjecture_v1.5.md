---
title: "The Sánchez Conjecture: Exact Reflected Sieving, Formal Verification and the Prime–Semiprime Balance"
author: "Tomás Sánchez Expósito"
date: "9 December 2026 · Working paper v1.5 (Stage 07.4 open-review edition)"
geometry: margin=27mm
fontsize: 11pt
lang: en-GB
---

**Affiliation:** Independent researcher

**Status:** Research preprint. The universal Sánchez Conjecture is open. No proof of strong Goldbach is claimed. This revision consolidates the work through Stage 86 and responds to an external AI audit; the earlier v1.2 and v1.3 records are preserved. No human peer review is asserted.

## Abstract

The Sánchez Conjecture asserts that every even integer $N\geq4$ is either a prime plus one, twice a prime, or the sum of two distinct primes whose doubles are equidistant from $N$. The unit is not a prime, and the equidistance condition is an identity once the sum holds. We reduce the inclusive three-case statement to distinct-prime coverage of the residual set where both $N-1$ and $N/2$ are composite. We give an exact reflected square-start sieve in the coordinates $3+2a$, an intersection and least-prime partition, and an elementary square construction excluding any bounded collection of summands at arbitrarily large residual targets. Five Lean 4 modules and an additional audit module were independently rebuilt in GitHub Actions, with 99 explicit axiom audits (98 theorems and one definition). A cube-root cutoff separates prime and semiprime endpoint pairs. The signed difference $\Delta=PP-SS$ gives a sufficient positivity criterion. We refute an unnormalised uniform upper bound and derive a normalised sieve bound. Using classical prime distribution in fixed progressions, we derive a positive dyadic mean of $\Delta$ on the residual set; combining its semiprime component with the classical almost-all binary-prime estimate gives a lower asymptotic proportion $1-(\log2)^2$ of residual targets with positive signed balance. These analytic deductions await independent human review and are not among the Lean-certified statements. None establishes positivity at every residual target. Exact computations are reported with their finite scopes.

**Keywords:** Sánchez Conjecture; additive prime sieve; reflected prime pairs; semiprimes; Liouville function; singular series; parity barrier; Lean 4.

**MSC 2020:** 11P32, 11N35, 11N36, 11Y11.

**AI disclosure.** OpenAI ChatGPT and Codex, including agents used through CoCalc, substantially assisted with literature comparison, mathematical exploration and derivation, implementation, checking, formalisation, and manuscript drafting. The formal certificates cover only the stated Lean declarations. The analytical arguments are released for independent scrutiny; an external AI review in December 2026 and a response audit do not constitute human peer review; neither AI assistance, successful compilation of reductions, nor finite computation constitutes peer review or a proof of universal coverage.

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

The strong Goldbach conjecture asserts coverage by $B\cup C$, and implies this three-case conjecture. The converse requires in addition distinct-prime coverage on $H_1=\{N\in\mathcal E:N-1\in\mathbb P,\ N/2\text{ composite}\}$. No proof of that additional implication is asserted. The research target in this paper is solely $H\subseteq C$. The earlier working paper v1.2 [1] contains the Type I reduction and the scoped Type II obstruction; those analytic derivations remain subject to independent review.

# 2. Exact reflected sieve

Let $N\geq8$ be even, $s=N/2-3$, and $c(a)=3+2a$. Distinct odd endpoint pairs correspond bijectively to

$$I_N=\{a\in\mathbb Z_{\geq0}:a<s-a\},\qquad (p,q)=(c(a),c(s-a)).$$

For an odd prime $r$, put $u_r=(r^2-3)/2$ and $B_r=\{u_r+kr:k\in\mathbb Z_{\geq0}\}$. Then $a\in B_r$ exactly when $r^2\leq c(a)$ and $r\mid c(a)$. Every odd composite has a prime factor not exceeding its square root, so a coordinate survives all such filters precisely when its value is prime. Small prime endpoints are not removed by their own filters.

**Proposition 2 (cardinality identity).** With

$$D_r=I_N\cap B_r,\qquad F_r=\{a\in I_N:s-a\in B_r\},$$

$$R(N)=\left|I_N\setminus\bigcup_{\substack{r\ \mathrm{odd\ prime}\\r^2\leq N-3}}(D_r\cup F_r)\right|,\qquad |I_N|=\left\lfloor\frac{N-4}{4}\right\rfloor.$$

*Proof.* Each pair corresponds to one index; both endpoints survive if and only if both are prime. Both are at most $N-3$. The interval count follows from $2a<s$. $\square$

The underlying sieve is classical Eratosthenes in affine coordinates; the initial value 3 does not refer to ternary notation or a progression of difference 3. The wheel modulo 210 models local congruences, not primality.

**Intersection and partition (Stage 79).** A direct filter is a clipped arithmetic progression; a reflected filter is a clipped progression with the opposite residue. Intersections of distinct-prime filters are counted by the Chinese remainder theorem in the actual finite interval. A same-prime mixed intersection is nonempty exactly when $r\mid N$ and $2r^2<N$: both endpoints must be multiples of $r$ at least $r^2$, and the minimal distinct construction uses $p=r^2$ and $q=N-r^2$. Assign each removed index to its least eliminating prime, giving disjoint classes $K_r$ and the exact identity

$$R(N)+\sum_r|K_r|=|I_N|.$$

These are exact counts, not lower bounds of positive size. In particular, if $S_j$ denotes the sum of cardinalities of all $j$-fold intersections of the filter unions $D_r\cup F_r$, Bonferroni gives $|I_N|-S_1\leq R(N)\leq |I_N|-S_1+S_2$. At $N=88$, the values are $|I_N|=21,S_1=23,S_2=7,R=4$; the right-hand expression is 5, so it cannot be used as a lower bound.

# 3. Exceptional sets and bounded summands

Let $E_S(X)$ be the set of uncovered even targets through $X$; let $E_G(X)$ be the corresponding strong-Goldbach exceptional set. Then $E_S(X)=\{N\in H:N\leq X,R(N)=0\}\subseteq E_G(X)$. Hence every established upper bound on $|E_G(X)|$ transfers to $|E_S(X)|$. For example, Pintz reported $|E_G(X)|<X^{0.72}$ for sufficiently large $X$ [2]. We use only density zero, not a best-known exponent or an effective threshold. Subsequent claimed refinements are not relied upon. This bound does not prove that the set is empty. The published finite verification of strong Goldbach through $4\cdot10^{18}$ [3] implies coverage by the three cases throughout that range. This is a cited external computation, not a new verification or a bound on $\Delta$.

**Proposition 3 (elementary square obstruction; no priority claim).** For every integer $B\geq0$ and $k\geq2$, set $a=kB!$ and $N=(2a)^2$. Then $N\in H$, $N>k$, and for every integer $2\leq p\leq B$, $2p<N$ and $N-p$ is composite.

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

# 5. Arithmetic normalisation: a refuted bound and its replacement

All logarithms are natural. Put

$$F(N)=\prod_{\substack{r\mid N,\ r>2\\r\ \mathrm{prime}}}\frac{r-1}{r-2},\qquad C_2=\prod_{r>2\ \mathrm{prime}}\left(1-\frac1{(r-1)^2}\right).$$

**Proposition 5 (unbounded unnormalised count).** $\limsup_{N\to\infty,\,N\in H}R(N)(\log N)^2/N=+\infty$, and the same holds with $V$ in place of $R$.

*Proof.* Fix $W=4\prod_{5\leq r\leq y,\ r\in\mathbb P}r$ and $M=3W$. Targets in $(X/2,X]$ with $N\equiv0\pmod W$ and $N\equiv1\pmod3$ lie in $H$ for large $X$. For each reduced class $b$ modulo $W$, count prime endpoints in $(X/4,X/2]$ in the classes $b,-b$ modulo $W$, both congruent to 2 modulo 3. The prime number theorem in fixed progressions [5] counts each class asymptotically as $X/(4\varphi(M)\log X)$. The opposite classes modulo 4 are distinct. Summing products and dividing by two gives asymptotically $X^2/(128\varphi(W)\log^2X)$ unordered distinct pairs. There are asymptotically $X/(6W)$ targets. A universal eventual bound $R(N)\leq C N/\log^2N$ would force $C\geq3W/(64\varphi(W))$. The ratio $W/\varphi(W)$ is unbounded by Euler's divergence of prime reciprocals. Take $X\to\infty$ with $W$ fixed before increasing $y$. This is a contradiction. Since $V\geq R$, the assertion for $V$ follows. $\square$

The earlier proposed separated constants $U\geq c_1N/\log^2N$, $V\leq c_2N/\log^2N$, $c_1>c_2>0$, thus have no common eventual threshold. They are abandoned.

Proposition 5 concerns the count without singular-series normalisation and supplies no positive pointwise lower bound.

**Proposition 6 (standard upper sieve consequence).** There is an absolute constant $C$ such that $V(N)\leq C F(N)N/\log^2N$ for all even $N\geq8$.

*Proof sketch with explicit inputs.* Sieve $t(N-t)$ on an interval of length $N$ at $w=N^\delta$, where $0<\delta<1/3$ is a sufficiently small fixed constant; take level $D=N^{1/2}$. Except for $O(w)$ pairs with a small endpoint, every square-start survivor avoids primes at most $w$. For squarefree $d$ the local density is multiplicative, with $g(r)=1/r$ if $r\mid N$ and $g(r)=2/r$ otherwise; the remainder is at most $2^{\omega(d)}$, where $\omega$ counts distinct prime factors. The dimension-two upper fundamental lemma [6] bounds the count by $O(N\prod_{r\leq w}(1-g(r))+D\log D+w)$. The local product is at most $2F(N)\prod_{r\leq w}(1-1/r)^2$. Mertens' estimate and fixed $\delta$ give the claimed bound after absorption of errors; finitely many small targets are absorbed into the constant. $\square$

No numerical value of $C$ or effective cutoff is computed here. This upper estimate is classical sieve theory, not a signed lower estimate.

# 6. Positive dyadic mean on the residual set

The following analytical deductions (Stages 85–86) are presented with their dependencies and proofs for independent review. They are not certified by the Lean modules.

**Lemma 7 (rough-semiprime density).** Fix $c>0$, $0<u\leq1$, a positive odd squarefree modulus $m$ and a reduced class $b$ modulo $m$. The number of semiprimes $rs\leq uX$, with $r,s$ prime, $cX^{1/3}<r\leq s$ and $rs\equiv b\pmod m$, is asymptotic to

$$\frac{u\log2}{\varphi(m)}\frac{X}{\log X}.$$

*Proof.* Sum $\pi(uX/r;m,br^{-1})-\pi(r-1;m,br^{-1})$ over primes $cX^{1/3}<r\leq\sqrt{uX}$. For large $X$ these primes are invertible modulo $m$. The second sum is $O(X/\log^2X)$. In the first sum, all arguments are at least $\sqrt{uX}$, so fixed-modulus PNT applies with relative error tending uniformly to zero over the finitely many classes. Partial summation over $r$ using PNT gives the leading constant

$$\int_{1/3}^{1/2}\frac{dt}{t(1-t)}=\log2.$$

The fixed constants $c,u$ shift the endpoints in logarithmic coordinates by $O(1/\log X)$ and do not change this limit. $\square$

For context only, an exact finite check in Stage 07.3 with $c=u=1$ and $m=1$ counted 374,867 semiprimes with least prime factor exceeding $X^{1/3}$ at $X=10^7$, compared with 664,579 primes (ratio 0.564067). The limiting ratio $\log 2\approx0.693147$ is not an approximation guarantee at that finite range. No assertion about a convergence rate is made.

**Proposition 8 (signed dyadic mean, K85.1).** With $H_X=H\cap(X/2,X]$,

$$\sum_{N\in H_X}\Delta(N)\sim\frac{3}{16}\bigl(1-(\log2)^2\bigr)\frac{X^2}{\log^2X}.$$

*Proof.* Lemma 7 shows that the scaled endpoint counting measures, multiplied by $\log X/X$, converge on $[0,1]$ in each unit class to Lebesgue measure times $\log2/\varphi(m)$. For primes the constant is $1/\varphi(m)$. The strip $1/2<x+y\leq1$ in the unit square has area $3/8$, and its boundary has zero limiting measure. Product measures give the ordered-pair counts; divide by two to count distinct unordered pairs, with diagonal contribution $O(X)=o(X^2/\log^2X)$. For semiprimes, the variable cutoff $\lfloor(N-3)^{1/3}\rfloor$ is sandwiched between fixed positive constant multiples of $X^{1/3}$, giving the same limiting constant at both bounds. Therefore over all even targets in the strip the PP and SS leading coefficients are respectively $3/16$ and $3(\log2)^2/16$.

To restrict to $H_X$, fix $m=\prod_{3\leq r\leq y,\ r\in\mathbb P}r$. Outside $H_X$, either $N-1$ or $N/2$ is prime and exceeds every prime dividing $m$, so $\gcd(N-1,m)=1$ or $\gcd(N,m)=1$. Under uniform unit pairs modulo $r$, the proportions summing to 1 or 0 are $(r-2)/(r-1)^2$ and $1/(r-1)$ respectively. The CRT thus bounds the removed fraction of either type of pair by

$$\prod_{r\mid m}\left(1-\frac{r-2}{(r-1)^2}\right)+\prod_{r\mid m}\left(1-\frac1{r-1}\right)+o(1).$$

Both products tend to zero as $y\to\infty$ by divergence of prime reciprocals. First take $X\to\infty$ for fixed $m$, then increase $y$. This removes $o(X^2/\log^2X)$ pairs and preserves the two leading coefficients. Subtraction proves the formula. $\square$

Since $|H_X|\sim X/4$ by PNT, the average signed balance is asymptotic to $\tfrac34(1-(\log2)^2)X/\log^2X>0$. This is a genuine average statement, not a pointwise lower bound. It reflects the difference between the two endpoint densities; it neither proves nor reduces the missing pointwise positivity assertion O78.1. Asymptotic constants are not finite-range guarantees.

# 7. A lower asymptotic proportion of positive balances

**Proposition 9 (K86.1; classical-input consequence, independent human review pending).** Under the fixed-modulus PNT and the almost-all weighted binary-prime lower estimate stated explicitly below, the following consequence holds:

$$\liminf_{X\to\infty}\frac{\#\{N\in H_X:\Delta(N)>0\}}{|H_X|}\geq1-(\log2)^2\approx0.519547.$$

*Proof.* Write $F_y(N)$ for the product defining $F(N)$ restricted to odd primes $r\leq y$, and $C_y=\prod_{3\leq r\leq y}(1-(r-1)^{-2})$ with prime factors only. Among reduced residue pairs modulo $r$, the average of the inverse factor is

$$\frac1{r-1}\frac{r-2}{r-1}+1-\frac1{r-1}=1-\frac1{(r-1)^2}.$$

The CRT gives mean $C_y$ for $F_y(p+q)^{-1}$. Apply the product measures of Lemma 7 to the strip with the bounded weight $1/(x+y)$. Its integral is $\int_{1/2}^1 t/t\,dt=1/2$, or $1/4$ for unordered distinct pairs. Uniformly on the strip, $\log N/\log X\to1$. Therefore, for fixed $y$,

$$\sum_{X/2<N\leq X\atop N\ \mathrm{even}}\frac{SS(N)(\log N)^2}{NF_y(N)}\sim\frac{C_y(\log2)^2 X}{4}.$$

Because $F\geq F_y$ and the summands are nonnegative, restriction to $H_X$ and passage to the two successive limits gives

$$\limsup_{X\to\infty}\frac1{|H_X|}\sum_{N\in H_X}\frac{SS(N)(\log N)^2}{NF(N)}\leq C_2(\log2)^2.$$

For the prime-pair component, set $G(N)=\sum_{a+b=N}\Lambda(a)\Lambda(b)$ with positive integers $a,b$. The only input needed is the following lower estimate: for every fixed $\eta>0$, $G(N)\geq (1-\eta)2C_2 F(N)N$ for all but $o(X)$ even $N\in(X/2,X]$. A source for the stronger two-sided input is Salmensuu [10, Theorem 1.4], whose sum over moduli $r\leq R$ includes $r=1$ (the unique residue class modulo 1). Taking $R=1$ yields $\sum_{n\le X}|G(n)-\mathfrak S_1(n)n|\ll_B X^2/(\log X)^B$ for fixed $B>0$; using the representative 1 rather than 0 only shifts the target by 2 and changes the main term by $2\mathfrak S_1(N)$, with negligible endpoint terms. For even $N$, $\mathfrak S_1(N)=2C_2F(N)\geq 2C_2>0$. Thus Markov's inequality bounds the number of relative errors exceeding $\eta$ in the dyadic interval by $O_{B,\eta}(X/(\log X)^B)=o(X)$. This explicit use of the published theorem replaces the insufficient citation to [7, Theorem 4.3]; [7] is retained for exceptional-set context. It is not a new almost-all theorem and the derivation of K86.1 still requires human specialist review. Proper prime powers contribute $O(\sqrt X\log^3X)$ uniformly, and on $H$ the prime diagonal is absent. Each ordered prime-pair weight is at most $(\log N)^2$. Consequently, for any fixed $0<\eta<1$, after adjusting the error, outside $o(X)$ targets,

$$\frac{PP(N)(\log N)^2}{NF(N)}\geq(1-\eta)C_2.$$

On $\Delta(N)\leq0$, we have $SS(N)\geq PP(N)$. Except for $o(X)$ targets, each such member contributes at least $(1-\eta)C_2$ to the normalised semiprime sum. The preceding upper mean bounds the limsup of their proportion by $(\log2)^2/(1-\eta)$. Let $\eta\downarrow0$ and take the complement. $\square$

The estimate concerns **positive signed balance**, not the proportion of covered targets. The latter is already one asymptotically by the classical almost-all theorem and Proposition 1. The lower bound of approximately 51.95% is not an estimate of the number of counterexamples to the Sánchez Conjecture. No quantitative error or effective validity threshold is claimed for Proposition 9.

# 8. Formal verification and computation

The Lean sources use the ordinary definition `Nat.Prime`. Stages 77–81 were independently rebuilt from the original sources on GitHub Actions, using Lean 4.36.0 (commit `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`) and Mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. The successful run [8] reported 99 explicit axiom audits, restricted to `propext`, `Classical.choice` and `Quot.sound`. No `sorryAx` dependency was found in the audited declarations. The previous four source hashes matched. The audited statements are reductions, finite identities and elementary obstructions, not universal existence.

| Stage | Audits | Scope |
|:--|--:|:--|
| 77 | 16 | Inclusive cases, residual and boundary reductions |
| 78 | 20 | Exact reflected sieve and cardinality |
| 79 | 39 | CRT intersections, least-prime and cube-root classification |
| 80 | 15 | Exceptional-set inclusion and composite complements |
| 81 | 9 | Explicit square obstruction and bounded summands |
| **Total** | **99** | **98 theorem audits, one definition audit** |

The finite experiments in Stages 78–80 used exact primality and pair-set comparisons through 10,000. The later C++ and Python checks cover even targets through 100,000, with 9,591 assigned to Case I, 4,461 to Case II excluding Case I, and 35,947 to the residual set. On that set, the recorded exact counts are:

| PP | PS | SP | SS |
|--:|--:|--:|--:|
| 18,626,980 | 10,967,886 | 6,754,832 | 3,931,535 |

No residual target in the tested interval had zero PP or nonpositive $\Delta$; the minimum $\Delta$ was 2. The CRT fixtures cover all 1,275 even classes of wheels 30, 210 and 2310. Separate exact rational checks enumerate reduced residue pairs for moduli 3, 15, 105 and 1155 in the mean derivations. The checks verify finite algebra and computations, not the analytical estimates or any infinite-domain assertion. Stage 07.3 also independently regenerated exact primality flags by Eratosthenes through 100,000 and enumerated primes $p<N/2$ on every residual target: 35,947 targets, minimum $R=2$ at $N=16$, zero exceptions. No randomness was used. This confirms finite observations only. The archive supplies code, provenance and evidence labels [9].

# 9. Remaining obligation and limitations

The exact open obligation O78.1 is $R(N)>0$ for every $N\in H$, equivalently the nonemptiness of the exact reflected sieve. The stronger sufficient target is $\Delta(N)>0$ throughout $H$. Neither the positive dyadic mean nor the proportion bound proves this. In an enlarged model one can remove 11 and 13 from prime support, leaving all asymptotic prime-distribution and averaged estimates unchanged but eliminating both prime pairs of $N=16\in H$. This is a countermodel to an inference from such deletion-stable data, not a counterexample for the genuine primes or an impossibility theorem for all methods. Exact primality and the certified full sieve are not preserved by that deletion. The inherited Type II obligation O75.1 and scoped closure G75.0 remain as recorded in [1,9].

A genuinely independent, parity-sensitive pointwise estimate, for example $\Delta(N)\geq\varepsilon F(N)N/\log^2N$ on all sufficiently large $N\in H$ with $\varepsilon>0$, plus an effective threshold and finite bridge, would suffice. This is not established. We do not infer a pointwise estimate from a mean, an admissible residue, or a computation. The present contribution is an explicit formulation, a reproducible formal and computational framework, and classical analytical consequences tailored to the residual problem. The universal conjecture remains open.

## Invitation to independent review and improvement

Readers, mathematicians, software developers and other researchers are invited to critically review, reproduce, challenge and improve this work. Independent human review and fresh Lean, native-platform and query-ready benchmark verification remain open; they are community research tasks, not completed certifications. Please report the version or commit, exact claim, assumptions, environment, commands, results and any counterexample or negative result via the repository issues or a proposed pull request: https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/issues. Contributions will be assessed on their evidence, with attribution by agreement. This invitation does not enlarge any existing licence or authorise redistribution of withheld material. Neither conjecture is claimed proved.

# References and reproducibility

[1] T. Sánchez Expósito, *Reflected prime pairs on 3 + 2a: exact sieving, a three-case conjecture and a Type II obstruction*, working paper v1.2, 22 November 2026. [Archived manuscript and supplement](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/tree/main/publications/2026-11-23-ssrn-v1.2). SSRN posting status is not asserted here.

[2] J. Pintz, *A new explicit formula in the additive theory of primes with applications II. The exceptional set in Goldbach's problem*, arXiv:1804.09084v2 (2018). <https://arxiv.org/abs/1804.09084>.

[3] T. Oliveira e Silva, S. Herzog and S. Pardi, *Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18*, Mathematics of Computation **83** (2014), 2033–2060. [DOI: 10.1090/S0025-5718-2013-02787-1](https://doi.org/10.1090/S0025-5718-2013-02787-1).

[4] T. Tao, *A general parity problem obstruction* (2014). <https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/>.

[5] K. S. Kedlaya, *Notes on analytic number theory*, Chapter 5, primes in arithmetic progressions. <https://kskedlaya.org/ant/chapter-5.html>.

[6] T. Tao, *254A, Notes 4: Some sieve theory* (2015). <https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/>.

[7] G. Bhowmik and L. Grimmelt, *The exceptional set of the Goldbach problem*, Analysis Mathematica **52** (2026), 767–808, [DOI: 10.1007/s10476-026-00191-z](https://doi.org/10.1007/s10476-026-00191-z). [Accessible version, Section 4](https://arxiv.org/html/2607.27282v1).

[8] GitHub Actions, [Lean verification, Stages 77–81, run 46629315628](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/46629315628), 1 December 2026, certified source commit `bdcb82691fe89f5615ff3648035534ac52d12ba9`.

[9] T. Sánchez Expósito, [public research repository](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3), including canonical LEDGER, pinned formal sources, research deltas and verification scripts. The release archive is under `publications/2026-12-01-sanchez-v1.3/`.

[10] J. Salmensuu, *The Goldbach conjecture with summands in arithmetic progressions*, Quarterly Journal of Mathematics **73** (2022), 1375–1401, Theorem 1.4. <https://doi.org/10.1093/qmath/haac008>. Stage 07.3 uses the modulus-one term of its weighted L1 estimate, not the existence-only conclusions.
