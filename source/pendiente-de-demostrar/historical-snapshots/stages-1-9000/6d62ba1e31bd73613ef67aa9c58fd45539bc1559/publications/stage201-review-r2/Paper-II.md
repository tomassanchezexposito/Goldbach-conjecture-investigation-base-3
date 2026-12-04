---
title: "The Signed Prime–Semiprime Balance: Exceptional Sets and Continuous Asymptotic Expansions"
author: "Tomás Sánchez Expósito"
date: "2 December 2026 · Paper II · Reviewer copy r2 (source revision)"
geometry: margin=27mm
papersize: a4
fontsize: 11pt
lang: en-GB
---

**Status.** Consolidated research draft of Stages 87–190. Two external AI-assisted reviews found no fatal mathematical gap in the reviewed arguments; no independent human analytic referee has approved this paper. The arithmetic results are candidates, with the hypotheses stated below. No universal existence, priority, effective threshold or optimal exceptional exponent is claimed.

## Abstract

For residual even targets in a three-case Goldbach formulation, compare distinct prime pairs with pairs of semiprimes whose prime factors exceed a moving cube-root cutoff. A circle-method argument proposes an arbitrary fixed-order logarithmic expansion outside a set of arbitrarily small logarithmic density, and under Dirichlet GRH a signed exceptional-set bound with exponent $3/4+\varepsilon$. The continuous coefficient sequence has factorial growth; a separate growing-order bound gives an exponentially small remainder for ideal continuous profiles. These statements have distinct scopes. Neither a signed exceptional-set estimate nor a continuous approximation proves pointwise prime-pair existence.

**MSC 2020:** 11P32, 11N35, 11N37, 41A60. **AI disclosure:** ChatGPT and Codex substantially assisted with research, derivations, numerical checks and drafting; external AI-assisted review is not human peer review.

# 1. Definitions and main statements

All logarithms are natural. Let $H$ consist of even $N\ge4$ with $N-1$ and $N/2$ composite. Let $PP(N)=R(N)$ count unordered distinct prime pairs summing to $N$. Let $SS(N)$ count unordered distinct odd semiprime endpoint pairs summing to $N$, with both prime factors of each endpoint greater than $z=\lfloor(N-3)^{1/3}\rfloor$; prime squares are allowed as endpoints. Set
$$\Delta(N)=PP(N)-SS(N),\quad J(X)=\{N\in H:N\le X,\ \Delta(N)\le0\}.$$
Write
$$F(N)=\prod_{\substack{p\mid N\\p>2}}\frac{p-1}{p-2},\qquad C_2=\prod_{p>2}\left(1-\frac1{(p-1)^2}\right),$$
where products are over primes, and $S(N)=2C_2F(N)$, $M(N)=C_2F(N)N/(\log N)^2$. The set of uncovered residual targets is contained in $J(X)$ and in the classical strong-Goldbach exceptional set; neither reverse inclusion is available. The classical bounds do not control $J$.

**Candidate A (K166.1).** For every fixed integer $r\ge1$ and $A>0$, there exist constants depending on $A,r$ such that outside $O_{A,r}(X/(\log X)^A)$ targets in $H$ through $X$,
$$\frac{\Delta(N)}{M(N)}=\sum_{k=0}^{r-1}\frac{c_k}{(\log N)^k}+O_{A,r}((\log N)^{-r}).$$
No GRH is assumed here. The proof uses classical Siegel–Walfisz and minor-arc estimates; the threshold is not effective as presented. Order $r$ must be fixed before taking the limit.

**Candidate B (C158.1).** Assuming GRH for all Dirichlet $L$-functions, including the zeta function, for every fixed $\varepsilon>0$,
$$|J(X)|=O_\varepsilon(X^{3/4+\varepsilon}).$$
This is a conditional bound for the signed exceptional set, not a new bound for the classical exceptional set.

