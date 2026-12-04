# K106.1 — Almost-all signed balance: candidate classical derivation

Status: internal analytical derivation, independent analytical review pending; neither Lean-certified nor a novelty claim. This is a different L3 mean-square objective from the closed pointwise Type II line. All logarithms are natural. Let H_X=H intersect (X/2,X], F(N)=product over odd prime divisors p of N of (p-1)/(p-2), C2=product over odd primes of 1-1/(p-1)^2, and S(N)=2 C2 F(N) on even N. Define M(N)=C2 F(N) N/(log N)^2. Proposed result: for every fixed eps>0 and A>0,

# {N in H_X: |Delta(N)/M(N) - (1-(log 2)^2)| > eps} = O_{eps,A}(X/(log X)^A).

In particular, for J={N in H: Delta<=0}, # (J intersect (X/2,X])=O_A(X/log^A X) for every fixed A; dyadic summation gives the same order up to X. This is not a bound of zero or an effective threshold. The proof uses established unconditional analytic inputs but awaits independent verification.

## 1. Fixed cutoff and continuous density
Fix c>0 and L=c X^(1/3). Let b(n) indicate n<=X with exactly two prime factors counted with multiplicity, both >L. For sufficiently large X the endpoints are odd. Write b(n)=1/2 times the number of ordered prime factorizations p q=n, p,q>L, plus half the indicator of the allowed prime squares. The square correction has l1 norm O(sqrt X); its contribution to any individual convolution coefficient with b or half the factorization count is O(sqrt X), since these coefficients are bounded by 1. Define the continuous density, extended by zero off [L^2,X],

g(v)= (1/2) integral from L to v/L of dr/[r log r log(v/r)].

This is the derivative in v of the continuous half-count of products <=v, obtained by integrating dr/log r and ds/log s. For fixed 0<t<=1, change variable w=log r/log(tX): log X*g(tX) tends to (1/2) integral from 1/3 to 2/3 of dw/[w(1-w)]=log 2. Uniform bound g(v)=O_c(1/log X) follows since both logarithms in the denominator are at least log L and the log-length of the integration interval is O(log X). Dominated convergence therefore gives ||g-h||_2=o(sqrt X/log X), where h=(log 2)/log X times the indicator of [0,X], and ||g||_2=O(sqrt X/log X). Cauchy–Schwarz gives (g*g)(N)=(log 2)^2 N/log^2 X + o(X/log^2 X), uniformly for X/2<N<=X.

## 2. Major arcs with uniform residue-class count
Take Q=(log X)^B, fixed B chosen later, and disjoint arcs |alpha-a/q|<=2Q/X on the torus, q<=Q, (a,q)=1. Let G(beta) be the Fourier integral of g, with e(t)=exp(2 pi i t). For each reduced b0 mod q and any 0<=v<=X, Siegel–Walfisz gives

sum_{n<=v, n=b0 mod q} b(n) = phi(q)^(-1) integral_0^v g(t) dt + O_{B,D,c}(X/log^D X)

for every fixed D. To verify uniformity, first sum over p in (L,v/L] prime and count the complementary q-prime (use another variable s for the factor) in (L,v/p] in the class b0/p modulo q. All prime factors exceed L>Q, and all nonempty integration endpoints have size at least L; SW is uniform in q<=Q after enlarging the fixed logarithmic exponent. The inner error summed over p is O(X/log^D X) with any D by using a larger exponent and sum_{p<=X}1/p<=1+log X. For the main term sum over outer primes without a residue restriction, partial summation using the ordinary quantitative PNT against the decreasing function integral_L^{v/p} ds/log s gives O(X/log^D X) after the same exponent enlargement: the error is bounded by the endpoint term and integral of O(p/log^E X)*|d/dp int_L^{v/p} ds/log s|, the latter O(X log X/log^E X). Empty intervals contribute zero and the square correction is negligible. Nonunit residue classes contain no allowed product. Summing over the unit classes with e(an/q) yields the Ramanujan sum mu(q). Partial summation in v, with |beta|<=2Q/X, gives

B_X(a/q+beta):=sum_n b(n)e((a/q+beta)n) = mu(q)/phi(q) G(beta) + O_{B,D,c}(X/log^D X).

Here the at most Q residue classes and factor 1+2 pi X|beta| are absorbed by the available arbitrary log saving. Integrating the difference of the squares over all arcs produces O(X/log^D X) with any D after increasing the input exponent, since their total measure is O(Q^3/X) and both sums are O(X). Thus the major contribution is S_Q(N) I_Q(N), with S_Q(N)=sum_{q<=Q} mu(q)^2 c_q(N)/phi(q)^2 and I_Q(N)=integral_{|beta|<=2Q/X} G(beta)^2 e(-N beta) d beta.

By Plancherel, the L2 difference G-Fourier(h) is o(sqrt X/log X). The Fourier transform of h is O((log X)^(-1) min(X,1/|beta|)); its squared tail outside 2Q/X is O(X/(Q log^2 X)). Hence |I_Q(N)-(g*g)(N)|=o(X/log^2 X), uniformly in N. The full integral is justified by G in L2, so G^2 in L1.

## 3. Singular series control
For squarefree q the Ramanujan sum factors, with |c_p(N)|=p-1 if p|N and 1 otherwise. Consequently sum_q mu(q)^2 |c_q(N)|/phi(q)^2 <= C F(N) on even N: the product over nondivisors converges, the odd divisor factor p/(p-1) is <= (p-1)/(p-2), and the factor at 2 is 2. For any fixed 0<d<1,

