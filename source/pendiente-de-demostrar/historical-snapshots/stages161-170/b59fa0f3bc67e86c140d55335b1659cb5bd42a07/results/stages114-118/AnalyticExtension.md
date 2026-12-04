# Stages 114–118: second-order signed asymptotic and a conditional power saving

Status: internal derivations, pending independent analytical review. No independent complete referee was available. SymPy and mpmath check only elementary calculus/algebra components. The stage 116 Lean calculus module is separate. All logarithms are natural. Use H, PP, SS, Delta, M, F, S and the exact cubic cutoff from K111.1. Base a20e614d0b9b0ab25d50e0b8c5cf856ea9adab22; existing statements and hashes preserved.

## 114: audit and gate

Reopened K111.1/K111.2 and canonical LEDGER. Salmensuu's arXiv full text 2106.00778, section 4, confirms the bounded coefficient and product truncation hypotheses in Lemma 4.2, its explicit bound MN(MN/q+N+q) log(2qN)+M^2 N at r=1, and Lemma 4.3's logarithmic q range and r=1 prime estimate. The publisher page failed on reopening; used the arXiv version, not a purported independent referee. K111.1's parameter order remains compatible: choose error/exception exponents first, then B, then the SW saving, then X sufficiently large. K111.2 is still minor-only. The first new structural result is the second-order continuous expansion with an exact moving cutoff; the first missing unconditional power result is the polynomial-range major term including exceptional characters. Neither is O78.1/O75.1. No direct existence restart.

## 115: K115.1 candidate

For every fixed A>0, outside O_A(X/log^A X) residual even N in (X/2,X], the proposed refinement is

PP(N)/M(N)=1+2/log N+O_A(1/log^2 N),
SS(N)/M(N)=ell^2+(2ell^2-3ell)/log N+O_A(1/log^2 N),
Delta(N)/M(N)=1-ell^2+(2+3ell-2ell^2)/log N+O_A(1/log^2 N),

where ell=log 2. This is an internal analytical derivation, not a formally certified or independently refereed theorem.

Proof detail: let T=log X and t=log N, and consider cutoffs L=c X^(1/3) for c in [1/2,1]. For each target put d=log L-t/3 (uniformly bounded), and let w=log(v/N), 0<v<N. The continuous prime profile is g_P(v)=1/log v on [sqrt X,X], zero elsewhere. The exact semiprime profile is g_L(v)=log((log v-log L)/log L)/log v on [L^2,X], zero elsewhere, as in K111.1. On v>=N^(5/6), Taylor expansion uniformly in bounded d gives

g_P(v)=1/t-w/t^2+O(w^2/t^3),
g_L(v)=ell/t+((3/2-ell)w-(9/2)d)/t^2+O((1+w^2)/t^3).

The expansion follows by writing log v=t+w and log L=t/3+d, expanding the two logarithms of 2/3+(w-d)/t and 1/3+d/t and the reciprocal 1/(1+w/t). Taylor second derivatives are bounded on this range. On v<N^(5/6), both actual profiles are O(1/t) on support and the approximants have at most logarithmic growth in v/N. The L2 errors on that interval are exponentially small relative to sqrt(N)/t^3 (integrate (1+|log u|)^4 over u<=N^(-1/6)). On the complement the same L2 bound follows by the finite fourth logarithmic moment on [0,1]. Thus over [0,N] each remainder has L2 norm O(sqrt(N)/t^3). Convolution at N by Cauchy-Schwarz, with each profile and its approximant of L2 norm O(sqrt(N)/t), costs O(N/t^4); the product of the second-order terms costs O(N/t^4). Since integral_0^1 log u du = integral_0^1 log(1-u)du=-1, the continuous convolutions are

(g_P*g_P)(N)=N/t^2+2N/t^3+O(N/t^4),
(g_L*g_L)(N)=ell^2 N/t^2 + [2ell^2-3ell-9ell*d]N/t^3+O(N/t^4).

To transfer this precision to actual primes, use K111.1's logarithmic major/minor arcs. The endpoint SW estimates are uniform for all c in [1/2,1], as all lower endpoints are >=X^(1/3)/2; constants only depend on this compact range. The integrated major arc approximation error has arbitrary log saving. The omitted Fourier squared tail of each continuous profile is O(X/T^4+X/(Q T^2)): approximate in L2 by the constant leading profile on [0,X], using the K111.1 norm O(sqrt X/T^2), then Plancherel. With Q=T^B, B>=2, this is O(X/T^4). The absolute singular-series tail has mean O(Q^(-1/2)) by K111.1; threshold T^-2 excludes O(X T^2 Q^(-1/2)) targets. Uniform |S_Q(N)|=O(F(N)). Minor arc Bessel and the O_K(X/T^K) supremum bound (uniform in c by bounded coefficients) give O(X/T^(2K-8)) exceptions at threshold X/T^4.

Fixed c=1/2 and c=1 alone cannot identify the second coefficient: their d differs by log 2, producing a first correction of the same order. Instead choose a deterministic grid c_j=1/2+j/(2 ceil(T)), j=0..ceil(T); for large X it brackets the target cutoff L_N=(N-3)^(1/3) on the dyadic strip. For either bracketing c_j, |d|=O(1/T), since log(L_N)-t/3=O(1/N). Apply the uniform estimates to each grid point and the prime profile with a saving exponent A+2, and take a union bound over O(T) cutoffs. Choose K,B sufficiently large in that order. On the common good set both bracketing nonnegative semiprime convolutions have the same two terms to O(F(N)X/T^4). The genuine moving cutoff is sandwiched between them, including strict prime-factor inequalities; no assumption about prime counts in ultra-short intervals is needed. Prime squares in the ordered-product model, omitted small primes, and diagonal removal cost O(sqrt X) in counts. Divide by two for unordered distinct pairs and by M(N)=S(N)N/(2t^2). This yields the claimed candidate. SymPy verifies the Taylor coefficients; mpmath checks continuous convolution numerically. These do not independently verify the analytic transfer.