**Continuous results (K165.1, K177.1, K183.1, K185.1).** Put $\ell=\log2$, $R_0=3/2$, and
$$b_k=\ell-\sum_{j=1}^k R_0^j/j,\quad
I_{ij}=\int_0^1(-\log u)^i(-\log(1-u))^j\,du.$$
The coefficients in Candidate A are
$$c_k=\sum_{i=0}^k(1-b_i b_{k-i})I_{i,k-i}.$$
They satisfy $c_k\sim6\ell R_0^k(k-1)!$. The formal power series has zero radius of convergence. For the ideal continuous normalized balance defined in Section 6, $t\ge6$ and integers $1\le r\le t/6$, its remainder is bounded by
$$80(r+1)(R_0/t)^r r!+180e^{-t/3}.$$
An auxiliary extension of the semiprime profile has an exponentially small cutoff correction asymptotic to $-9\ell e^{-t/3}/t$. These growing-order statements apply only to continuous profiles.

# 2. Continuous profiles, singular series and minor arcs

Work on a dyadic strip $X/2<N\le X$, $T=\log X$. For $c\in[1/2,1]$, put $L=cX^{1/3}$. Let $f_P$ be the indicator of primes in $(\sqrt X,X]$ and $f_L$ the indicator of semiprimes $ps\le X$ with $L<p\le s$ prime. Their coefficients are zero or one; all factors exceed any logarithmic modulus and, for $Q=X^\rho$, exceed $Q$ when $\rho<1/4$ and $X$ is large. The real cutoff $(N-3)^{1/3}$ is between the two extreme fixed cutoffs for sufficiently large $X$; an integer factor exceeds its floor exactly when it exceeds the real cutoff. The square of each exponential sum represents ordered pairs; removing at most one diagonal and dividing by two recovers distinct unordered counts. Restoring omitted small primes costs $O(\sqrt X)$ uniformly per coefficient.

The corresponding zero-extended densities are $g_P(v)=1/\log v$ on $[\sqrt X,X]$ and
$$g_L(v)=\frac{1}{\log v}\log\frac{\log v-\log L}{\log L}\quad(L^2\le v\le X).$$
The second formula follows by differentiating the cumulative integral over $L<p\le s$, $ps\le v$, or integrating half the symmetric product region. Both profiles have $L^1$ norm $O(X/T)$, $L^2$ norm $O(\sqrt X/T)$ and total variation $O(1/T)$, including jumps of the zero extensions. For the semiprime profile, writing $u=\log v$, $l=\log L$, the derivative is $1/[u(u-l)]-\log((u-l)/l)/u^2=O(T^{-2})$ on its support. Consequently their Fourier transforms $G_i(\beta)$ satisfy
$$|G_i(\beta)|\ll T^{-1}\min(X,|\beta|^{-1}),\qquad
\int_{|\beta|>B}|G_i(\beta)|^2\,d\beta\ll (BT^2)^{-1}.$$
All constants are uniform on the compact cutoff interval. Fourier inversion of $G_i^2$ is justified by $G_i\in L^2$. The leading continuous convolution is $\lambda_i^2N/T^2+O(X/T^3)$ with $\lambda_P=1$, $\lambda_L=\ell$: on $v\ge X^{5/6}$ expand the logarithms about $T$, and on the short segment use bounded supported densities. This gives $L^2$ distance $O(\sqrt X/T^2)$ to the constant $\lambda_i/T$ on $[0,X]$, and Cauchy–Schwarz gives the convolution estimate.