sum_{q>Q} mu(q)^2 |c_q(N)|/phi(q)^2
 <= C_d Q^(-d) product_{p|N}(1+p^d/(p-1)).

Indeed insert (q/Q)^d and use the squarefree Euler product; the nondivisor factors converge. The last product has mean O_d(1) over 1<=N<=X: expand it as a sum over squarefree divisors k with coefficients product_{p|k}p^d/(p-1), then count multiples by X/k and use convergence of product_p(1+p^{d-1}/(p-1)). Thus the absolute tail exceeds any fixed eta>0 for at most O_{eta,d}(X Q^(-d)) integers. The full series equals S(N)=2 C2 F(N) for even N by the usual local factors. Since S(N)>=2 C2>0, the tail error is also controlled relatively. Combined with the uniform I_Q estimate, the major coefficient differs from S(N)(log 2)^2 N/log^2 X by at most eta times F(N) X/log^2 X, outside O_{eta,A}(X/log^A X) exceptions for sufficiently large B and X.

## 4. Minor arcs
On the complementary arcs Dirichlet approximation, with denominator bound floor(X/Q), gives reduced a/q with Q<q<=X/Q and |alpha-a/q|<=q^(-2) (the factor 2 in the arc width handles rounding). Split the half ordered product sum into O(log^2 X) dyadic factor boxes M<=p<2M, T<=s<2T; include indicators p,s>L and p s<=X. Every nonempty box has M T<=X and L/2<=M,T<=X/L (up to harmless constants). For any fixed K, choose B sufficiently large. Salmensuu (2022), Lemma 4.2 with progression modulus r=1, bounded coefficients equal to prime indicators and truncation p s<=X, applies since M and T are between positive powers of X and q is between log powers and X/log powers. It yields the uniform bound B_X(alpha)=O_K(X/log^K X) on the minor arcs after absorbing the dyadic loss and O(sqrt X) square correction. This is an unsigned exponential sum estimate used for almost-all convolution coefficients, not a pointwise signed Type II lower margin. Parseval gives sum_N |minor coefficient(N)|^2 <= integral_minor |B_X|^4 <= sup_minor |B_X|^2 sum_n b(n)^2 = O_K(X^3/log^(2K) X), using b<=1. Chebyshev at any fixed eta X/log^2 X therefore gives O_{eta,K}(X/log^(2K-4) X) exceptions. No uniform bound on every individual coefficient follows.

## 5. Restore the moving cutoff and compare primes
For each fixed eps,A, choose parameters above to obtain (b*b)(N)=(log 2)^2 S(N) N/log^2 N within eps relative to S(N) N/log^2 N, outside O_{eps,A}(X/log^A X) even targets in (X/2,X]. To return to the exact Stage 79 cutoff z=floor(cuberoot(N-3)), sandwich its product indicators between the fixed cutoffs c=1/2 and c=1 (for large X). Both give the same leading coefficient; both sequences are nonnegative, so their convolutions sandwich the moving-cutoff count. Removing the possible diagonal and dividing by 2 yields SS(N)/M(N)=(log 2)^2 within any fixed error outside the union of the two small exceptional sets.

For PP on H use the classical almost-all weighted binary-prime asymptotic (Bhowmik–Grimmelt section 4, proof of Theorem 4.3, major/minor estimates; or the standard Vinogradov–Vaughan argument): for any fixed relative error and A, the ordered von Mangoldt convolution differs from S(N)N by at most that relative error outside O_A(X/log^A X) dyadic even targets. Remove prime powers with exponent>=2 at cost O(sqrt X log^3 X); this is uniform and negligible. For the unweighted count, at most O(X/log^4 X) ordered prime pairs have a summand below X/log^4 X, and the rest have log p log q=(1+o(1))log^2 X uniformly. On H there is no prime diagonal; all prime pairs are odd for N>=8. Divide by two. This yields PP(N)/M(N)=1 within any fixed error outside a log-power exceptional set. Subtract the SS estimate and use a union bound. Choosing eps<(1-(log 2)^2) yields the stated bound for J; #H_X~X/4, so positivity has relative density one. The earlier K85.1 mean and K86.1 lower proportion are consistent with this candidate. This is a stronger sign statement, not a new exceptional-set record for Goldbach or a universal existence result.

## 6. Review obligations and references
Independent reviewer should verify SW partial summation with both moving endpoints, Salmensuu Lemma 4.2 for the truncated product boxes and q range, normalization (ordered vs unordered; p^2 and diagonal), and fixed-error quantifiers in sections 3–5. No effective threshold claimed, and no new result promoted to "proved here". Search found related semiprime-circle-method work (preprint 202510.2442) but no claim of priority or reliance on that preprint. The full pointwise bound fails to follow from this information: finite-support deletion preserves the mean-square/asymptotic assertions and may annihilate an individual target. O78.1 and O75.1 remain open; G75.0/G93.1/G97.1 stay closed. Do not retry uniform existence with these averaged data alone.

References consulted:
- J. Salmensuu, The Goldbach Conjecture With Summands In Arithmetic Progressions, QJM 73 (2022), 1375–1401, Lemma 4.2 and preceding notation, https://doi.org/10.1093/qmath/haac008 .
- G. Bhowmik and L. Grimmelt, The exceptional set of the Goldbach problem, section 4, https://arxiv.org/html/2607.27282v1 .
- K. Kedlaya, Notes on analytic number theory, Error bounds for primes in arithmetic progressions, https://kskedlaya.org/ant/chapter-11.html .
- T. Tao, A general parity problem obstruction, https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/ .
