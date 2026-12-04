# Stages 701–800 — lower singular-factor tail and two-term model Laplace asymptotic

Base 3ebea4d1ee93935244ca4b3530394dbf1f1536f0, draft PR #49; new draft PR #50. L0–L2 support. Novelty gate: read LEDGER and Stage 700 report 7f504529fb6ef550c158a26b5810cd30d50617c1. K646.1 constructs the local product; K657.1 supplies finite model Laplace enclosures; C656.1 is conditional on fixed-order prime-tuple inputs. None provides the shrinking lower tail or two-term large-parameter Laplace expansion. Literature search identified Mertens' theorem, classical PNT with error, and related multiplicative-function/singular-series distribution studies (Kowalski, Weingartner, Erdos). No matching formula found in this scoped search; no exhaustive priority claim. First missing bounded model result: asymptotic behavior near the infimum of S_* and as kappa grows, not a prime-pair theorem. First missing arithmetic input remains O611.1. Five principal artifacts plus ledger delta; one exact experiment with 30 s reference subprocess budget; one isolated formal workflow. Neither conjecture is proved.

## 701–730. Model lower tail (K726.1, candidate unconditional model deduction)

Let a=2C2, where C2=product over odd primes p of (1-1/(p-1)^2). For independent Bernoulli B_p with Pr(B_p=1)=1/p, put
$$r_p=(p-1)/(p-2),\quad b_p=\log r_p,\quad V=\sum_{p>2}B_pb_p,\quad F_*=\exp V,\quad S_*=aF_*.$$
This is exactly the Stage 700 random product, since the ratio of the two possible local factors Y_p equals r_p. V is nonnegative, finite almost surely by sum E B_p b_p <=sum_{n>=3}1/[n(n-2)]<infinity. Write A(w)=product_{2<p<=w}(1-1/p); Mertens gives A(w)~2 exp(-gamma)/log w. For 0<eps<1, b_p=log(1+1/(p-2))>=1/(p-1); hence V<=eps entails B_p=0 for every odd p<=1/eps. Conversely put w=eps^-1 log^2(1/eps) for sufficiently small eps. On absence of selected primes through w, the rest contributes a nonnegative random variable V_tail with E V_tail<=sum_{n>w}1/[n(n-2)]<<1/w. Markov and the union bound give
$$A(w)-O(1/(w\epsilon))\le\Pr(V\le\epsilon)\le A(1/\epsilon).$$
The error is O(log^-2(1/eps)), smaller than the main scale. Both A terms are asymptotic to the same constant divided by log(1/eps). Thus
$$\Pr(V\le\epsilon)\sim\frac{2e^{-\gamma}}{\log(1/\epsilon)}.$$
Replacing eps by log(1+eps) gives the same asymptotic for F_*-1<=eps; replacing by log(1+eps/a) gives it for S_*-a<=eps. No atom at a: probability of all B_p=0 is lim A(w)=0. The lower endpoint is an essential infimum, not a positive-mass atom. This argument uses no prime-complement correlations.

## 731–750. K746.1 — two-term Laplace expansion (internal candidate)

Let t=a*kappa and L(kappa)=E exp(-kappa S_*). We derive
$$L(\kappa)=\frac{2e^{-\gamma}e^{-t}}{\log t}
 \left(1-\frac{\gamma}{\log t}+o(1/\log t)\right),\qquad t=a\kappa\to\infty.$$
All limits refer to the model, not to an increasing cutoff in actual prime counts.

Set D(t)=E exp(-tV)=product_{p>2}(1-1/p+exp(-t b_p)/p), by independence and dominated convergence of finite products. Compare with E exp(-t(F_*-1)). Since e^v-1>=v, their difference is nonnegative. For 0<=v<=1 it is bounded by t(e^v-1-v)e^(-tv)<<t v^2 e^(-tv)<<1/t; for v>1 it is <=e^-t. Thus the difference is O(1/t), negligible even compared with log^-2 t. No replacement of F_* by V at an unjustified scale is made.