For even $N$, the absolutely convergent Ramanujan series is
$$S(N)=\sum_{q\ge1}\frac{\mu(q)^2 c_q(N)}{\varphi(q)^2}.$$
Its absolute sum is $O(F(N))$ by the local factors $1+(p-1)^{-1}$ for $p\mid N$ and $1+(p-1)^{-2}$ otherwise. Here $c_q(N)$ denotes a Ramanujan sum, not an expansion coefficient. Let $T_Y(N)$ be the absolute tail beyond $Y\ge1$. For squarefree $q$, expand $|c_q(N)|=\prod_{p\mid q}(1+(p-2)1_{p\mid N})$. Counting multiples of $d$ through $X$ by at most $X/d$ gives its mean at most $\prod_{p\mid q}2(1-1/p)$. Inserting $(q/Y)^{1/2}$ in the tail yields the explicit component (A176.1)
$$X^{-1}\sum_{1\le N\le X}T_Y(N)
\le Y^{-1/2}\prod_p(1+2\sqrt p/[p(p-1)])\le e^8Y^{-1/2}.$$
Indeed $2\sqrt p/[p(p-1)]\le4p^{-3/2}$ and $\sum_{n\ge2}n^{-3/2}\le2$. A separate uniform bound follows for fixed $0<d<1,\eta>0$ from
$$T_Y(N)\ll_d Y^{-d}\prod_{p\mid N}(1+p^d/(p-1))\ll_{d,\eta}Y^{-d}N^\eta.$$
The second inequality uses $1+p^d/(p-1)\le p^\eta$ for all sufficiently large $p$ and a fixed product over the smaller primes. For $Y=X^\sigma$, choose $d=1/2,\eta=\sigma/4$ to get polynomial uniform decay. Do not use this with an $X$-dependent $\eta$ for logarithmic $Y$.

Write $e(\alpha)=\exp(2\pi i\alpha)$, $F_i(\alpha)=\sum_n f_i(n)e(\alpha n)$. The classical minor-arc inputs are Salmensuu [3], Section 4, with progression modulus one, and the classical Vaughan bound [2]. For a reduced $a/q$ with $|\alpha-a/q|\le q^{-2}$ and a product-truncated dyadic box $M<m\le2M$, $U<n\le2U$, $mn\le X$, $MU\le X$, bounded coefficients, the squared bilinear sum is
$$\ll MU(MU/q+U+q)\log(2qU)+M^2U.$$
This is the estimate in the proof of [3, Lemma 4.2] before its logarithmic specialization. Cauchy–Schwarz in $m$, expansion in $n,n'$ and the geometric sum bound leave the quantity

$$MU\sum_{1\le k\le2U}\min(M,\|\alpha k\|^{-1})+O(M^2U).$$

The rational-spacing bound gives the displayed expression. The product constraint becomes an upper endpoint for the $m$-sum, so remains valid. The journal HTML, Section 4, including the reduced-rational approximation assumption, the product truncation and the proof of Lemma 4.2, was directly rechecked during audit reconciliation. Lemma 4.3 gives arbitrary log saving for von Mangoldt sums when the denominator is between sufficiently large log powers and $Y$ divided by such powers. The polynomial prime input, for $1\le q\le Y$, is the standard bound
$$\left|\sum_{n\le Y}\Lambda(n)e(\alpha n)\right|
\ll (Y/\sqrt q+Y^{4/5}+\sqrt{Yq})\log^C(2Y).$$
Vaughan [2, Theorem 3.1, pp. 27–28] states this bound for the log-weighted prime sum; adding proper prime powers costs $O(\sqrt Y\log^2(2Y))$, which is absorbed. The von Mangoldt form is also explicitly stated in [8, Theorem 4.1]. For the semiprime sum use half the ordered factorization sum plus half the square indicator, split into $O(T^2)$ boxes with $M,U\ll X^{2/3}$; the square correction is $O(\sqrt X)$. Dirichlet approximation, with denominator at most $\lfloor X/Q\rfloor$, ensures $q>Q$ off the major arcs below; the factor two in their width handles rounding. For logarithmic $Q=T^B$, the two bounds give $\sup_{\rm minor}|F_i|\ll_K X/T^K$ for any fixed $K$ by choosing $B$ large enough. For primes split partial sums at $Y=X/T^{D_0}$ with $D_0>K+3$, use trivial bounds below and Lemma 4.3 above with $B>D_0+E+2$ for the required denominator exponent $E$. Remove prime powers and partially sum with $1/\log p$. For polynomial $Q=X^\rho$, $0<\rho<1/4$, the bilinear and Vaughan bounds give $\sup_{\rm minor}|F_i|\ll X^{1-\rho/2}T^C$; in the prime bound split at $Y=X^{1-\rho/2}$ and use the trivial estimate below. Bessel on the torus gives for the minor coefficient $E_i(N)$ of $F_i^2$,
$$\sum_N|E_i(N)|^2\le\int_{\rm minor}|F_i|^4
\le \sup_{\rm minor}|F_i|^2\sum_n f_i(n)^2.$$
This is an averaged coefficient bound, not a pointwise lower estimate.

