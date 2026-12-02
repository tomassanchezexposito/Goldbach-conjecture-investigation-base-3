# Stages 801–900 — high model moments and a quantitative Bonferroni transfer gate

Base b441542b33c86230b956e8952620e39a4cb8dbda (draft PR #50); descendant draft PR #51. L0–L2 support, not a universal proof. Novelty gate: read inherited LEDGER and Stage 800 report (blob 8c476691f29572f1742c8fd6bf79b3f2d64a23d1). K646.1 provides a coarse (C m)^m moment bound and moment determinacy; K746.1 concerns the lower tail/Laplace expansion; C656.1 is fixed-kappa conditional convergence. Do not repeat these as new. First missing bounded model result: sharp leading high-moment scale and the order/error budget of ordinary consecutive Bonferroni brackets. First missing arithmetic input O761.1: uniform growing-order prime-tuple transfer at the relative zero-probability scale. Classical Bonferroni inequalities are known. Related large-value distribution studies (Weingartner for n/phi(n), Kowalski for tuple singular series, Kuperberg for growing integer-shift sets) screened; no exhaustive priority claim. None of the consulted source statements supplies the needed growing-order prime-restricted correlation. Budget five principal repository artifacts plus append-only ledger delta; one finite exact experiment with 30 s reference subprocess timeout, actual overall wall time 2.57 s; one isolated formal workflow. H and R retain original definitions, both conjectures remain open.

## 801–820. Exact finite-order brackets (known) and their transfer

For large even X let N be uniform among even targets X<N<=2X; 3<=y<=X/4, P=#odd primes<=y and mu=P/log X. The nonnegative integer R=R_y(N) counts distinct unordered prime pairs p<q with p<=y (2 contributes zero). Use this exact mu, not an asymptotically equivalent parameter. Define a_j=E binom(R,j), a_0=1. For any integer r>=1 and m>=0,
$$\sum_{j=0}^m(-1)^j\binom rj=(-1)^m\binom{r-1}m,$$
with binom(n,j)=0 for j>n>=0; for r=0 the sum is 1. This follows by Pascal telescoping. Thus T_m=sum_{j=0}^m(-1)^j a_j is an upper bound for P(R=0) at even m and a lower bound at odd m. For m>=1 the interval with endpoints T_m,T_(m-1) has width a_m. No nonnegativity or monotonicity of the partial sums themselves is assumed.

Use the Stage 700 model S_*=2 product_{p>2}Y_p, independent Y_p=p/(p-1) with probability 1/p, otherwise 1-1/(p-1)^2. Write a=2C2 and L(mu)=E exp(-mu S_*). For the mixed Poisson variable Z of intensity mu S_* the binomial moments are b_j=mu^j E S_*^j/j!, b_0=1. Let
$$E_m=\sum_{j=1}^m |a_j-b_j|.$$
Apply the same two brackets to R and Z. Corresponding endpoints differ by at most E_m, and the model interval has width b_m. The local interval comparison yields the exact inequality
$$|\Pr(R=0)-L(\mu)|\le E_m+b_m.$$
This holds for every finite m>=1 (including m>P using zero binomial moments), every actual cutoff in the stated domain, and any mu>=0 if the model moments are formed with that mu. The useful transfer will use mu=P/log X. This is a finite-order conditional error criterion, not an asymptotic prime correlation theorem. Signed alternating partial errors can replace the l1 sum if independently controlled at both adjacent endpoints.

## 821–830. K826.1 — high moments and upper-tail scale (internal candidates)

Let M(u)=product_{prime p<=u}(1-1/p)^(-1). For integer m>=2,
$$\mathbb E S_*^m\le 2 M(2m)^m,\qquad
(\mathbb E S_*^m)^{1/m}\sim e^\gamma\log m.$$
Proof: the factor from primes p<=2m, including the initial 2, is at most M(2m). The remaining local variables have mean 1 and variance (p-1)^(-3). These identities follow directly from the two values and probabilities, and also occur in K646.1. On the interval between the two possible Y_p values, the second derivative of u^m is at most m(m-1)(1+1/(p-1))^(m-2)<=m^2 exp(1/2)<2m^2 when p>2m. Taylor about 1, averaging the linear term to zero, gives
$$1\le \mathbb E Y_p^m\le1+\frac{m^2}{(p-1)^3}.$$
Hence the product of those means is at most exp(m^2 sum_{n>=2m}n^-3)<=exp(m^2/[2(2m-1)^2])<2. Independence and uniform integrability of each fixed power (K646.1, or Fatou for the upper bound) give the asserted explicit upper moment bound. It also holds for m=1, by E S_*=2. Mertens yields limsup of the root divided by log m at most e^gamma.

For the lower bound choose w=m/(log m)^2. The event that every odd prime through w takes its larger local value has probability exp(-sum_{2<p<=w}log p)>=exp(-C w) by Chebyshev (or PNT). On this event S_*>=M(w) product_{p>w}(1-1/(p-1)^2)=(1-o(1))M(w). The mth root of the probability tends to 1, and M(w)~e^gamma log m. This proves the claimed matching leading scale. No uniform error of the root at order 1/log m is asserted. This improves the *scope* of the previous coarse moment bound, not a priority claim.

As a consequence, the candidate upper-tail scale is
$$\lim_{s\to\infty}\frac{\log\log(1/\Pr(S_*>s))}{s}=e^{-\gamma}.$$
For fixed 0<eta<1 take m=floor(exp((1-eta)s/e^gamma)). The root asymptotic and Markov bound give Pr(S_*>s)<=(1-eta/2)^m for all sufficiently large s, hence liminf of the ratio >=(1-eta)e^-gamma. For the other direction select all odd primes through w=exp((1+eta)s/e^gamma), as above; then S_*>s eventually, with probability at least exp(-Cw). This gives limsup <=(1+eta)e^-gamma. Let eta decrease to zero. The double-log scale is all that is proved in this internal derivation; not a precise tail constant inside the exponential, not a theorem about actual restricted counts. No model upper tail at finite numerical threshold computed. Weingartner's related result concerns other multiplicative functions; not invoked as a proof of this formula.

## 831–840. K836.1 — scale of consecutive model brackets

For mu tending to infinity and integers m=m(mu) with m/(mu log mu)->c in (0,infinity), Stirling and K826.1 give
$$b_m^{1/m}=\frac{\mu (\mathbb E S_*^m)^{1/m}}{(m!)^{1/m}}
\longrightarrow\frac{e^{1+\gamma}}c.$$
Thus if c>e^(1+gamma), b_m=exp(-Theta(m)) and b_m/L(mu)->0 even using the elementary Jensen lower bound L(mu)>=e^(-2mu). This is a sufficient order for the raw adjacent Bonferroni model interval to have negligible relative width. If c<e^(1+gamma), its width b_m grows without bound, so these adjacent raw brackets cannot certify a small relative width, even with exact model moments. One can clip the interval to [0,1], but a large raw width is not a small-width certificate; no claim that all other moment bounds or polynomial majorants fail. No conclusion at c=e^(1+gamma); no optimum over general polynomials or moment inversion asserted. The constant e^(1+gamma) is approximately 4.8415, only a numerical illustration. This argument uses only leading high moments and Jensen, so does not require the pending two-term K746.1.

The exact finite upper bound also gives a computable sufficient test b_m<=2(mu M(2m))^m/m!, for m>=1. It is not a uniform estimate for the actual factorial moments. Combining the width bound with the exact transfer proves the following conditional implication: along any sequence X->infinity with mu->infinity, m/(mu log mu)->c>e^(1+gamma), if E_m=o(L(mu)), then Pr(R_y=0)/L(mu)->1. By K746.1 the target error scale is e^(-a mu)/log mu up to a constant; using o(e^(-2mu)) is a stronger sufficient premise that does not need K746.1. No interchange of a fixed-kappa limit and growing-kappa limit.

## 841–850. C846.1/O851.1 — explicit arithmetic error budget

Let S_j(p_1,...,p_j)=product_l (1-nu_l/l)(1-1/l)^(-j) be the usual prime-tuple series as in Stage 700. For each ordered distinct tuple of odd primes <=y let C_X(tuple) be the actual count of integers X<N<=2X with all complements prime. Odd targets contribute zero since the complements exceed 2. For each 1<=j<=m<=P, define
$$D_j=\frac2{P^j}\sum_{\mathbf p}^{*}S_j(\mathbf p),\quad
U_j=\frac2{Xj!}\sum_{\mathbf p}^{*}|C_X(\mathbf p)-X(\log X)^{-j}S_j(\mathbf p)|.$$
The exact factorial expansion (Stage 700) yields
$$|a_j-b_j|\le U_j+\frac{\mu^j}{j!}|D_j-\mathbb E S_*^j|.$$
The factor 2 accounts for even targets, and D_j uses P^j not (P)_j, so this discrepancy includes the finite-population correction. The sufficient quantitative premise is the sum of these right sides for j<=m=o(L(mu)). This requires both a growing-order correlation error and a growing-order tuple singular-series average with relative accuracy appropriate to the zero scale. K636.1 at fixed j does not supply it. If individual tuple errors are <=X(log X)^(-j) eps_j, then U_j<=2 mu^j eps_j/j!. This is a sufficient, not necessary, absolute-error budget; signed cancellation may help but would require its own proof.

For example, if actual binomial moments have relative errors |a_j-b_j|<=rho b_j for all 1<=j<=m, the sum is bounded by 2 rho exp(mu M(2m)), since M is increasing and the explicit high-moment bound applies at each order. It suffices that rho=o(L(mu) exp(-mu M(2m))). This illustrates cancellation sensitivity; small fixed relative moment errors do not imply small relative zero-density error. It does not assert such errors are available. The arithmetic domain requires y<=X/4, m<=P for these nonempty tuple hypotheses; no specific effective X threshold or theorem of uniform errors supplied. The correlation hypothesis of the previous block is only fixed order and cannot be invoked for this growing m.

Parameter calibration: using K746.1, if mu,kappa->infinity, mu/kappa->1 and mu-kappa->d finite, then L(mu)/L(kappa)->exp(-a d). Thus mere relative equivalence mu~kappa is not sufficient for replacing L(mu) by L(kappa). One may define the cutoff by the P=floor(kappa log X)-th odd prime, when it is <=X/4, which gives |mu-kappa|<=1/log X. This changes the definition of the cutoff sequence, not primality or H. No unquantified PNT replacement is used at the exponentially small target scale. In passing from even targets to H, for any event the absolute difference of proportions is at most Pr(N not in H)=O(1/log X) by PNT. Under K746.1 this is o(L(mu)) if mu->infinity and mu<=d log log X for a fixed d<1/a. A sufficient condition independent of K746.1 is d<1/2 via Jensen. Outside such a regime the simple removal estimate alone need not suffice; analyze H-specific moments instead. No claim for actual growing-mu law without the new hypothesis.

## 851–860. Finite information obstruction and stop

A856.1 (exact elementary deduction, independently tested finite cases): for each integer m>=1 let two laws on {0,...,m} have weights binom(m,r)/2^(m-1) restricted to even r and odd r respectively. Each is a probability law by the binomial theorem. For every j<m their binomial moments agree, since the signed difference is proportional to
$$\sum_{r=j}^m(-1)^r\binom mr\binom rj
=(-1)^j\binom mj(1-1)^{m-j}=0.$$
Yet their zero probabilities differ by 2^(1-m). Hence knowing finitely many exact moments does not in general determine the mass at zero, even on a finite support. Any estimator based solely on these shared moments has worst-case absolute error >=2^-m for this pair. This is a generic finite-information countermodel, not a construction of actual prime distributions with the model's moments and not an optimality result for model-specific moment methods.

O851.1 remains missing. Fixed finite target-killing deletions preserve fixed-order limiting moment data under the bounds of Stage 700; arithmetic F(N) remains unchanged. This does not establish invariance at the much stronger growing-order relative error scale. A finite deletion of d primes can affect counts on O(d X/log X) late-block targets (as small summands); thus its effect on zero proportion is negligible relative to L(mu) in the restricted d_log<1/a regime above, but can erase a fixed target in the enlarged support model. The distribution/average result cannot be converted to a universal theorem. G860.1: stop the actual growing-order transfer at its explicit missing arithmetic input; no independent prime-specific correlation proof obtained, no dependent direct proof attempted. O78.1/O75.1/O441.1/O551.1/O611.1/O761.1 remain open. No new signed exceptional exponent, effective bridge or actual Goldbach exception. No claim of two failed independent proofs when no justified novel input passed the gate.

## 861–870. C869.1 — independent exact finite experiment

C++ linear least-prime-factor sieve/direct restricted scan vs Python Eratosthenes and shifted prime masks. Two disjoint dyadic intervals (10000,20000] at y=64 and (100000,200000] at y=128. 55000 distinct even targets, H=41130, every restricted count compared. On all even targets and H separately, compare histogram-computed alternating binomial sums at every order through P against the closed form with binom(r-1,m), adjacent width and final exact zero count: 98 bracket instances. Independently enumerate 16641 (r,m) pairs in [0,128]^2, direct alternating sum vs closed form. Check parity-binomial construction m=1..64, 2080 matching lower-order binomial moments. Exact Fraction enumeration over 512 states (odd primes through 29) vs product of local moments at m=1..64, plus finite explicit moment upper bound and 310 exact rational local Taylor-bound fixtures (m in {2,3,4,8,16,32,64}, primes 2m<p<=257). These verify components, not asymptotic high moments or the full conditional prime transfer. No probabilistic primality; full R not computed; no extension of contiguous Goldbach verification.

Exact stdout:
    block 10000 20000 cutoff 64 scope even targets 5000 zeros 74 max_count 10 orders 18
    block 10000 20000 cutoff 64 scope H targets 3487 zeros 43 max_count 10 orders 18
    block 100000 200000 cutoff 128 scope even targets 50000 zeros 240 max_count 19 orders 31
    block 100000 200000 cutoff 128 scope H targets 37643 zeros 154 max_count 18 orders 31
    targets 55000 H 41130 actual_brackets 98 integer_fixtures 16641 adversarial_distributions 64 matching_moments 2080
    states 512 moment_checks 64 local_tail_checks 310 row_SHA256 feaa43dabda0acababd71edf6a5d3de4e0270b50a897065c27586a87a219710c
    PASS: independent exact counts and rational finite Bonferroni/moment checks

[bonferroni_reference.cpp](bonferroni_reference.cpp) blob bafa587665e713a28f33e3eee9f19e7ed88bfafe SHA-256 f8f13c9261b552b35b5ac9d70c71f2d6d64666cf77a50caa6eb5644435716a61; [verify_bonferroni.py](verify_bonferroni.py) blob 488264aad59e685bbaaa2246c7d1d5394c5640df SHA-256 66232f331d8b5543df76787b012dd6a59c67c2c1964dbe0c5b01157154ac61b4; local stdout SHA-256 9ed45cdd92741feac9b5758ca82f8068e8ca15613f6d0205ab3c28f964ce4a73. Remote source Git hashes match local. Reproduce python results/stages801-900/verify_bonferroni.py, requires NumPy and g++ C++17 -O3 -Wall -Wextra -Werror. Reference compiles in temporary directory; generated CSV digest archived. Actual wall time 2.57 s, not performance claim.

## 871–880. Formalization checkpoint

[ThreeCaseBonferroni.lean](ThreeCaseBonferroni.lean) blob 67a73c33bb2337be6248a096962f1b27d8a25aac; workflow blob 9d17ef2d503b99e4e65264b331b59f951087ecf3, source 16dd07bf956d5e68c5b8ceb79e90973dbbb4dded. Observed SUCCESS run 46856102916, job 143372945504, all steps successful. Lean 4.36.0 (611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9), Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. Selected exact output (UTC):
    09:58:03.9782892 'ThreeCaseBonferroni.interval_transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
    09:58:03.9783629 'ThreeCaseBonferroni.interval_radius' depends on axioms: [propext, Classical.choice, Quot.sound]
    09:58:04.1617945 PASS: two distinct interval statements, not a prime-moment theorem.
F878.1: two elementary real inequalities independently machine-certified. Aggregate 245+2+3+3+3+2+2+2=262 distinct explicit audits (261 theorems, one definition) across separate successful runs, not a unified 262-target run. No certification of the full combinatorial formula, high-moment asymptotic, prime-tuple estimate or conditional transfer hypotheses. Historical modules unchanged.

## 881–900. Review, dispositions and next programme

Internal checks: exact P normalization, finite-population factor, parity and diagonal, Jensen lower bound, Taylor derivative for p>2m, infinite-product moment justification, all-small-factor event and Mertens constant, two-sided double-log tail, Stirling width threshold, H transfer and parameter precision. Full independent analytic review of K826.1/K836.1/C846.1 remains pending; finite checks and local formal statements do not certify them. No human peer review of Papers I and II, no effective global threshold, no main merge or publication. Grouped windows: 801–810 novelty gate; 811–820 known exact brackets and error bridge; 821–830 high moment and upper-tail candidates; 831–840 width threshold; 841–850 exact error budget; 851–860 information countermodel and stop (actual growing-order correlation proof not executed after missing input identified); 861–870 one exact independent experiment; 871–880 local formalization only; 881–890 internal review and parity gate, not independent analytical review; 891–900 integration and plan. Not 100 independently completed theorems. Five principal artifacts plus ledger delta.

Next 901–1000 NOT EXECUTED: consider stratified moment bounds and alternative polynomial certificates for zero probability. The raw adjacent-bracket order scale in K836.1 is not an optimum over polynomial majorants/minorants. Investigate whether conditioning on deterministic F(N) in fixed or growing residue strata can reduce the required moment order while controlling all discarded contributions. First check existing literature and ledger on moment problems, improved Bonferroni inequalities and conditional singular-series moments; no repetition of O851.1 as a new proof.
- 901–910: novelty gate for polynomial moment bounds and residue-stratified transfer.
- 911–920: exact majorant/minorant problem on nonnegative integers; characterize the necessary inequalities.
- 921–930: model conditional moments and tail bounds on singular-factor strata.
- 931–940: candidate reduced-order certificates, with all strata and exceptional contributions included.
- 941–950: precise arithmetic conditional-moment error budgets and finite-population corrections.
- 951–960: conditional consequences or stop at the missing input; no unsupported transfer.
- 961–970: independent exact finite polynomial/stratum checks and adverse examples.
- 971–980: formalize novel local inequalities only and observe actual CI.
- 981–990: independent review obligations, effectivity and deletion gate.
- 991–1000: integrate actual results and skipped stages, Spanish PDF, plan 1001–1100.

## Sources and access limits

Encyclopedia of Mathematics, Bonferroni inequalities, retrieved full HTML statement (a1)–(a4) and discussion of accumulation of error: https://encyclopediaofmath.org/wiki/Bonferroni_inequalities . The elementary identity is reproved here; broader improved inequalities not surveyed exhaustively. Tao, Mertens' theorems, https://terrytao.wordpress.com/2013/12/11/mertens-theorems/ (search extract with product asymptotic; inherited classical result); Weingartner, The distribution functions of sigma(n)/n and n/phi(n), II, arXiv:1011.4262, https://arxiv.org/abs/1011.4262 (abstract/metadata; not full proof); Kowalski, Averages of Euler products, Acta Arith. 148 (2011), https://arxiv.org/abs/0805.4682 (abstract and publisher metadata); Kuperberg, Sums of singular series with large sets and the tail of the distribution of primes, QJM 74 (2023), https://doi.org/10.1093/qmath/haad030 and arXiv:2210.09775 (publisher abstract and arXiv abstract; concerns integer shifts, conditional results). No full literature priority claim, no unverified recent preprint adopted as established proof. Neither conjecture solved.
