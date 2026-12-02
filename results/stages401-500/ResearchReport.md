# Stages 401–500 — restricted prime summands, genuine gap obstruction, and density window

Base 31d9b45c1831876629d8ee8b9a5163e40d2f8a0f, draft PR #46; descendant draft PR #47. L0–L3 support to bounded L4. Novelty gate: searched inherited LEDGER and reopened formalization/ThreeCaseObstruction.lean (blob b83bde96ab43072ef3d2e37f24a1c72b9afca2da), whose Stage 81 factorial-square and bounded-summand obstruction already covers every fixed finite cutoff. Do not count this as new. Stage 63 global energy, T72.1 restricted central Fourier arc, O75.1 genuine prime lower margin, O221.1 ratio intersection, and O351.1 exceptional transport are not repeated. The quantitative gap transfer and residue-class moving-cutoff moment derivations below are distinct in scope from the fixed-cutoff theorem; no full-literature priority claim. Budget five principal files plus ledger delta; one exact finite experiment (60 s reference timeout, actual overall wall time 25.22 s); one isolated strict Lean workflow. H and R retain original definitions. Strong Goldbach and the three-case conjecture remain OPEN.

## 401–420. Exact restricted count and actual-prime obstruction

For even N>=6 and real y>=0, let R_y(N) count unordered distinct prime pairs p<q with p+q=N and p<=y. When y<N/2, R_y(N)=sum_{p<=y, p prime} 1_prime(N-p); if y is larger, retain p<N/2 to exclude the diagonal. The prime 2 contributes zero for even N>4. R_y is nondecreasing in y, 0<=R_y<=R, and a zero restricted count never implies R=0. In particular every actual exception in H is in the restricted zero set, but the reverse need not hold.

K416.1 (elementary transfer from a known theorem, exact components independently machine checked subject to F478.1): let a<b be consecutive actual primes and d=b-a sufficiently large. Choose N=4 floor((b-1)/4). Then b-4<=N<b, N-1>a if d>5, and N/2=2k is composite for N>=8. Thus N belongs to H. For every integer 1<=p<=N-a-1, a<N-p<b, so its complement is nonprime. In particular R_(N-a-1)(N)=0, with cutoff at least d-5. This is actual arithmetic, not a deletion countermodel. It does not show unrestricted failure.

Ford, Green, Konyagin, Maynard and Tao, Long gaps between primes, arXiv:1412.5029, Theorem 1 (and the abstract), give G(X)=max_{p_{n+1}<=X}(p_{n+1}-p_n) >> log X log_2 X log_4 X/log_3 X for all sufficiently large X, with iterated logs. For every fixed 0<eta<1 the ratio of this lower bound to log X (log_2 X)^(1-eta) tends to infinity. Choose a maximizing consecutive pair, then its right endpoint tends to infinity, and N<=X. The increasing function log N(log_2 N)^(1-eta) is at most its value at X. Consequently for every fixed C>0 and 0<eta<1, infinitely many N in H have
$$R_{C\log N(\log\log N)^{1-\eta}}(N)=0.$$
In particular no fixed O(log N) cutoff can guarantee a pair on H. Do not claim that the gap theorem alone refutes every fixed multiple of log N log log N: log_4/log_3 tends to zero. A fortiori no proof of the stronger uniform restricted assertion at those refuted scales is possible. The classical gap theorem is an external input, not a new prime-gap estimate. The minimal Goldbach partition problem and much larger conjectural upper cutoffs are discussed in Oliveira e Silva–Herzog–Pardi (2014) and on their project page. We do not assume any such conjecture.

## 421–430. K425.1 — first moment in a fixed wheel