# 3. Logarithmic major arcs and fixed-order transfer

Use $Q=T^B$ and disjoint arcs of half-width $2Q/X$ centered on reduced fractions $a/q$, $q\le Q$. For every fixed $D$, the cumulative count in a unit class is $\varphi(q)^{-1}\int_0^v g_i(u)du+O_{B,D}(X/T^D)$ uniformly in $0\le v\le X$ and $c$. For the prime indicator this follows directly from Siegel–Walfisz [1]. For semiprimes first use half the ordered products, summing over primes $p>L$, $p\le v/L$ and counting $s\in(L,v/p]$ in the unit class $b/p$. All arguments in nonempty intervals have logs comparable to $T$. The inner error with exponent $E$ is $O(X/(pT^E))$ and summing it costs $O(X/T^{E-1})$. For the outer replacement integrate the ordinary prime-counting error against the derivative of $\int_L^{v/p}ds/\log s$, namely $-v/(p^2\log(v/p))$, and include the lower endpoint. Increasing $E$ yields any fixed saving; squares contribute $O(\sqrt X)$. Thus SW is used only at fixed logarithmic moduli, uniformly on the compact interval of $c$.

Summing unit classes and applying partial summation gives $F_i(a/q+\beta)=\mu(q)G_i(\beta)/\varphi(q)+O_{B,D}(X/T^D)$ with arbitrary fixed saving after increasing the cumulative exponent. Integrating the cross and square errors over total arc length $O(Q^3/X)$ preserves arbitrary log savings at scale $X$. Replacing the truncated Fourier square by the full convolution costs $O(F(N)X/(QT^2))$ by bounded variation and the absolute series bound. By the mean tail estimate, at threshold $T^{-r}$ the omitted singular tail exceeds tolerance on at most $O(XT^r Q^{-1/2})$ targets. Its effect on the good set is $O(X/T^{r+2})$.

Fix $r,A$ first. Choose $K$ with $2K-2(r+2)>A+r+1$, then $B$ for the minor estimates, with $B\ge r$ and $B/2>A+2r+1$, then $D$ sufficiently large. Bessel at threshold $X/T^{r+2}$ gives $O(X/T^{2K-2(r+2)})$ exceptional targets. Hence each fixed profile has ordered coefficient
$$S(N)(g_i*g_i)(N)+O_{A,r}(F(N)X/T^{r+2})$$
outside $O_{A,r}(X/T^{A+r+1})$ targets.

Set $t=\log N$ and choose $m=\lceil T^{r-1}\rceil$, $c_j=1/2+j/(2m)$, $0\le j\le m$. The union bound over these cutoffs and the prime profile leaves $O(X/T^{A+2})$ exceptions. For each remaining target the nearest bracketing cutoffs satisfy $|\log(c_jX^{1/3})-t/3|=O_r(t^{-(r-1)})$ because the actual real cutoff is $(N-3)^{1/3}$. The continuous expansion in Section 5 therefore has the same first $r$ coefficients for either bracket. The nonnegative semiprime convolution is monotone in cutoff, so the actual count is squeezed between these estimates without any short-interval prime assumption. Restore small primes, subtract diagonals and divide by two, then normalize by $M=S(N)N/(2t^2)$; $F\ge1$, $N\asymp X$, $t\asymp T$. Dyadic summation down to $\sqrt X$, with smaller targets counted as exceptions, gives Candidate A. This is not a bound uniform in $r$ growing with $X$.

