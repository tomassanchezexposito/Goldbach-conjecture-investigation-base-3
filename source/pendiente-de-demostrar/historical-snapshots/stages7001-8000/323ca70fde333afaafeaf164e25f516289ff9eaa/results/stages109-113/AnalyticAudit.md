# Stages 109 and 111 — Quantitative audit of the signed balance (L3)

Status: internal analytical audit and strengthened derived classical consequence, independent analytical review pending. No claim of originality in the circle-method machinery. No new analytic theorem is certified by Lean. The only independently checked components in this batch are the finite moment transfer and symbolic antiderivative. Source K106.1 is preserved unchanged at base 55f027c39f9cf764f712a772bd18ecdf9230159f. Its arguments were reopened and checked, including the actual published Salmensuu lemmas. We did not identify a substantive gap in this internal audit. For a second route to the prime estimate we use Salmensuu Lemma 4.3 directly rather than relying on a paraphrase of a recent Goldbach survey.

## K111.1 — Quantitative candidate
Let X tend to infinity, T=log X, H_X=H intersect (X/2,X], z=floor((N-3)^(1/3)), PP=R, SS the unordered distinct odd semiprime pairs whose two endpoints have both factors >z, Delta=PP-SS. Define F(N)=product over odd prime divisors p of N of (p-1)/(p-2), C2=product over odd primes of (1-1/(p-1)^2), S(N)=2C2F(N) on even N, and M(N)=C2F(N) N/(log N)^2. For every fixed A>0 there should exist constants C_A,D_A,X_A such that for X>=X_A, all except at most D_A X/T^A targets in H_X satisfy

|PP(N)/M(N)-1| + |SS(N)/M(N)-(log 2)^2| <= C_A/T.

Thus |Delta/M-(1-(log 2)^2)|<=C_A/T on the same good set. This improves the fixed-tolerance K106.1 statement to a shrinking tolerance. The exception count for the sign still has the same log-power order; no power-saving bound for the sign is asserted here. No effective threshold.

### 1. Exact continuous densities and quantitative error
Write L=c X^(1/3) for fixed c>0. Let b_c(n) be the indicator of n<=X with exactly two prime factors counted with multiplicity, both >L. Let a(n) indicate primes sqrt(X)<n<=X. Both indicators take values 0 or 1. All their nonzero terms are odd and have all prime factors exceeding Q=T^B for any fixed B, for X sufficiently large. The semiprime indicator is half the ordered factorization count plus half the prime-square indicator. The latter has l1 norm O(sqrt X); its removal or inclusion in convolutions with bounded indicators changes any coefficient by O(sqrt X). For the prime indicator the removal of primes <=sqrt X has the same pointwise cost.

Define g_P(v)=1/log v on [sqrt X,X], zero elsewhere. For semiprimes, g_c(v)=0 outside [L^2,X], and inside

g_c(v) = (1/2) integral_L^{v/L} dr/(r log r log(v/r))
       = (1/log v) log((log v-log L)/log L).

The substitution y=log r gives the integrand 1/(2y(log v-y)), with primitive (log y-log(log v-y))/(2 log v), independently checked with SymPy. This proves the formula including its zero value at v=L^2. The continuous cumulative count is the half integral over r,s>L, rs<=v against dr ds/(log r log s), so differentiating in v gives g_c.

Set h_P(v)=1/T and h_c(v)=(log 2)/T on [0,X], zero elsewhere. For both indices i=P,c, ||g_i||_2+||h_i||_2=O_c(sqrt X/T) and

||g_i-h_i||_2=O_c(sqrt X/T^2).

Proof: on v>=X^(5/6) put w=v/X, so log v=T+log w. For g_c, log L=T/3+log c; at log v=T the explicit formula is log 2/T+O_c(T^-2). Its derivative with respect to log v is 1/[log v (log v-log L)] - log((log v-log L)/log L)/(log v)^2, O_c(T^-2) on this region. Consequently |g_c(v)-h_c(v)|<=C_c(1+|log w|)/T^2. The same bound for g_P follows from the difference of reciprocals. Integrating the square uses integral_0^1 (1+|log w|)^2 dw<infinity. The region v<X^(5/6) has length X^(5/6) and both densities are O_c(1/T) where defined (for g_c the logarithm is bounded and nonnegative; for g_P its support starts at sqrt X), giving negligible L2 norm. Cauchy–Schwarz for convolution therefore yields, uniformly on X/2<N<=X,