## 118: C118.1 conditional route to a power saving

Assume GRH for all Dirichlet L-functions. Candidate consequence, pending independent review:

# {N in H, N<=X, Delta(N)<=0}=O(X^(79/80)).

This intentionally conservative exponent is not a claim about the optimal bound or Goldbach's exception set. Take rho=1/40, Q=X^rho and fixed c in {1/2,1}. Use polynomial major arcs of width 2Q/X, disjoint since Q^3=o(X). GRH gives uniformly in reduced residue classes modulo q<=Q, pi(v;q,b)=Li(v)/phi(q)+O(sqrt(v) log^C(qv)), by the classical conditional psi estimate and partial summation; v>=X^(1/3)/2 suffices for all nonempty product intervals. All factors exceed q. For each v<=X count semiprimes uniquely using the smaller prime p in (L,sqrt v] and complementary prime s in [p,v/p] (equality changes at most O(sqrt X) terms). Apply the conditional progression estimate for s in class b/p modulo q. The total inner error is O(X^(3/4) T^C) because sum_{p<=sqrt X} sqrt(X/p) <= O(X^(3/4)) even over integers. For the main outer sum, replace prime count by integral with f(p)=integral_p^{v/p} ds/log s. Conditional ordinary PNT partial summation costs O(T^C (X/sqrt L+X^(3/4)))=O(X^(5/6) T^C): use f'(p)=-v/(p^2 log(v/p))-1/log p, the lower endpoint, and the bound sqrt(p)T^C. The integral over the ordered smaller factor region equals half the symmetric product region and gives exactly the K111.1 continuous cumulative density. Prime cumulative errors are O(sqrt X T^C); use the common weaker O(X^(5/6) T^C) estimate. This corrects the outer error exponent, which need not be 3/4.

Summing at most q unit classes and partial summation for beta costs at most Q^2, so the endpoint exponential sums are mu(q) G_i(beta)/phi(q)+O(X^(5/6) Q^2 T^C). Integrated cross and squared errors over O(Q^3/X) total length are O(X^(5/6) Q^5 T^C), since the individual amplitude error is o(X). For rho=1/40, 5/6+5rho=23/24<1. Hence these errors are o(X/T^2), uniformly. The continuous integral and absolute singular-series factor control are K111.1's; the truncation at Q has mean absolute error O(Q^-1/2). At a small fixed tolerance eta the number of large tails is O(X Q^-1/2)=O(X^(79/80)). On the other targets the major term has the required leading constant within arbitrarily small fixed relative tolerance for large X.

For semiprimes use K111.2, confirmed against Salmensuu's explicit pre-specialization estimate. For primes use the classical Vinogradov-Vaughan bound (Y/sqrt q+Y^(4/5)+sqrt(Yq)) log^4(2Y) for reduced a/q with |alpha-a/q|<=q^-2. On these minor arcs Q<q<=X/Q; for Y< X^(1-rho/2) the trivial O(Y log X) suffices, and otherwise apply the bound with q<=Y. Uniformly for partial sums up to X this yields O(X^(1-rho/2) T^C); partial summation to the unweighted primes >sqrt X and deletion of prime powers retain this estimate. Semiprime and prime minor squared coefficient energy is then O(X^(3-rho) T^C) by Parseval. At threshold eta X/T^2, at most O(X^(1-rho) T^(C+4)) targets fail, absorbed into O(X^(1-rho/2)) for fixed rho. Intersect the good sets for primes and the two fixed cutoff sequences; sandwich the moving cutoff and remove the diagonal as in K111.1. Choose eta sufficiently small compared with 1-ell^2>0 and the positive lower bound of S(N). Then Delta>0 on the common good set. Dyadic summation yields the stated conditional exponent. No effective numerical threshold, no unconditional assertion.

Unconditional gate: consulted Grimmelt–Teravainen 2025, arXiv:2508.16400v1, especially Theorem 7.9 (prime and specified E3* model), Sections 5 and 7. Its exceptional-zero corrections and model-specific bounds cannot simply be transferred to the exact E2 cutoff here. Ordinary Bombieri–Vinogradov supplies log saving averaged over moduli, not the uniform polynomial major error just used. The required unconditional signed comparison with exceptional-character terms remains missing; do not invoke GRH silently or claim a new unconditional exponent. Close this attempt without repeating prior no-go. Finite support deletion still preserves all of these averaged assertions; O78.1 remains open.

References actually consulted:
- J. Salmensuu, QJM 73 (2022), 1375–1401; arXiv:2106.00778, Lemmas 4.2–4.3 and proof of 4.2, https://arxiv.org/html/2106.00778 .
- L. Grimmelt, J. Teravainen, The exceptional set in Goldbach's problem with two Chen primes, 22 Aug 2025 preprint v1, https://arxiv.org/html/2508.16400v1 .
- The prime number theorem for primes in arithmetic progressions at large values, QJM 74 (2023), 1505ff., https://academic.oup.com/qjmath/article/74/4/1505/7240642 (GRH conditional estimate).
- Vinogradov–Vaughan classical bound, displayed in https://openmaths.org/courses/NT-DIRL/NT-DIRL-14.html , Theorem 4.1.
- J. Pintz, https://arxiv.org/abs/1804.09084 , classical Goldbach coverage exceptions, not sign.