# 4. Polynomial major arcs under GRH

Use $Q=X^\rho$, fixed $0<\rho<1/4$, and half-width $B_q=2Q/(qX)$, so arcs are disjoint by $Q^2=o(X)$. Under Dirichlet GRH, the character-weighted prime count on $[u,w]$ is $\delta_\chi\int_u^w ds/\log s+O(\sqrt w\log^C(2qw))$. Montgomery–Vaughan [1, Theorem 13.7, (13.19)–(13.21), p. 425] directly supplies the weighted and unweighted character estimates, including principal and imprimitive characters, under GRH for all Dirichlet $L$-functions modulo $q$. Subtract the unweighted estimates at the interval endpoints, allowing at most one term for an inclusive lower endpoint. This gives the stated (weaker) interval error. The theorem uses the primitive inducing character and removes primes dividing the modulus; none of those primes lies on our support. The earlier auxiliary Gao–Zhao citation [5] is retained for historical provenance, not as the primary justification.

For semiprimes retain the smaller prime exactly in the hybrid cumulative main profile
$$A_h(v)=\sum_{L<p\le\sqrt v}\int_p^{v/p}\frac{ds}{\log s},\qquad
h(v)=\sum_{L<p\le\sqrt v}\frac1{p\log(v/p)}.$$
The derivative holds almost everywhere and each summand starts continuously at $v=p^2$. For the prime sequence use the ordinary $g_P$. Let $U_\chi(v)$ be the cumulative character-weighted error after subtracting the principal main term. In the semiprime case sum over $p$ the error of the inner interval $[p,v/p]$ weighted by $\chi(p)$; the accumulated bound is $O(X^{3/4}T^C)$ since $\sum_{p\le\sqrt X}\sqrt{X/p}\ll X^{3/4}$, even summing over integers. The prime error is smaller. On the unit group define class errors $R_b(v)=A_b(v)-A_h(v)/\varphi(q)$ (using the prime cumulative main term for primes). Character inversion and Parseval give
$$\sum_b^*|R_b(v)|^2=\varphi(q)^{-1}\sum_\chi |U_\chi(v)|^2
\ll X^{3/2}T^C.$$
For $R_a(v)=\sum_b^*e(ab/q)R_b(v)$, additive orthogonality at fixed $q$ yields $\sum_a|R_a(v)|^2=q\sum_b^*|R_b(v)|^2$. Reduced $a$ only decrease the sum. No inter-denominator orthogonality is assumed.

For a cumulative function $U$ define $D_\beta U=e(\beta X)U(X)-2\pi i\beta\int_0^X U(v)e(\beta v)dv$. Real-line Plancherel, with the endpoint retained, gives
$$\int_{-B}^B|D_\beta U|^2d\beta\le4B|U(X)|^2+8\pi^2 B^2\int_0^X|U(v)|^2dv.$$
The error from the main amplitude $\mu(q)\widehat h(\beta)/\varphi(q)$ is $D_\beta R_a$. Summing its squared integral over reduced centers at each denominator costs
$$\ll qX^{3/2}T^C(B_q+B_q^2X).$$
Summing $q\le Q$ gives total energy $O(Q^2 X^{1/2}T^C)$, with the harmonic sum absorbed in $T^C$. This is $o(X/T^D)$ for each fixed $D$ because $\rho<1/4$. The new gain relative to earlier estimates is the multiplicative character Parseval step together with exact retention of the smaller prime in the main profile.