(g_i*g_i)(N)=lambda_i^2 N/T^2+O_c(X/T^3),

where lambda_P=1 and lambda_c=log 2.

### 2. Major arcs, with the original uniformity checked
For Q=T^B use disjoint arcs |alpha-a0/q|<=2Q/X, reduced a0/q, q<=Q. Disjointness for large X follows from the spacing >=Q^-2. Siegel–Walfisz in reduced classes at arguments >=min(L,sqrt X) gives, for each unit b modulo q and each v<=X, the endpoint cumulative count for either indicator as phi(q)^(-1) integral_0^v g_i(u)du+O_{B,D,c}(X/T^D) for every fixed D. For primes this follows directly by subtracting the count up to sqrt X. For the half ordered semiprime count, sum over primes p in (L,v/L] and count the complementary prime s in (L,v/p] in class b*p^-1. Every such p is a unit. The inner SW error is O((v/p)/T^E+L/T^E), bounded by O(X/(p T^E)) since p<=v/L. Sum over p using sum_{p<=X}1/p<=1+T. For the outer sum apply PNT and partial summation to the function f(p)=integral_L^{v/p}ds/log s, whose derivative is -v/(p^2 log(v/p)). The upper endpoint contribution is zero, the lower endpoint O(X/T^E) and the integrated error O(X/T^E) after increasing E. The correction for prime squares is O(sqrt X). For v<L^2 the semiprime count and integral are zero. Nonunit residue classes contain no endpoint. This verifies the moving-endpoint and modulus hypotheses of K106.1 without growing-polynomial-modulus SW.

Let G_i(beta) be the Fourier integral of g_i. Summing residue classes and partial summation in v gives endpoint exponential sum mu(q) G_i(beta)/phi(q)+O_{B,D,c}(X/T^D) on the arcs; the q and beta factors are absorbed by increasing D. Integrated squared-sum errors are O(X/T^D) for arbitrary D, using the O(Q^3/X) total arc length. Thus the major term is S_Q(N) I_i(N), with S_Q(N)=sum_{q<=Q} mu(q)^2 c_q(N)/phi(q)^2 and I_i(N)=integral_{|beta|<=2Q/X} G_i(beta)^2 e(-N beta)d beta. Plancherel, the L2 approximation above and |Fourier(h_i)(beta)|<=C/T min(X,1/|beta|) bound the omitted squared tail by O_c(X/T^4+X/(QT^2)). Fourier inversion for the convolution is valid since G_i is in L2, so G_i^2 is in L1. Taking B>=1 gives

I_i(N)=lambda_i^2 N/T^2+O_c(X/T^3).

### 3. Quantitative singular-series tail
For even N the absolutely convergent Euler product gives S(N)=2C2F(N), with sum_q mu(q)^2 |c_q(N)|/phi(q)^2<=C F(N). This bound follows from factors 1+(p-1)^-1 for primes p|N and 1+(p-1)^-2 otherwise. The factor at p=2 is 2. In particular S_Q(N)=O(F(N)). For fixed 0<d<1, the absolute tail is bounded by

C_d Q^-d product_{p|N}(1+p^d/(p-1)).

Its mean over N<=X is O_d(Q^-d), by expanding the divisor product, counting multiples of each squarefree divisor k by X/k, and convergence of product_p(1+p^{d-1}/(p-1)). Markov at threshold 1/T (rather than a fixed eta as in K106.1) excludes O_d(X T Q^-d) integers. Choose d=1/2 and B>=2(A+1) with a little slack. On the other targets, the major term equals S(N)lambda_i^2 N/T^2+O_c(F(N)X/T^3). Dividing by S(N)N/T^2 is harmless since F>=1, C2>0.