Compare log D(t) to log A(t):
$$J(t)=\sum_{2<p\le t}\log(1+e^{-t b_p}/(p-1))
+\sum_{p>t}\log(1-(1-e^{-t b_p})/p).$$
For fixed 0<eta<1<M, restrict first to eta*t<p<=M*t. Uniformly there b_p=1/p+O(1/p^2). Expanding the logs gives (with total error O_{eta,M}(1/t)) the sum of f(p/t)/t, where
$$f(u)=\begin{cases}e^{-1/u}/u&0<u\le1,\\-(1-e^{-1/u})/u&u>1.\end{cases}$$
By the PNT, the measures (log t)/t times the prime counting measure on p/t converge on fixed compact subintervals of (0,infinity) to Lebesgue measure. This follows for intervals from pi(bt)-pi(at)~(b-a)t/log t and then for bounded piecewise continuous functions by step-function approximation. Consequently log(t) times the compact contribution converges to the corresponding integral of f. The jump at u=1 is harmless; a possible prime exactly t contributes O(log t/t).

For p<=sqrt(t), use b_p>=1/(p-1) and sum over integers to obtain O(e^-sqrt(t) log t), before multiplication by log t. For sqrt(t)<p<=eta*t, dyadic intervals t/2^(j+1)<p<=t/2^j have at most O(t/(2^j log t)) primes (Chebyshev for p>=sqrt(t), and truncate the last interval), so the small-prime contribution times log t is at most O(sum_{j>=floor(log_2(1/eta))-1}exp(-2^j)), which vanishes as eta->0. For p>Mt, b_p<<1/p and |log(1-z)|<<z for z<=1/3; dyadic Chebyshev gives sum_{p>Mt} t/p^2<<1/(M log(Mt)). Thus its scaled contribution is O(1/M). First t->infinity at fixed eta,M, then eta->0,M->infinity. The integral is
$$\int_0^\infty f(u)du=\int_1^\infty e^{-v}dv/v-\int_0^1(1-e^{-v})dv/v=-\gamma.$$
For the last equality use Gamma'(1)=-gamma and integration by parts on [epsilon,R] of integral exp(-v)log(v)dv; the boundary and the integral through 1 cancel the logarithmic divergence. Hence J(t)=-gamma/log t+o(1/log t).