Each hybrid derivative summand decreases on $[p^2,X]$; its zero-extension variation is at most $2/(p\log p)$. Their sum is $O(1/T)$ by ordinary PNT, so $\widehat h$ has the same bounded-variation Fourier tail as $g_L$. Ordinary GRH partial summation comparing the sum in $h(v)$ with $\int_L^{\sqrt v} dp/(p\log p\log(v/p))$ gives $|h-g_L|\ll X^{-1/6}T^C$: the test function is $O(1/(pT))$, its derivative $O(1/(p^2T))$, and the ordinary prime error is $O(\sqrt p T^C)$. The lower and upper endpoints are included. Both vanish below $L^2$. Cauchy–Schwarz therefore bounds the hybrid convolution replacement by $O(X^{5/6}T^C)$ uniformly.

The integrated square of the main amplitude is $O(X\log(2Q)/T^2)$, from Plancherel and $\sum_{q\le Q}1/\varphi(q)\ll\log(2Q)$ (expand $q/\varphi(q)=\sum_{d\mid q}\mu(d)^2/\varphi(d)$). The integrated cross term is bounded by Cauchy–Schwarz and has polynomial slack. For $q\le Q_0=X^{\rho/2}$ the omitted Fourier-square tail contributes $O(F(N)XQ_0/(QT^2))$. For $q>Q_0$ use the uniform absolute singular tail of Section 2 and Plancherel. Thus the major term has leading value $S(N)\lambda_i^2N/T^2+o(F(N)X/T^2)$ uniformly on the dyadic strip.

The polynomial minor-arc bound and Bessel of Section 2 at fixed tolerance $\eta X/T^2$ exclude $O_\eta(X^{1-\rho}T^C)$ targets. Use both fixed cutoff profiles $c=1/2,1$ and the prime profile simultaneously. On the good set the positive gap $1-\ell^2$ and $S(N)\ge2C_2$ give $\Delta>0$ after taking sufficiently small fixed $\eta$ and restoring endpoints and diagonals. For $0<\varepsilon<1/4$ take $\rho=1/4-\varepsilon/2$, absorb the logs and sum dyadic strips. Larger $\varepsilon$ follows by monotonicity. This gives Candidate B. At $\rho=1/4$ the energy bound reaches order $X$ and this proof does not establish the endpoint; no stronger estimate is claimed.

# 5. Fixed-order continuous coefficients and factorial divergence

For $v\in(0,N)$ write $w=\log(v/N)$, $d=\log L-t/3$. With $|d|=O_r(t^{-(r-1)})$, on $v\ge N^{5/6}$ the scaled semiprime profile equals
$$\frac{\log((2/3+(w-d)/t)/(1/3+d/t))}{1+w/t}.$$
The derivative of the unscaled profile with respect to $d$ is $O(t^{-2})$ on this compact ratio range. The prime reciprocal and log ratio Taylor coefficients in $w/t$ are $(-1)^k$ and $(-1)^k b_k$. Their $r$-term unscaled polynomial errors are $O_r((1+|w|^r)/t^{r+1})$; the contribution from $d$ satisfies the same bound. The short segment $v<N^{5/6}$ has exponentially small $L^2$ errors by fixed logarithmic moments. Thus the total $L^2$ error is $O_r(\sqrt N/t^{r+1})$; multiplying by the $O_r(\sqrt N/t)$ norm of the other profile yields convolution error $O_r(N/t^{r+2})$. Products of polynomial terms of combined degree at least $r$ obey the same bound. The coefficients are the finite sums in Section 1. The moments are signed mixed derivatives of $B(1+x,1+y)$ at zero, justified by domination near zero. They can be evaluated from the log-Gamma Taylor series
$$B(1+x,1+y)=\frac{\exp\{\sum_{n\ge2}(-1)^n\zeta(n)(x^n+y^n-(x+y)^n)/n\}}{1+x+y}.$$
The first five coefficients are approximately 0.5195469861, 3.1185355138, 9.4801472775, 37.0842295900 and 190.1823033908.