### 4. Minor arcs and a second derivation of the prime input
On the complementary arcs Dirichlet approximation supplies reduced a0/q with Q<q<=X/Q and |alpha-a0/q|<=q^-2 (the factor 2 handles rounding). For b_c use half the ordered product sum with bounded prime-indicator coefficients, divided into O(T^2) dyadic factor boxes M<p<=2M, U<s<=2U, ps<=X. Every nonempty box has MU<=X and L/2<=M,U<=X/L (harmless constants). The precise hypotheses of Salmensuu, QJM 73 (2022), Lemma 4.2, with progression modulus r=1, are log^{D+1}X<=q<=X/log^{D+1}X and log^{D+1}X<=M<=X/log^{D+1}X. They hold for sufficiently large B and X. The squared bound is O(X^2/log^D X); choose D after the desired saving and dyadic loss. Thus sup_minor |B_c(alpha)|<=C_K X/T^K for any fixed K with B chosen large enough, including the O(sqrt X) square correction.

For primes, the same source Lemma 4.3 at r=1 gives for any desired saving in a von Mangoldt sum over n<=Y the squared bound O(Y^2/log^D Y), when q lies between log^E Y and Y/log^E Y for E sufficiently large. This follows by the stated lemma, not by treating the prime indicator as a balanced product. For fixed K choose D0>K+3. If Y<X/T^D0, trivial |sum_{n<=Y} Lambda(n)e(alpha n)|<=Y log X suffices. For X/T^D0<=Y<=X, log Y is comparable to T and the same a0/q satisfies the lemma's denominator bounds if B>D0+E+2. Its squared estimate therefore gives a uniform O_K(X/T^K) partial-sum bound. Removing prime powers costs O(sqrt X log^2 X) uniformly. Partial summation with 1/log p on p>sqrt X (where log p>=T/2) gives the desired bound for the unweighted prime exponential sum A(alpha). This supplies the prime counterpart directly with the same major arc setup, rather than needing an unverified uniform error statement for an almost-all Goldbach theorem.

For either bounded indicator f, write E_i(N)=integral_minor F_i(alpha)^2 e(-N alpha)d alpha. Bessel/Parseval gives sum_N |E_i(N)|^2<=integral_minor |F_i|^4<=sup_minor |F_i|^2 sum_n f(n)^2=O_K(X^3/T^(2K)). Chebyshev at threshold X/T^3 excludes O_K(X/T^(2K-6)) targets. Choose 2K-6>A. The parameter order is: fix A and c, choose K,D0,E and B large enough for both prime and semiprime minor arcs and for the singular tail, then choose the SW exponent D arbitrarily large, then X sufficiently large. Constants can depend on A,c. This avoids interchanging a growing log exponent with the limit.

### 5. Restore the moving cutoff and the exact definitions
For fixed c=1/2 and c=1, the two nonnegative b_c convolutions bound the target-dependent semiprime count on X/2<N<=X, since c X^(1/3) bounds (N-3)^(1/3) from below and above. For integer prime factors the exact condition p>floor((N-3)^(1/3)) equals p>(N-3)^(1/3). Both fixed cutoffs have the same quantitative leading term; their good sets may differ, so take their intersection together with the prime good set. The difference between a cutoff convolution and the count of distinct unordered pairs is division by two after subtracting at most one diagonal. Prime diagonal is absent on H, and for even N>=8 the prime 2 cannot occur in a prime pair. Including primes <=sqrt X changes the ordered convolution by O(sqrt X). The factors of every odd semiprime endpoint survive exactly when both exceed the cutoff. Thus PP and SS as defined in the project have the claimed normalized errors, since (log N)^2/T^2=1+O(1/T) on the strip. This proves the internal derivation of K111.1, subject to independent review of the analytic inputs and their application. It implies K106.1. For each fixed A, sufficiently large X ensures C_A/T<1-(log 2)^2. Dyadic summation (split at sqrt X; remaining logs comparable to log X) yields #J(X)=O_A(X/log^A X). It does not show J is empty or give an effective onset of positivity.