We need the strengthened Mertens estimate A(t)=2e^-gamma/log t*(1+o(1/log t)), not merely its first-order version. It follows from classical de la Vallee-Poussin PNT pi(x)=li(x)+O(x exp(-c sqrt(log x))). Partial summation of the prime reciprocal sum gives its difference from log log t and its limiting constant as O(exp(-c' sqrt(log t))) for some c'>0: the endpoint error is O(exp(-c sqrt(log t))) and the tail integral of exp(-c sqrt(log u))/u has the same weaker exponential form. The sum of log(1-1/p)+1/p has tail O(1/t), and Mertens identifies the resulting constant. Therefore A(t) has the claimed relative error. Exponentiating J(t) and incorporating the O(1/t) nonlinear replacement proves the two-term formula. In terms of log kappa the second coefficient in the bracket is -(gamma+log a). No RH or GRH used, but the complete analytical deduction is not independently refereed. Do not infer a quantitative bound on actual restricted zeros or an effective threshold from this expansion.

## 751–760. K756.1 — arithmetic shrinking threshold, and the transfer stop

For actual even N in X<N<=2X with X even, define V(N)=log F(N) with the immutable F(N)=product_{odd p|N}r_p. Fix 0<beta<1 and eps=(log X)^(-beta). Then the internal unconditional deduction gives
$$\frac{|\{N\in H\cap(X,2X]:V(N)\le\epsilon\}|}{|H\cap(X,2X]|}
\sim\frac{2e^{-\gamma}}{\beta\log\log X}.$$
This concerns the deterministic singular factor, not prime-pair counts. Proof: write N=2m, X/2<m<=X. For w=eps^-1 log^2(1/eps), the modulus Q_w=product_{2<p<=w}p has log Q_w=O(w)=o(log X) by Chebyshev. Hence the fraction of m in this interval coprime to Q_w differs from A(w)=phi(Q_w)/Q_w by O(Q_w/X)=X^(-1+o(1)), by counting full periods and one remainder at each end. The same holds for w'=1/eps. The necessary absence through w' follows from b_p>=1/(p-1). The mean tail sum_{p>w,p|m}b_p is <=sum_{w<p<=X}(1/(p-2))(1/p+O(1/X))=O(1/w+log X/X), using bounds over integers. Markov gives an error O(1/(eps*w)+log X/(X eps))=o(1/log(1/eps)). Sandwich as before. Removing even targets outside H changes either proportion by O(1/log X) by PNT for N-1 and N/2, negligible relative to 1/log log X. Same formula for F(N)-1<=eps follows by using log(1+eps) in the proof (asymptotically equivalent eps, same modulus bound). No uniform beta approaching 1 or endpoint beta=1 is claimed; this period-counting proof stops there.

Gate O761.1: C656.1 is a limit X->infinity for each fixed kappa under U_k for each fixed k. The large-kappa expansion takes a second limit in the model. It gives no joint limit kappa=kappa(X) tending to infinity, nor a relative approximation at the exponentially small scale e^(-a*kappa)/log kappa. A new quantitative uniform control of actual tuple counts and truncation in order would be necessary. Fixed finite deletion still changes the arithmetic model F(N) not at all, since F(N) uses actual integer divisibility, and can erase an actual target coefficient in the modified support. Hence the singular-factor law alone cannot certify pointwise prime-pair existence. Stop the transfer route; O78.1/O75.1/O441.1/O551.1/O611.1 remain open. No new signed exceptional exponent, effective bridge or actual Goldbach exception.

## 761–770. C769.1 — independent finite checks

C++ trial division of each m (exact integer factorization) vs Python Eratosthenes and multiplicative updates at all odd prime multiples. Compare unreduced exact numerator/denominator of F(2m) for m=1..100000, all 100000 rows. The dyadic subset 100000<N<=200000 has 50000 targets, 37643 in H. For rational thresholds 1+1/k verify that no odd prime p<k+2 divides a hit (strict inequality avoids the equality boundary); this is 250000 finite threshold evaluations, not a test of the shrinking-threshold asymptotic. Independent full enumeration of 512 subsets of odd primes through 29 vs direct product verifies six integer-t transforms E F_w^-t exactly; nine rational tail-mean checks. Numeric diagnostics only: 50-digit mpmath quadrature of the kernel agrees with -gamma within 1e-45, not interval certification; NumPy finite prime product through 2e6 gives scaled J(t) at three t, with a nonzero omitted tail (do not claim a numerical proof of convergence).

Exact stdout:
    k 4 tail 25442 H_tail 18498 necessary_rough 26666
    k 8 tail 21450 H_tail 15033 necessary_rough 22857
    k 16 tail 17488 H_tail 11553 necessary_rough 18053
    k 32 tail 15127 H_tail 9473 necessary_rough 15305
    k 64 tail 12481 H_tail 7138 necessary_rough 13131
    targets 100000 dyadic_targets 50000 H 37643 row_SHA256 d99a96e74b35ff2bb7f64d2178ce755bbda45a221af470d66a5be86b9946b86d
    integer_t 1 finite_log_Laplace 0.753446091270
    integer_t 2 finite_log_Laplace 0.623248419205
    integer_t 4 finite_log_Laplace 0.501796288701
    integer_t 8 finite_log_Laplace 0.416270431726
    integer_t 16 finite_log_Laplace 0.361732943502
    integer_t 32 finite_log_Laplace 0.331144341844
    states 512 transform_checks 6 tail_mean_checks 9
    kernel_integral -0.57721566490153286061
    t 100 scaled_log_correction_truncated -0.4504409062
    t 1000 scaled_log_correction_truncated -0.4616304787
    t 10000 scaled_log_correction_truncated -0.4801207936
    PASS: exact factor rows, necessary roughness, finite rational transforms; floating kernel diagnostic separate

C++ source blob 2b0b8c48d302fd80e2d267bfb618d5cbfa1e4695, SHA-256 5bfdda546f64d2aa851a86430fa97d3e2480fcff54a3680eede10e9c152e2b76; Python blob e6a5afd2dd0e3fef57d3ec5e424b8f771a6905e7, SHA-256 3e451eb72ad4c3c88d421ff41f6a2b3a4d1243390dae654b3cb6f4e15c48789b; stdout SHA-256 0dd5bfe73c6d4089844285dcff0f4aa56d98631524bb012136726054c1fc017c. Both remote Git hashes match local. Reproduce python results/stages701-800/verify_tail.py (NumPy, mpmath, g++ C++17 -O3 -Wall -Wextra -Werror). The C++ compiles in a temporary directory. Raw CSV digest only archived. No prime pair computation or new Goldbach verification.

## 771–780. Formal checkpoint

ThreeCaseSingularTail.lean blob e5444ecf67b710c341d8ff82c56bdb9802f11315; workflow blob d7e2c47b7e8b56ece1d3a94029053848a3297b10, source 689c24776b546062a47d58f1356f62b02e26601d. Observed SUCCESS run 46854396202, job 143367058253, all steps successful. Lean 4.36.0 (611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9), Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. Selected exact output (UTC):
    09:48:12.2609825 'ThreeCaseSingularTail.reciprocal_threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
    09:48:12.2610579 'ThreeCaseSingularTail.factor_mean' depends on axioms: [propext, Classical.choice, Quot.sound]
    09:48:12.6230507 PASS: two distinct elementary singular-tail statements, not an asymptotic proof.
F778.1: two new elementary local rational statements independently machine-certified. Aggregate 245+2+3+3+3+2+2=260 distinct explicit audits (259 theorems, one definition) across separate successful runs, not a unified 260-target run. No certification of the model limits or actual correlation. Historical modules unchanged.

## 781–800. Review, dispositions and next programme

Internal checks: exact minimum and normalization, no factor of two lost at prime 2, necessary versus sufficient absence, truncation tail mean, nonlinear replacement O(1/t), two compact/tail limits, strengthened Mertens error, integral sign, deterministic period size and removal of non-H targets. Independent exact finite checks and local formal components do not verify the full analytical theorems; no promotion to proved here before independent analytical review. No human peer review or release. Grouped windows: 701–710 novelty; 711–720 factorization; 721–730 lower tail; 731–740 nonlinear comparison; 741–750 Laplace asymptotic; 751–760 deterministic shrinking-threshold result and no-go transfer; 761–770 one finite experiment; 771–780 isolated formalization; 781–790 internal review; 791–800 integration. Dependent growing-kappa actual prime transfer not executed. Not 100 independent completed theorems. No main merge.

Next 801–900 NOT EXECUTED: investigate a genuinely quantitative finite-order Bonferroni bridge. The target is an explicit relative error bound for actual restricted zero density compared with L(kappa), based on finite factorial moments up to a specified growing order and an explicit estimate of the upper tail of S_*. First check literature and existing ledger; if the necessary correlation input remains absent, state precisely the conditional error budget and stop. No repeated fixed-k convergence proof or new universal assertion.
- 801–810: novelty gate for quantitative inclusion-exclusion and growing-order moment bounds.
- 811–820: exact even/odd Bonferroni brackets in terms of actual factorial moments.
- 821–830: model truncation error and upper-tail bounds for S_*.
- 831–840: optimize order against the rare-event scale e^(-a*kappa)/log kappa.
- 841–850: formulate the needed uniform correlation/prime-tuple error budget, distinguish absolute and relative precision.
- 851–860: conditional transfer or scoped stop, no assertion of the missing input.
- 861–870: independent exact finite checks of brackets and model moments.
- 871–880: formalize novel local inequalities only, observe actual CI.
- 881–890: independent review obligations, effectivity and deletion gate.
- 891–900: integrate actual results and skipped stages, Spanish PDF, plan 901–1000.

## Sources and access limits

Tao, Mertens' theorems (11 Dec 2013), Theorem 1 and discussion, full HTML text checked https://terrytao.wordpress.com/2013/12/11/mertens-theorems/ ; Encyclopedia of Mathematics, De la Vallee-Poussin theorem https://encyclopediaofmath.org/wiki/De_la_Vall%C3%A9e-Poussin_theorem (retrieved theorem statement); Kowalski, Averages of Euler products, Acta Arith. 148 (2011), arXiv:0805.4682 and author listing (metadata/extract, no full proof reviewed); Weingartner, The distribution functions of sigma(n)/n and n/phi(n), II (publisher search extract); Erdos, On the distribution function of additive functions (search extract); Diamond and Pintz, Oscillation of Mertens' product formula, DOI 10.5802/jtnb.687 (metadata/abstract). These are scope checks, not exhaustive novelty or third-party review. Classical Gamma derivative identity used with explicit integration-by-parts argument. Neither conjecture solved.