For $k\ge1$ the two endpoint terms in the coefficient sum give $2(1-\ell b_k)k!$. On $u\le1/2$, let $x=-\log u$, $y=-\log(1-u)$; then $x\ge y$ and $y\le2u$. The sum of interior monomials is at most $(k-1)x^{k-1}y$. Integrating and using symmetry bounds it by $4k!2^{-k}$. Since $|b_i|\ll R_0^i$, the interior contribution is $O(R_0^k k!2^{-k})$. Moreover
$$kR_0^{-k}\sum_{j=1}^kR_0^j/j=\sum_{m=0}^{k-1}R_0^{-m}\frac{k}{k-m}\longrightarrow3.$$
On $m\le k/2$ dominated convergence applies with bound $2R_0^{-m}$; the rest is at most $k\sum_{m>k/2}R_0^{-m}=o(1)$. Hence $b_k\sim-3R_0^k/k$ and $c_k\sim6\ell R_0^k(k-1)!$. The series terms do not tend to zero at fixed positive $t$. This does not invalidate any fixed-order asymptotic expansion. A least-term scale near $2t/3$ is not an optimal-remainder theorem.

# 6. Uniform continuous remainder and cutoff correction

Define ideal scaled profiles on $0<u<1$, with $x=-\log u$:
$$P_t(u)=\frac{1}{1-x/t}1_{x\le t/2},\qquad
S_t(u)=\frac{\log(2-3x/t)}{1-x/t}1_{x\le t/3},$$
where each expression is evaluated only on its support and is zero elsewhere. These correspond to prime cutoff $\sqrt N$ and semiprime factor cutoff $N^{1/3}$. Let
$$D(t)=\int_0^1[P_t(u)P_t(1-u)-S_t(u)S_t(1-u)]\,du.$$
For $t\ge6$, integers $1\le r\le t/6$, restrict by symmetry to $u\le1/2$ and put $x=-\log u\ge y=-\log(1-u)$. On $x\le t/3$ both uncut expansions apply and $q_*=R_0x/t\le1/2$. Since $|b_j|\le3R_0^j$, the absolute signed product terms of total degree $k$ are bounded by $10(k+1)q_*^k$. For $r\ge1$ the tail sum is at most $4(r+1)q_*^r$ before multiplying by 10. Integrate both halves with $du=e^{-x}dx$ to get $80(r+1)(R_0/t)^r r!$.

On the omitted tails $x>t/3$, for $k<r$ the log derivative of $x^k e^{-x}$ is at most $-1/2$. Hence $\int_{t/3}^\infty x^ke^{-x}dx\le2(t/3)^ke^{-t/3}$. The omitted polynomial integral is bounded by $40e^{-t/3}\sum_{k\ge0}(k+1)2^{-k}=160e^{-t/3}$. The actual profiles have absolute values at most two, giving a further $16e^{-t/3}$. Combining and rounding the constant upward proves the stated candidate bound. Choosing $r=\lfloor t/6\rfloor$ and using Stirling gives factorial term $O(t^{3/2}\exp(-(1+\log4)t/6))$ and thus $O(e^{-t/3})=O(N^{-1/3})$ total continuous error. This is not the arithmetic remainder or a claim about a dyadic prime cutoff with growing order.

Let $D_{\rm ext}(t)$ use the same prime profile but extend the uncut semiprime expression up to $x=t/2$ (negative past its physical cutoff). This auxiliary object is not a density of integer semiprimes. Put $s_t(x)=\log(2-3x/t)/(1-x/t)$ and $y(x)=-\log(1-e^{-x})$. The exact difference is
$$2e^{-t/3}\int_0^{t/6}e^{-v}s_t(t/3+v)s_t(y(t/3+v))\,dv.$$
For fixed $v$, $t s_t(t/3+v)\to-9v/2$ and the second factor tends to $\ell$. On this range $t|s_t(t/3+v)|\le12v$ by $-\log(1-3v/t)\le6v/t$. The other factor is uniformly bounded for large $t$. Dominated convergence therefore gives $D-D_{\rm ext}\sim-9\ell e^{-t/3}/t$. It is a relative cutoff correction, not a lower bound for optimal truncation.