Fix an even squarefree W (product of 2 and finitely many odd primes), an even residue a mod W, and X tending to infinity. Choose y=y(X) with y->infinity, y<=X/4. Put mu=pi(y)/log X. Throughout this proof targets lie in X<N<=2X, N even. Let A_W(a) count residue classes b with gcd(b,W)=gcd(a-b,W)=1. CRT gives
$$A_W(a)=\prod_{\ell|W}(\ell-1_{\,\ell|a}-2\,1_{\,\ell\nmid a})$$
where the factor is ell-1 if ell|a and ell-2 otherwise (the factor at 2 is 1). Define B_W(a)=W A_W(a)/phi(W)^2. Equivalently
$$B_W(a)=2\prod_{\substack{\ell|W,\ell>2\\\ell|a}}\frac{\ell}{\ell-1}
 \prod_{\substack{\ell|W,\ell>2\\\ell\nmid a}}\left(1-\frac{1}{(\ell-1)^2}\right).$$
The mean of R_y over all N congruent to a mod W in the block is
$$ (B_W(a)+o_W(1))\mu.$$
Proof: exchange the sum over targets with the sum over p<=y. For p in a reduced class b, if a-b is reduced then the complement q lies in (X-p,2X-p] in that fixed progression, whose count is (1+o_W(1))X/(phi(W) log X), uniformly in p<=X/4 by the fixed-modulus prime number theorem in arithmetic progressions. A nonreduced complement class contains no prime there for sufficiently large X. For the finite p dividing W, the total contribution is O_W(X/log X), negligible against pi(y) X/log X because y->infinity. The same PNT in the fixed modulus for p<=y gives (A_W(a)/phi(W)+o_W(1))pi(y) eligible p. Divide by the number X/W+O(1) of targets. For W=2 this gives mean (2+o(1))mu. W is fixed before the limit; this is neither a uniform growing-wheel statement nor a pointwise asymptotic. The CRT and constants have independent exact finite checks; full asymptotic argument is an internally derived candidate using classical inputs.

## 431–440. K436.1 — uniform second-moment upper bound

Candidate, independent full analytical review pending. Uniformly for y->infinity, y<=X/4, the mean square over even targets in (X,2X] is
$$\mathbb E_{\rm even}R_y^2\ll \mu+\mu^2,$$
with an absolute constant. The diagonal terms contribute O(mu) by K425.1 (W=2). For distinct odd primes p,r<=y, put h=|p-r|>0 even and F(h)=prod_{ell>2,ell|h}(ell-1)/(ell-2). Both q=N-p and q+h (after ordering p,r) lie in [3X/4,2X]. The standard upper sieve yields at most O(F(h) X/log^2 X) such q, uniformly in h<=y. For completeness use the explicit coarse Selberg calculation from K216.1 with the two forms q and q+h instead of q and N-rq. On the interval of length X, squarefree d has divisibility count X g(d)+O(nu(d)), where nu(ell)=1 if ell|h, 2 otherwise, g(ell)=nu(ell)/ell. Here g(2)=1/2, every g<1. Set D=floor(X^(1/12)); all prime values being counted exceed D. For squarefree d<=D write H_s(d)=prod_{ell|d}g(ell)/(1-g(ell)) and G=sum H_s(d). The Selberg weights
$$\lambda_d=\frac{\mu_{\rm Mob}(d)H_s(d)}{g(d)G}
 \sum_{m\le D/d,\ (m,d)=1,\ m\text{ squarefree}}H_s(m)$$
have lambda_1=1, |lambda_d|<=d. The main quadratic form is 1/G by Mobius inversion of g([d,e])=g(d)g(e)/g(gcd(d,e)), with error O(D^6) including lcm(d,e)>D. The square majorizes the survivors. Put w=floor(D^(1/8)); on divisors of the primorial through w, the product weights H_s give independent inclusion probability g(ell), and expected log d <=2 sum_{ell<=w}log ell/ell<=4 log w. (Use sum floor(w/ell)log ell<=log(w!) and floor(w/ell)>=w/(2ell).) Markov places at least half the total product weight at d<=D. The product of (1-g(ell))^-1 is at least (log w)^2/(2F(h)), by the Euler harmonic product and the exact local factors, including ell=2. Thus G>= (log w)^2/(4F(h)). Since log w is bounded below by a positive constant times log X, D^6<=X^(1/2), the required uniform upper bound follows. This is an upper sieve, not a lower correlation theorem.

