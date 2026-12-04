# Stages 601–700 — prime-restricted tuple averages and conditional mixed Poisson law

Base 0a02ddc8bf141df7045a034d4a449e087b901658 (draft PR #48); descendant draft PR #49. L0–L2 support. Scoped novelty gate: read inherited LEDGER and Stage 600 report (blob 7712d028bb1ba1de0199b65aacba5d841138fd5f). K536.1 concerns fixed power cutoffs and K556.1 the second moment; neither supplies higher correlations at the critical window. Gallagher's conditional Poisson method and Kowalski's Euler-product averages and polynomial prime-pattern extensions are established precedents. Kuperberg studies singular-series averages over integer shifts including growing cardinalities. Their retrieved abstracts/extracts do not establish the specific prime-restricted average below; no exhaustive priority claim. First missing arithmetic input O611.1: uniformly controlled actual prime-complement tuple counts of each fixed order at the critical cutoff, or their signed aggregate version. Do not equate this with O75.1 or claim a pointwise proof. Budget five principal repository artifacts plus append-only ledger, one exact finite experiment (60 s reference timeout, actual overall wall time 6.18 s), one isolated strict Lean workflow. H and R retain original definitions; all universal obligations remain open.

## 601–620. Exact factorial moments and the missing hypothesis

Let X be a large even integer, y=floor(kappa log X log log X), fixed kappa>0, P=#odd primes <=y. Let N be uniformly sampled from the X/2 even integers in (X,2X]. For each fixed k>=1 define (R_y)_k=R_y(R_y-1)...(R_y-k+1), the falling factorial. Since y<X/2 eventually,
$$\mathbb E(R_y)_k=\frac2X\sum_{\mathbf p}^{*}
\#\{X<N\le2X:\ N-p_i\text{ prime for every }i\},$$
where the star denotes ordered distinct odd-prime tuples p_i<=y. The count on the right can include all integer N, because any odd N gives even complements exceeding 2. This is exact for sufficiently large X, without assuming independence. P/log X tends to kappa by PNT.

For a tuple let nu_l be the number of distinct residues p_i modulo prime l and let
$$\mathfrak S_k(\mathbf p)=\prod_\ell (1-\nu_\ell/\ell)(1-1/\ell)^{-k}.$$
If a local factor vanishes the product is zero; for distinct p_i and all l>y, nu_l=k, so the remaining product converges absolutely. At 2 the factor is 2^(k-1).

**Hypothesis U_k(kappa)**: for every fixed k>=1, uniformly over these actual distinct odd-prime tuples,
$$\#\{X<N\le2X:\ \forall i,\ N-p_i\text{ prime}\}
=X(\log X)^{-k}\mathfrak S_k(\mathbf p)+o_k(X(\log X)^{-k}).$$
The uniform absolute little-o may depend on fixed k,kappa, not on the tuple. A weaker sufficient hypothesis replaces it by a signed aggregate error o(X P^k/log^k X). This is a specified uniform Hardy–Littlewood-type input, not a theorem proved here or implied by RH/GRH. The MRT theorem used in Stage 600 does not cover this critical polylogarithmic shift range. U_1 follows from the ordinary PNT, but no unconditional all-k input is supplied. Under a fixed finite set of U_k only the corresponding moments are obtained, not the distribution.

## 621–640. K636.1 — candidate unconditional prime-restricted singular-series mean

For fixed k>=1 and y tending to infinity through real cutoffs, let P=#odd primes<=y and average uniformly over (P)_k ordered distinct odd-prime tuples. Define independent variables Y_l for odd primes:
$$Y_\ell=\begin{cases}\ell/(\ell-1)&\text{with probability }1/\ell,\\
1-1/(\ell-1)^2&\text{with probability }1-1/\ell.\end{cases}$$
Let m_l(k)=E Y_l^k. Then the internal derivation gives
$$\lim_{y\to\infty}\mathbb E_{\mathbf p}^{*}\mathfrak S_k(\mathbf p)
=2^{k-1}\prod_{\ell>2}m_\ell(k).$$
This is an unconditional candidate deduction using PNT in fixed progressions and Brun–Titchmarsh; full independent analytical review pending. It is not a prime-complement correlation estimate.

**Finite local averaging.** Fix w>=max(3,2k) before taking y->infinity. For the primorial through w the actual prime residues become equidistributed on units (PNT in fixed progressions); the finite primes dividing the modulus have vanishing relative mass. Sampling distinct primes rather than with replacement changes bounded finite-factor averages by O_{k,w}(1/P), since collision probability is O_k(1/P). CRT makes the unit residue choices independent across primes in the limit. For odd l, if a uniform target residue is 0, none of k independent uniform unit residues equals it. If the target residue is nonzero, each avoids it with probability (l-2)/(l-1). Thus the local expected unnormalized allowed fraction is
$$1/\ell+(1-1/\ell)((\ell-2)/(\ell-1))^k.$$
Multiplying by (1-1/l)^(-k) gives exactly m_l(k). At l=2 it gives the constant 2^(k-1), not 2^k. The latter factor arises only after averaging over even targets in the factorial-moment formula. This computation permits equal residues of distinct prime values.

**Uniform tail.** For l>2k all local factors are positive; write I_l=1 when some pair of tuple coordinates is congruent mod l. Taylor bounds on log(1-u) for 0<=u<=1/2 give
$$|\log[(1-\nu_\ell/\ell)(1-1/\ell)^{-k}]|\le C_k(\ell^{-2}+I_\ell/\ell).$$
Let L_w=sum_{l>w}(l^-2+I_l/l). For any pair of distinct uniform primes p,r, congruence modulo d forces both to be units mod d (a prime dividing d could only be congruent to itself among primes). For d<=sqrt(y), Brun–Titchmarsh and PNT therefore give probability O(1/phi(d)), with an absolute constant; d=1 trivial. Union over the fixed number of pairs gives E I_l=O_k(1/l) for l<=sqrt(y), l odd. By the triangle inequality in L2,
$$\left\|\sum_{w<\ell\le\sqrt y}I_\ell/\ell\right\|_2
\ll_k \sum_{n>w}n^{-3/2}\ll_k w^{-1/2}.$$
Every nonzero difference has at most two prime factors >sqrt(y), each contributing <=y^-1/2. For y sufficiently large relative to fixed w, this gives ||L_w||_2 <<_k w^-1/2 (including the deterministic l^-2 sum).

To control amplification, put
$$G(\mathbf p)=\prod_{i<j}\prod_{\substack{\ell>2k\\\ell\mid p_i-p_j}}(1+C'_k/\ell)$$
with C'_k large enough. Full and truncated singular series are both bounded by O_k(G), as the finitely many small factors are bounded and noncollision factors for l>2k are <=1 by Bernoulli's inequality. Alternatively the summable l^-2 factors can be absorbed in the constant. Show E G^2=O_k(1) by Holder over the finitely many pairs (k=1 is immediate). For each pair and each fixed power of its product, enlarge coefficients to 1+C/l. Expanding yields a sum of g(d) over squarefree divisors d of |p-r|, g(l)=C/l. For d<=sqrt(y) the mean is bounded by the convergent product sum_d g(d)/phi(d). For d>sqrt(y), g(d)<<_{C,eps}d^(-1+eps), tau(|p-r|)<<_eps y^eps by elementary divisor-product bounds; eps=1/8 gives O(y^-5/16) uniformly. Thus the fixed moments of the pair product are bounded independently of y, and the same holds for G^2. The pair marginal of the distinct uniform k-tuple is the uniform distinct pair law, so no independence of pairs is assumed.

If a small factor vanishes, full and truncated products both vanish for w>=2k. Otherwise the mean value bound for the exponential, |exp(a)-exp(b)|<=max(exp(a),exp(b))*|a-b|, and the log estimate give
$$\mathbb E_{\mathbf p}^{*}|\mathfrak S_k-\mathfrak S_{k,w}|
\ll_k \mathbb E(G L_w)\ll_k w^{-1/2}$$
for all sufficiently large y with w<=sqrt(y). This justifies first taking y->infinity at fixed w, then w->infinity. For fixed k, m_l(k)=1+O_k(l^-3), using E(Y_l-1)=0, E(Y_l-1)^2=(l-1)^-3 and bounded Taylor remainder, so the local moment product converges. No growing-k estimate or quantitative joint limit claimed. This tail proof is a new bounded component in the ledger, not a claim of priority in the literature.

## 641–650. K646.1 — model construction and moment determinacy

Let S_* = 2 product_{l>2}Y_l on the countable independent product probability space. Since E|Y_l-1|=2/[l(l-1)], the sum of absolute deviations is almost surely finite; all Y_l positive and the product converges almost surely to a positive random variable. In fact S_*>=2C2, where C2=product_{l>2}(1-1/(l-1)^2). For any fixed integer k>=1 the finite products have bounded 2k moments (convergent local products), hence uniform integrability of their kth powers, giving E S_*^k=2^k product m_l(k). In particular E S_*=2, E S_*^2=4K with K=product_{l>2}(1+(l-1)^-3)>1, matching the prior second-moment factor.

Moment determinacy is not assumed. For integer k>=2, the small-prime product through l<=2k has S factor at most 2 product_{3<=n<=2k}n/(n-1)=2k. For l>2k, Taylor around 1 with E(Y_l-1)=0 gives m_l(k)<=1+C k^2/(l-1)^3: the second derivative of u^k on the local interval is bounded by C k^2, because k/(l-1)<=1. The sum of the tail terms is O(1) uniformly in k. Consequently E S_*^k<=(C_0 k)^k for an absolute C_0. Since k! >= (k/e)^k, the exponential moment E exp(t S_*) is finite for some t>0 by monotone convergence of the nonnegative Taylor series. A mixed Poisson variable Z with conditional law Poisson(kappa S_*) has mgf E exp(kappa S_*(exp(t)-1)), finite in a neighborhood of zero. It is determined by its ordinary moments. Its factorial moments are kappa^k E S_*^k. Local centered third and fourth moments are (l-2)/(l-1)^5 and (l^2-3l+3)/(l-1)^7, respectively; the supplementary Lean audit only concerns these two rational identities.

## 651–660. C656.1 — conditional distribution and model zero bounds

Assume U_k(kappa) for every fixed k. The exact factorial expansion, P/log X->kappa and K636.1 imply E(R_y)_k -> kappa^k E S_*^k. Ordinary moments are finite linear combinations of falling-factorial moments (Stirling numbers). Their convergence, the tightness supplied by the bounded first moment, and moment determinacy of Z imply R_y converges in distribution to Z by the method of moments (alternatively take a weak subsequence and use the bounded higher moments for uniform integrability). For each integer j>=0,
$$\Pr(R_y=j)\longrightarrow \mathbb E\left[e^{-\kappa S_*}(\kappa S_*)^j/j!\right].$$
Use half-integer CDF cut points, not continuity at the atoms. The limit also holds on H intersect (X,2X], since its complement among even targets has relative density O(1/log X). For the moving cutoff floor(kappa log N log log N), sandwich CDFs between fixed block cutoffs kappa-epsilon and kappa+epsilon, then epsilon->0, using continuity of the model probabilities in kappa by dominated convergence. This step assumes U_k for every such fixed kappa (or one uniform version up to a slightly larger constant). For global density through Z, sum dyadic blocks and bound the short initial range; the same limit follows. These are conditional statements for actual restricted counts, not a probability assertion for one target or for the unrestricted Goldbach count.

The zero limit is L(kappa)=E exp(-kappa S_*), strictly between exp(-2kappa) and 1 and at most exp(-2C2 kappa). Strict lower follows from strict Jensen and Var S_*>0. Thus the critical-window prediction is not a simple Poisson with mean 2kappa. Its positive zero fraction is compatible with every unrestricted target being representable.

A rigorous model-only enclosure: S_w=2 product_{2<l<=w}Y_l. The tail has mean 1 and is independent of S_w. Thus E(S_*-S_w)^2=4K_w (K/K_w-1). For integer w>=3, log(K/K_w)<=sum_{n>w}(n-1)^-3<=1/[2(w-1)^2] and K_w<=exp(sum_{n>=2}n^-3)<=exp(1/2)<2. Since exp(u)-1<=2u for 0<=u<=1/2, E(S_*-S_w)^2<=8/(w-1)^2. Conditional Jensen gives E exp(-kappa S_*)>=E exp(-kappa S_w). Taylor's theorem on the positive half-line with second derivative at most kappa^2 gives the upper difference <=(kappa^2/2) E(S_*-S_w)^2, because the conditional linear term has mean zero. Hence
$$0\le L(\kappa)-\mathbb E e^{-\kappa S_w}\le 4\kappa^2/(w-1)^2.$$
At w=29, enumerate 512 states with exact rational weights. Taylor polynomials of odd degree 79 and even degree 80 bound exp(-t) for all t>=0 by the sign of the Lagrange remainder. Exact rational brackets for the finite expectation differ by <10^-18 for kappa=1/2,1,2. Add the above tail error and round outwards to 8 decimals:
- kappa=1/2: [0.39291133,0.39418685]
- kappa=1: [0.17023117,0.17533322]
- kappa=2: [0.03715401,0.05756219]
These are rigorous rational enclosures conditional only on the stated elementary model-tail proof (full analytic independent review pending), not measured or established limiting frequencies of genuine primes. The finite rational checks themselves are exact; finite approximations are not an unconditional Poisson law.

Gate O611.1/G660.1: the needed uniform or averaged prime-tuple hypothesis is open as used here. No actual critical-window limiting law proved unconditionally. No effective threshold or universal positive lower count. Fixed finite deletion of primes can erase all pairs at one target, yet on late dyadic blocks its effect on R_y occurs only when a deleted small prime has a prime complement, on O(d X/log X) targets for fixed d by PNT. Thus limiting distributions are unchanged in this modified-support class; under bounded higher moments the factorial moments are unchanged by Cauchy and uniform integrability as well. This illustrates the precise deletion-stable scope, not a counterexample to Goldbach. Do not repeat O75.1, O441.1 or O551.1 as a new pointwise attack.

## 661–670. C669.1 — exact independent computation

C++ linear least-prime-factor sieve/direct restricted scan vs Python Eratosthenes and shifted prime masks. Three disjoint blocks (10000,20000], (50000,100000], (200000,400000], block cutoffs 24,48,96. 130000 distinct even targets, H=98544, every restricted count compared. Independently compare sum binom(R_y,k) with packed-mask intersections for k=1,2,3 (2608 intersections). Verify actual distinct prime tuple CRT identity for wheels 30,210,2310, cutoffs 31,61,97, k=1..4 (36 fixtures; 49644 tuple instances). Sum over tuples product(l-nu_l) equals sum over even residues binom(number of eligible small primes,k); this includes actual primes dividing wheel and does not assume unit equidistribution at finite cutoff. Independent local enumeration of unit-residue tuples for l=3,5,7,11,13, k=1..5 verifies local moment formula (25 fixtures,393318 unit tuple instances). Exact Fraction rational finite Laplace brackets and moments at w=29. No approximate primality, no test of the all-k correlation hypothesis, no extension of contiguous Goldbach verification.

Exact stdout:
    block 10000 20000 cutoff 24 P 8 H 3487 H_zeros 401 binomial_moments [8246, 5402, 1809]
    block 50000 100000 cutoff 48 P 14 H 18465 H_zeros 922 binomial_moments [62434, 71475, 50552]
    block 200000 400000 cutoff 96 P 23 H 76592 H_zeros 1447 binomial_moments [365133, 667310, 821184]
    kappa 1/2 finite_laplace 0.3929113373 rigorous_full_bracket 0.39291133 0.39418685
    kappa 1 finite_laplace 0.1702311765 rigorous_full_bracket 0.17023117 0.17533322
    kappa 2 finite_laplace 0.0371540180 rigorous_full_bracket 0.03715401 0.05756219
    targets 130000 H 98544 intersections 2608 CRT_fixtures 36 CRT_tuple_instances 49644 local_fixtures 25 unit_tuple_instances 393318 laplace_states 512
    row_SHA256 5a53d36953895c34505b2bc709666287b368cf7cc8504f8986a39006f151ec20
    PASS: independent exact counts, tuple intersections, CRT, local moments and rational brackets

[tuple_reference.cpp](tuple_reference.cpp) blob 01582a781a5bd911aee5d006015582e86f4b6a5a SHA-256 203306d36644a099cccccf6e64d63f70217a6cdf4278254078c816b2f7c1744b. [verify_tuples.py](verify_tuples.py) blob 206194ea3465b5977fd341633b4840c14dfdef42 SHA-256 c191ee9084557d87a79c776eae418022b83ecb6bf8e6a94922c0b893e11a08a3. Local stdout SHA-256 d137dbcb8cd9a0cf0d0698659c360554818007f23fbe45c72e2a1d1347bf8649. Both local source Git hashes matched remote readback. Run python results/stages601-700/verify_tuples.py (requires NumPy, g++, C++17 -O3 -Wall -Wextra -Werror); C++ reference compiles in temporary directory. Actual wall time 6.18 s, not performance claim. Raw rows digest archived, not CSV. The reported counts refer to restricted pairs and do not compute full R.

## 671–680. Formalization checkpoint

[ThreeCaseHigherMoments.lean](ThreeCaseHigherMoments.lean) blob d6581e27dcc1fea44caf70ee6b57851ff9f839f5; pinned workflow blob be25a9baaa771c2cd292c0b49a0d83bafc4b8566, source 8eea810c3ce224dfdc00f83ea78984ad8f0688f1. Observed SUCCESS run 46848326863, job 143346229474, all steps successful. Lean 4.36.0 (611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9), Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. Selected exact output (UTC):
    09:12:07.1790554 'ThreeCaseHigherMoments.local_centered_third' depends on axioms: [propext, Classical.choice, Quot.sound]
    09:12:07.1814749 'ThreeCaseHigherMoments.local_centered_fourth' depends on axioms: [propext, Classical.choice, Quot.sound]
    09:12:07.4370829 PASS: two distinct local higher moment identities, not a prime-tuple limit proof.
F678.1: two new local rational identities independently machine-certified. Aggregate 245+2+3+3+3+2=258 distinct explicit audits (257 theorems, one definition) across separate successful runs, not a unified 258-target run. Neither tuple Euler-product tail nor moment determinacy nor conditional distribution formally certified. No historical module changed.

## 681–700. Scope, stop decision and next programme

Internal checks: even-target factor, uniform absolute versus relative error, unit residue collisions, CRT fixed wheel before y, pair marginals and Holder, log tail L2, product uniform integrability, finite exponential moment, half-integer CDF, moving-cutoff hypothesis for nearby kappa and H transfer. Full independent analytic review of K636.1/K646.1/C656.1 remains pending. Numerical rational Taylor and finite tuple checks do not prove these universal-in-order analytic arguments. No human acceptance of Papers I and II, no threshold or signed exceptional exponent. Stage windows: 601–610 scoped literature/ledger gate; 611–620 exact expansion and hypothesis; 621–630 finite local moments; 631–640 candidate uniform tail; 641–650 model and determinacy; 651–660 conditional distribution/model enclosure and stop (unconditional tuple proof not executed after missing hypothesis identified); 661–670 one independent experiment; 671–680 local formalization only; 681–690 internal review and parity gate, not independent analytic review; 691–700 integration and plan. Not 100 completed individual theorems. Five principal artifacts plus ledger delta. No main merge or publication.

Next block 701–800, NOT EXECUTED: a bounded question about the lower tail of the random singular factor and the large-kappa behavior of L(kappa), with unconditional model/deterministic-arithmetic distinctions. This is not a growing-kappa theorem for actual restricted counts. Before attempting, check existing literature on distribution of multiplicative functions and singular series; if a result is already known, cite it and derive only a nonduplicate consequence.
- 701–710: novelty gate for lower-tail and Laplace asymptotics; define first missing precise model theorem.
- 711–720: factor the minimum 2C2 from S_*, express the remainder as an independent prime-divisibility product.
- 721–730: derive small-factor absence probabilities using Mertens' product, with parameter order fixed.
- 731–740: bound the conditional tail beyond the wheel and seek a matching Laplace lower estimate.
- 741–750: upper estimate by separating small-prime divisibility events; check sharpness and constants.
- 751–760: distinguish iterated model limits from a growing cutoff for actual N; specify new uniform tuple hypothesis if needed, otherwise stop transfer.
- 761–770: independent exact finite model enclosures and deterministic singular-factor checks.
- 771–780: formalize novel elementary components and observe actual strict CI.
- 781–790: internal/external review, effective bounds, deletion gate, first missing arithmetic input.
- 791–800: integrate actual results and skipped stages, Spanish PDF, plan 801–900.

## Sources and access limits

Gallagher, On the distribution of primes in short intervals, Mathematika 23 (1976), 4–9, DOI 10.1112/S0025579300016442, publisher search extract (conditional Poisson via uniform tuple conjecture); Kuperberg, Sums of singular series with large sets and the tail of the distribution of primes, QJM 74 (2023), DOI 10.1093/qmath/haad030, publisher extract and arXiv:2210.09775 abstract, direct DOI reopen failed; Kowalski, Averages of Euler products, distribution of singular series and the ubiquity of Poisson distribution, Acta Arith. 148 (2011), 153–187, https://arxiv.org/abs/0805.4682 and publisher metadata, abstract concerns integer tuples and conditional general polynomial patterns; full text not independently inspected. Classical PNT in fixed APs and Brun–Titchmarsh used as in Stage 600. Prior MRT scope inherited, not reopened in this block. Related recent arXiv:2609.33692 abstract screened (ordinary short intervals, uniform HL). No experimental preprint accepted as established theorem. No exhaustive novelty claim, no universal existence proof. O78.1/O75.1/O441.1/O551.1/O611.1 remain open.