# 7. Scope, evidence and remaining obligations

The exact stage reports and algorithms are preserved in the [pinned Stage 190 repository](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/tree/c54fbadac297abb756f2030cebdf8df8bbe2359d). The second external AI-assisted review reports 64/64 source hashes and reproducibility of the finite suite, with favorable line-by-line assessments of the analytic derivations. Stage 201 reopened the Salmensuu journal proof and the unversioned Gao–Zhao PDF text. The present reconciliation directly rechecked Salmensuu's journal HTML and read Montgomery–Vaughan Theorem 13.7 in the book's extracted PDF text, as well as Vaughan Theorem 3.1 in a digitised text, corroborated by [8]. PDF page screenshots were unavailable; the exact Gao–Zhao v4 and Iwaniec–Kowalski Theorem 5.15 pages remain unchecked. The main character input now relies on the directly inspected Montgomery–Vaughan theorem. This r2 source revision is not a new independent full proof review and has not been built into a PDF. No external human reviewer has checked this consolidated version. The 245 cumulative Lean audits concern elementary declarations only, not these analytic proofs.

The previous experiments on 7,598 residual targets in $(200000,220000]$ show median error decreasing to the best tested order 16 and then increasing; this is a finite floating diagnostic. Continuous quadrature and coefficient calculations are not interval arithmetic. None supports a growing-order arithmetic result or effective numerical onset. The unconditional logarithmic exceptional count uses ineffective SW constants. A genuinely new pointwise genuine-prime estimate is required for universal coverage. The open obligations O78.1 and O75.1 and the scoped deletion/parity stops remain unchanged.

# References

1. H. Davenport, *Multiplicative Number Theory*, 3rd ed., revised by H. L. Montgomery, Springer, 2000; H. L. Montgomery and R. C. Vaughan, *Multiplicative Number Theory I: Classical Theory*, Cambridge, 2007. Classical Siegel–Walfisz and prime distribution; Montgomery–Vaughan, Theorem 13.7, p. 425, equations (13.19)–(13.21), directly checked in extracted book text.
2. R. C. Vaughan, *The Hardy–Littlewood Method*, 2nd ed., Cambridge, 1997, Chapter 3, Theorem 3.1, pp. 27–28 (log-weighted prime sum; digitised book text inspected; see [8] for the von Mangoldt version).
3. J. Salmensuu, The Goldbach conjecture with summands in arithmetic progressions, *QJM* 73 (2022), 1375–1401. https://doi.org/10.1093/qmath/haac008. Section 4, Lemmas 4.2–4.3 and proof of 4.2.
4. H. Iwaniec and E. Kowalski, *Analytic Number Theory*, AMS Colloquium Publications 53, 2004, Theorem 5.15 (historical pointer from [5]; exact page not independently checked; not needed in place of [1, Theorem 13.7]).
5. P. Gao and L. Zhao, Bounds for moments of cubic and quartic Dirichlet L-functions, arXiv:2104.09909v4, Lemma 2.2 (2.3). https://arxiv.org/abs/2104.09909v4. Historical auxiliary primitive-character reference; v4-specific page not reopened. Not the project's additive theorem.
6. NIST Digital Library of Mathematical Functions, Sections 2.1, 5.7 and 5.12. https://dlmf.nist.gov/.
7. T. Sánchez Expósito, archived reports K111.1/K111.2, K115.1, C158.1, K165.1/K166.1, A176.1, K177.1, K183.1 and K185.1, pinned source above; Paper I, separate exact/formal companion. No priority claim for the classical machinery.

8. J. Salmensuu, *Modern approaches to classical additive problems*, doctoral dissertation, University of Turku, Section 4, Theorem 4.1, p. 9, equation (4.1). <https://www.utupub.fi/bitstream/handle/10024/153603/AnnalesAI667Salmensuu.pdf?sequence=1>. Extracted PDF text inspected; page screenshot unavailable. Corroborates the classical von Mangoldt bound.