To sum F(h), expand F(h)=sum_{d|h}f(d) over odd squarefree d, where f(d)=prod_{ell|d}1/(ell-2). For d<=sqrt(y), any distinct primes p,r congruent mod d must be units mod d: a common prime divisor of d and p forces r=p. The Brun–Titchmarsh inequality gives at most O(y/(phi(d) log y)) choices of r in p's class, uniformly for these d; d=1 uses PNT. Since pi(y) is comparable to y/log y and sum_d f(d)/phi(d)=prod_{ell>2}(1+1/((ell-2)(ell-1))) converges, this part of sum_{p!=r}F(|p-r|) is O(pi(y)^2). For d>sqrt(y), elementary divisor-product bounds give f(d)<=C_eps d^(-1+eps) and tau(h)<=C_eps h^eps. For example eps=1/8 makes the contribution per pair O(y^(-5/16)): split the finitely many small prime factors from large ones in the respective products, using ell/(ell-2)<=ell^eps for large ell, and (j+1)<=ell^(eps*j) for large ell and all j>=1. Thus the tail is uniformly bounded, and the total weighted pair sum is O(pi(y)^2). Summing the upper sieve and dividing by X/2+O(1) proves the candidate second-moment inequality. No assumption of the Hardy–Littlewood two-prime asymptotic or independence of shifts.

For the restriction to H, even targets outside H in (X,2X] number O(X/log X) by PNT for N-1 and N/2; N>=6 excludes boundary composite ambiguities. If mu is bounded below by a fixed positive number, Cauchy–Schwarz and K436.1 show that the contribution of the excluded targets is O(X sqrt((mu+mu^2)/log X))=o(X mu). For any fixed W, class sizes in H are X/W+o_W(X) and the same mean K425.1 holds in that class within H. This argument uses a genuine second-moment upper bound; merely counting the excluded targets without controlling their R_y values would not justify dropping them.

The 2026 paper On Goldbach numbers in short intervals, DOI 10.1007/s40993-026-00767-6, states under RH that (x,x+123 log^2 x] contains at least one Goldbach number for x>=2. Its conclusion varies the target, not the small summand at one given target. Salmensuu QJM 73 (2022), arithmetic-progression theorem, is also almost-all in its stated variables. Neither gives the target-local restricted correlation required here. Do not transfer these results to pointwise coverage.

## 441–460. Critical window, precise new obstruction, and stop gate

K456.1 (candidate unconditional consequence of K425.1/K436.1, not human reviewed). Fix kappa>0 and set y=kappa log X log log X. Then mu->kappa by PNT. Cauchy–Schwarz implies that a positive fraction of H in the block has R_y>0: the square of the first moment divided by the second moment is bounded below by a positive constant depending on kappa. More generally the lower bound is of order mu/(1+mu) for mu bounded below. This does not give density one. For y=o(log X log log X), even when y is bounded, the mean over all even targets is O(pi(y)/log X)=o(1) by PNT (split at sqrt(log X)); hence the proportion of H with a restricted pair tends to zero by the integer-valued Markov inequality and H having relative density one. No full Goldbach zero follows.