## K111.2 — Polynomial minor-arc bound only
Fix 0<rho<1/3 and instead take Q=X^rho, with the same arc convention. The disjointness condition holds since Q^3/X tends to zero. The *explicit bound in the proof* of Salmensuu Lemma 4.2, at r=1, before the logarithmic specialization, bounds each squared bilinear block by a constant times

MU (MU/q + U + q) log(2qU) + M^2 U.

On the minor arcs X^rho<q<=X^(1-rho) (up to harmless constants), MU<=X and M,U=O_c(X^(2/3)). Thus each block squared is O_c,rho(X^(2-rho) T), including the M^2 U term. Sum O(T^2) block amplitudes and add the square correction: sup_minor |B_c|=O_c,rho(X^(1-rho/2) T^(5/2)). Bessel then bounds the sum of squared minor coefficients by O_c,rho(X^(3-rho) T^5). At a fixed threshold eta X/T^2 the number of large minor coefficients is O_c,rho,eta(X^(1-rho) T^9). This is an internal derived bound for the semiprime *minor contribution*, not for the full semiprime convolution or sign. The old major arc SW proof does not apply for q<=X^rho. The first missing input for a full power-saving sign exceptional set is a suitable polynomial-range major-arc formula with controlled exceptional character contributions for the rough-semiprime sequence, along with a compatible prime analysis. Do not equate this new gap with the old target-uniform signed Type II lower margin.

## Distinguish the three exceptional statements and the stop gate
E_S(X)={N in H,N<=X,R(N)=0} is contained in J(X)={N in H,N<=X,Delta(N)<=0}. It is also contained in the classical Goldbach exception set E_G(X). Pintz (2018) proves E_G(X)<X^0.72 for sufficiently large X; this is a known bound, not a claim about the latest best exponent, and not a bound for J. It cannot be transferred to J by inclusion in the opposite direction. K111.1 would give the stronger sign description of almost all H, but its log-power exceptional count is asymptotically larger than a fixed power-saving count for sufficiently large X. K111.2 is not a power-saving bound for J.

The finite moment transfer in Stage 110 makes the logical gap explicit: if m(N)>=c>0, then Delta<=0 forces (Delta-m)^2>=c^2; in fact >=m^2+Delta^2. Sum over a finite target set and divide by c^2. A strict energy budget below c^2 forces the bad set empty; equality allows one bad target, and a bound O(X/log^A X) on its cardinality diverges for fixed A. A finite deletion of genuine prime endpoints in the previously defined modified-support model still preserves all asymptotic K111.1 conclusions. This repeats the scoped G75/G93/G97/G107 obstruction; no direct existence attempt reopened. The genuine primes are not modified in the actual conjecture.

## References actually consulted and review checklist
- J. Salmensuu, The Goldbach Conjecture With Summands In Arithmetic Progressions, QJM 73 (2022), 1375–1401, Section 4, Lemmas 4.2 and 4.3, including the explicit estimate in the proof of 4.2: https://doi.org/10.1093/qmath/haac008 . The r=1 case and truncation mn<=X were checked in the published HTML.
- K. Kedlaya, Error bounds for primes in arithmetic progressions, https://kskedlaya.org/ant/chapter-11.html (Siegel–Walfisz).
- J. Pintz, A new explicit formula in the additive theory of primes with applications II, https://arxiv.org/abs/1804.09084 (classical exceptional set, not signed balance).
- G. Bhowmik and L. Grimmelt, The exceptional set of the Goldbach problem, https://arxiv.org/abs/2607.27282 and https://doi.org/10.1007/s10476-026-00191-z (background; the publisher's full text could not be reopened, not needed for the alternate prime proof).
- T. Tao, A general parity problem obstruction, https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/ .

Independent analytical review should verify the SW two-level partial summation, the prime partial-sum uniformity, Bessel normalizations, moving cutoff sandwich, and explicit pre-specialization polynomial bound. The symbolic and finite tests are not independent certification of these complete arguments. O78.1/O75.1 unchanged; no effective constants claimed.