For a fixed wheel W=2 product_{3<=ell<=w}ell, let C2,w=product_{3<=ell<=w}(1-1/(ell-1)^2). In the even classes coprime to W/2 the H-mean tends to 2 kappa C2,w. The restricted zero proportion within those classes has liminf at least 1-2 kappa C2,w if this is positive. Their relative density among H tends to phi(W/2)/(W/2). Therefore
$$\liminf_{X\to\infty}
\frac{|\{N\in H\cap(X,2X]:R_y(N)=0\}|}{|H\cap(X,2X]|}
\ge \frac{\varphi(W/2)}{W/2}(1-2\kappa C_{2,w})$$
whenever the right side is positive. Since C2,w decreases to the positive twin-prime constant C2, a fixed w can be chosen for any kappa<1/(2C2). The explicit example W=210, kappa=7/10 yields C2,7=175/256, conditional lower bound 11/256, and global lower bound (48/105)*(11/256)=11/560. Python Fraction independently confirmed these rational values; that is not an independent review of the asymptotic proof. The same conclusions hold for the moving cutoff y_N=kappa log N log log N, by sandwiching between the cutoffs at X and 2X, with the same limiting mu. In the zero lower bound use the larger cutoff, in the positive lower bound the smaller. The lower bound is a limit inferior, not a finite numerical threshold or an estimate for J.

These mean and upper-moment premises are deletion-stable in the relevant enlarged model: at any fixed target N0, delete the large complement of each restricted pair with p<N0/2. All such edges are disjoint, so the restricted coefficient becomes zero. This finite set of removed primes ceases to occur as a large complement on sufficiently late dyadic blocks; as first summands it changes the mean by at most O_W(d/log X) for d fixed, which is o(mu) for y->infinity. Upper moments can only decrease. Thus these average results cannot enforce positivity at every individual target; the actual gap obstruction independently refutes certain cutoffs even for immutable true primes. This is a scoped parity/deletion gate, not a counterexample to strong Goldbach.

O441.1: for a fixed power cutoff (for example y=N^(1/3)), no independent target-uniform lower bound R_y(N)>0 eventually on H is obtained. Such a theorem would be stronger than eventual unrestricted positivity, not a known simpler input. No effective threshold or bridge to the published 4*10^18 verification range obtained. G450.1: close the logarithmic universal route where refuted, and stop the pointwise power-cutoff route at its missing genuine-prime correlation. Do not repeat O75.1, O221.1, O351.1 or claim that all logarithmic powers are refuted by the gap theorem. No signed exceptional exponent improved.

## 461–470. C469.1 — actual finite verification

Independent C++ linear least-prime-factor sieve/direct restricted scan vs Python Eratosthenes/shifted-prime accumulation. Python 3.13.5, NumPy 2.3.5, g++ 14.2.0, flags -std=c++17 -O3 -Wall -Wextra -Werror. Exact integer counts, no probabilistic primality. All even targets in (10000,20000], (100000,200000], (1000000,2000000]: 555000 distinct targets, 437187 in H; four fixed cutoffs 16,32,64,256, hence 2220000 restricted counts compared row by row. These intervals are disjoint and not a contiguous new maximum range. Independently compare every selected gap certificate from consecutive primes through 2000000, 107005 fixtures satisfying y=N-a-1>=3 and N>8 and N-1>a; all zero restricted counts. In four wheels 6,30,210,2310 independently enumerate 1278 even residue classes and compare CRT factor and rational B_W. Additionally the wheel-210 class count is checked in each block. This does not test the asymptotic y_N directly and does not compute full R for the larger intervals.

Exact output:
    interval 10000 20000 targets 5000 H 3487
     cutoff 16 H_zeros 916 H_sum 3679 H_square_sum 6173
     cutoff 32 H_zeros 232 H_sum 7369 H_square_sum 20385
     cutoff 64 H_zeros 43 H_sum 12496 H_square_sum 54776
     cutoff 256 H_zeros 0 H_sum 38400 H_square_sum 488286
    class_2_mod_210 21 H_zero_counts [5, 2, 0, 0]
    interval 100000 200000 targets 50000 H 37643
     cutoff 16 H_zeros 13579 H_sum 32159 H_square_sum 50001
     cutoff 32 H_zeros 4992 H_sum 64407 H_square_sum 157039
     cutoff 64 H_zeros 1438 H_sum 109295 H_square_sum 409877
     cutoff 256 H_zeros 7 H_sum 337681 H_square_sum 3570455
    class_2_mod_210 245 H_zero_counts [90, 33, 13, 0]
    interval 1000000 2000000 targets 500000 H 396057
     cutoff 16 H_zeros 174144 H_sum 282517 H_square_sum 414341
     cutoff 32 H_zeros 77845 H_sum 565938 H_square_sum 1249542
     cutoff 64 H_zeros 28512 H_sum 960456 H_square_sum 3178222
     cutoff 256 H_zeros 235 H_sum 2976312 H_square_sum 26878140
    class_2_mod_210 2735 H_zero_counts [1287, 614, 294, 3]
    targets 555000 H 437187 gap_fixtures 107005 largest_gap_cutoff (1357201, 1357333, 1357332, 130) CRT_classes 1278
    row_SHA256 62b3bc0d2450fe14d024325e88d923a27125082e05fc44c387ea1b1daa7ba949
    PASS: all per-target restricted counts, actual gap certificates and CRT factors agree

[restricted_reference.cpp](restricted_reference.cpp) blob 785b94ce53f647d583413bf4ca947f8047df2aee, SHA-256 e0151106f015d08de4b0d6594914ef6e8c4dcf741cbe558a7dbaf7297631a08d. [verify_restricted.py](verify_restricted.py) blob 09c7e2acd2e8f5c9e809e0022f7f62bc452e7bd0, SHA-256 0584fefd17b77cea71092fe6f81f1b991498794c70ee490490d864263944fd16. Exact stdout SHA-256 81dbd15bfe2b70dedfd093d2461288e6fa89ea2354084b05bdddfbaa9ab9a858. Both local source Git hashes matched remote readback. Run python results/stages401-500/verify_restricted.py; compiles C++ in a temporary directory, raw CSV digest only archived. The largest observed gap cutoff is 130 at N=1357332; the 235 restricted zeros at cutoff 256 in the largest block need not arise from this particular gap certificate. No actual unrestricted Goldbach exceptions or new full verification record inferred.

## 471–480. Formal scope

[ThreeCaseRestrictedGap.lean](ThreeCaseRestrictedGap.lean) blob 49e589f1bd738e15e9678f6987ffca9f60c12109, workflow blob 614178d6d7122a704d64226b8f0539fab2868784. Pinned source ac61f8ca709aa12ccef415f1bdecfffa96090d03; observed successful run 46842402816, job 143326055785, all steps success. Lean 4.36.0 (611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9), Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842. Selected exact output (UTC):
    08:35:03.8461668 'ThreeCaseRestrictedGap.last_multiple_four' depends on axioms: [propext, Classical.choice, Quot.sound]
    08:35:03.8462707 'ThreeCaseRestrictedGap.gap_exclusion' depends on axioms: [propext, Quot.sound]
    08:35:03.8463590 'ThreeCaseRestrictedGap.gap_residual_nonprime' depends on axioms: [propext, Quot.sound]
    08:35:04.1320302 PASS: three distinct elementary gap declarations, not a Goldbach existence proof.
F478.1: three new elementary declarations machine-certified with warnings-as-errors and exact-name authorized-axiom checks. Aggregate 245+2+3+3=253 distinct explicit audits (252 theorems, one definition) across separate successful runs, not a unified 253-target run. No certification of the external large-gap theorem, PNT, upper sieve, or density derivations. Historical modules unchanged.

## 481–500. Review, dispositions and future programme

Internal proof checks: handle strict cutoff/diagonal, fixed modulus before limit, nonreduced classes, small prime exceptions, actual H restriction through Cauchy, d>sqrt(y) tail, exact CRT rational example and moving-cutoff sandwich. Independent complete analytical review remains pending; K425.1/K436.1/K456.1 are candidate deductions from classical inputs, not novel externally refereed theorems. First missing target-local estimate O441.1 unchanged. This is not a new proof of R>0 on H. No human review of Papers I and II or effective global threshold obtained.

Grouped stage dispositions (not 100 independently completed theorems): 401–410 scoped literature/ledger gate; 411–420 exact restricted domain and quantitative genuine-gap obstruction; 421–430 fixed-wheel mean derivation; 431–440 upper moment and short-interval scope; 441–450 parity/pointwise gate (dependent proof attempt not executed once missing input identified); 451–460 critical-scale density, conditional bridge not obtained; 461–470 independent finite experiments; 471–480 isolated elementary formalization only, no analytic formalization; 481–490 internal review only, no full independent review or effective threshold; 491–500 integration and future programme. Five principal files plus append-only ledger delta; historical sources unchanged. No main merge or publication.

Next 501–600, NOT EXECUTED: a distinct bounded question about actual prime correlations at short prime shifts and near-full-density restricted coverage. The natural new candidate input is an asymptotic second moment/variance after accounting for the singular-factor variation (not another generic Bessel-to-pointwise inference); a pointwise result would require additional genuinely arithmetic information. Before attempting, check existing literature and ledger; if the necessary averaged correlation is known, cite it and derive only a nonduplicate consequence; if it simply restates O75.1 or another registered obligation, close the line.
- 501–510: novelty gate for averaged prime-shift correlations; choose fixed y(X), quantify first missing asymptotic.
- 511–520: exact factorial-moment expansion by prime shifts, distinguish singular-factor variation and diagonal.
- 521–530: compare upper-sieve bounds with known averaged two-prime correlations, short-variable and Goldbach literature.
- 531–540: derive a precise normalized variance criterion for density-one restricted coverage, only if not duplicate.
- 541–550: test the needed correlations against fixed deletions and actual prime-gap counterexamples; no pointwise promotion.
- 551–560: conditional consequences under an explicit uniform averaged correlation hypothesis, or scoped stop.
- 561–570: verify genuinely new finite moment identities with independent methods and recorded exact fixtures.
- 571–580: formalize novel elementary components and read actual CI evidence.
- 581–590: independent review of K425.1/K436.1/K456.1 and any new conditional deduction; thresholds/effectivity.
- 591–600: integrate actual results and skipped stages, Spanish report, next programme 601–700.

## Source-statement checks, access and limitations

Ford–Green–Konyagin–Maynard–Tao, Long gaps between primes, arXiv:1412.5029, retrieved HTML text abstract and Section 1 Theorem 1 statement: https://arxiv.org/abs/1412.5029 . The original external proof was not independently reviewed here. Oliveira e Silva–Herzog–Pardi, Math. Comp. 83 (2014), 2033–2060, DOI 10.1090/S0025-5718-2013-02787-1, verification project and minimal partition definitions/conjectures: https://sweet.ua.pt/tos/goldbach.html . Brun–Titchmarsh inequality, Encyclopedia of Mathematics, retrieved statement and Montgomery–Vaughan reference: https://encyclopediaofmath.org/wiki/Brun-Titchmarsh_theorem (not original monograph proof). PNT in fixed arithmetic progressions is classical; no new theorem claimed. Chirre–Hagen, On Goldbach numbers in short intervals, publisher abstract and introduction https://doi.org/10.1007/s40993-026-00767-6 ; Languasco–Perelli, earlier short-target interval result https://www.numdam.org/item/AIF_1994__44_2_307_0/ ; Salmensuu, publisher abstract https://academic.oup.com/qjmath/article/73/4/1375/6576399 . These are source-statement checks, not exhaustive novelty searches or independent reviews. No unverified experimental extension beyond 4*10^18 is adopted. Neither conjecture proved; O78.1/O75.1/O221.1/O351.1/O441.1 remain open and scoped stops retained.
