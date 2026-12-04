# Stages 901–1000 — Charlier certificates and stratified zero-mass transfer

Base c55a2cb20744f0eebba8a98c2d6cbfa636213ae6 (draft PR #51). L0–L2 only. Scoped novelty gate: read inherited LEDGER (bf493f235cfc48bf1a23411600ac99d9360eb4d7) and Stage 900 report. K816.1/K836.1 already describe raw Bonferroni brackets, K826.1 high model moments, O851.1 growing-order actual correlations. Do not relabel these. DLMF 18.19/18.22 establishes the classical Charlier framework; Prekopa's Boole–Bonferroni Inequalities and Linear Programming (1988), DOI 10.1287/opre.36.1.145, is relevant prior work (abstract search extract, full reopen failed). No priority claim for orthogonal polynomial extremal bounds. First missing bounded objective: a stratified polynomial certificate and a comparison with the raw adjacent Bonferroni order, including discarded tails. First missing arithmetic input remains conditional joint moments, not another pointwise prime-pair theorem. Five-artifact ceiling plus append-only ledger. This block stops after one failed symbolic experiment and one successful rational reimplementation; no new Lean run is commissioned. The historical 262 audits are unchanged.

## 901–930. Exact Charlier construction (K926.1, classical algebra and internal deduction)

For lambda>0 and integer d>=0 define the monic Charlier polynomial
C_j(x;lambda)=sum_{i=0}^j binom(j,i)(-lambda)^(j-i)(x)_i,
where (x)_i is the falling factorial. Let K_d(lambda)=sum_{j=0}^d lambda^j/j! and q(x)=K_d(lambda)^(-1) sum_{j=0}^d (-1)^j C_j(x;lambda)/j!. Then q(0)=1 and
L(x)=(1-x)q(x)^2 <= 1_{x=0} <= U(x)=q(x)^2
for every nonnegative integer x. The degrees are at most 2d+1 and 2d, and their difference is x q(x)^2. The inequalities hold on integers, not all nonnegative reals. No assumption on actual prime counts.

For a Poisson variable Z of mean lambda the generating function sum C_j(x;lambda)t^j/j! = exp(-lambda t)(1+t)^x yields E C_i(Z) C_j(Z)=1_{i=j} j! lambda^j, by taking the joint generating function exp(lambda st) and extracting coefficients. Thus E U(Z)=1/K_d(lambda). By Cauchy–Schwarz this is the minimum expectation among squares of polynomials of degree <=d taking value 1 at zero: expansion in the C_j basis gives the evaluation norm K_d(lambda). This is only an optimum within squares, not the general discrete moment problem.

The shift identity C_j(x+1;lambda)=C_j(x;lambda)+j C_(j-1)(x;lambda) follows from the same generating function. Telescoping gives q(x+1)=(-1)^d C_d(x;lambda)/(d! K_d(lambda)). The Poisson identity E[Zg(Z)]=lambda E[g(Z+1)] then gives exact bracket width
E(U-L)=lambda^(d+1)/(d! K_d(lambda)^2).
At a different intensity b>0, the translation in parameter follows from multiplying the generating function by exp((b-lambda)t):
C_d(x;lambda)=sum_i binom(d,i)(b-lambda)^(d-i) C_i(x;b).
Consequently the width G(b,lambda,d)=E_{Pois(b)}[U-L] is exactly
b/(d!^2 K_d(lambda)^2) * sum_{i=0}^d binom(d,i)^2 (b-lambda)^(2(d-i)) i! b^i.
Reindexing the sum shows
G <= b^(d+1)/(d! K_d(lambda)^2) exp(d(b-lambda)^2/b),
because the ratio of the sum to d! b^d equals sum_{j=0}^d binom(d,j)(b-lambda)^(2j)/(j! b^j), bounded by the exponential series using binom(d,j)<=d^j/j!. All formulae checked on rational finite fixtures independently via monomial multiplication and Touchard moments, not a universal independent proof.

## 931–940. K936.1 — uniform stratified certificate, model tail and arithmetic tail

Use S_*=2 product of independent local Y_p from K646.1, a=2C2 and exact mu=P/log X for the actual small-prime list. Let eta>0 be fixed and small, B=(1+eta)e^gamma log mu. Partition [a mu,mu B] into finitely many disjoint half-open intensity bins of width <=1 (include the last endpoint in the final bin). For each bin choose its left endpoint lambda and d=ceil((1+eta)lambda), and the above polynomials. Here mu->infinity, so lambda>=a mu, and b in the bin satisfies 0<=b-lambda<=1. K_d(lambda)=exp(lambda) Pr(Pois(lambda)<=d), with the latter probability tending uniformly to 1 (Chebyshev suffices). Divide G by exp(-b). The bound is
G/exp(-b) <= b exp(2(b-lambda)+d(b-lambda)^2/b) Pr(Pois(b)=d)/Pr(Pois(lambda)<=d)^2.
For large mu, d/b>=1+eta/2 and d/b<=2+eta. Exponential Markov (choose t=log(d/b)>0 in the Poisson generating function) bounds Pr(Pois(b)>=d)<=exp(-b I(d/b)), I(u)=u log u-u+1, with I>=I(1+eta/2)>0. Absorb the polynomial b and bounded exponential prefactors. Hence G<=exp(-c_eta mu) exp(-b) uniformly on the retained bins, for a positive c_eta. Integrating gives total retained model bracket width <=exp(-c_eta mu)L(mu). No uniform probability of individual prime representation is inferred.

Tail control in both models: S(N)=a product_{odd p|N}(p-1)/(p-2), for even N in (X,2X], X even. For any positive integer k,
E_even S(N)^k <= 2 E S_*^k.
Indeed expand the finite product over p<=X with positive coefficients g_k(p)=((p-1)/(p-2))^k-1, and use that m=N/2 in (X/2,X] has divisibility frequency <=2/d for any odd squarefree d (count at most X/d multiples through X). The resulting sum is bounded by the full random Euler product with nonnegative terms, times 2. This holds even for growing integer k; it does not require independence of actual divisibility or PNT uniform in k. The full product equals the model moment by K646.1. The factor a^k is common.

By the high moment root asymptotic K826.1, choose k=floor(mu^(1+eta/2)). Its moment root divided by B tends to (1+eta/2)/(1+eta)<1. Markov gives both actual arithmetic and model tail probabilities at S>B at most 2 exp(-c k), for some c>0 and sufficiently large mu. These tails are o(L(mu)) by Jensen L(mu)>=exp(-2mu). This argument uses K826.1 as a previously derived candidate, independently requiring review; it is not a new unconditional prime law. All discarded mass, including actual targets with large singular factor, is accounted for. No limit in X at fixed cutoff is exchanged with a growing-mu law.

Maximum degree m=max_bins (2d+1) <= 2(1+eta)^2 e^gamma mu log mu +3. For small fixed eta with 2(1+eta)^2<e, this is strictly less in leading constant than the sufficient raw adjacent Bonferroni order e^(1+gamma) mu log mu in K836.1. Letting eta be arbitrarily small *as a fixed parameter* gives leading sufficient constants arbitrarily close to 2e^gamma (~3.5621), versus e^(1+gamma) (~4.8415). This comparison concerns maximum polynomial degree; the number of bins grows O(mu log mu), conditional moment information and coefficient errors differ, and there is no claim of optimality, lower total computational cost or easier prime estimates.

## 941–960. C946.1/O951.1 — precise joint moment premise and stop

On actual even dyadic targets use the strata A_i={mu S(N) in bin i}; on the random model use A_i^*={mu S_* in bin i}. Use unnormalized joint binomial moments
a_ij=E_even[1_Ai binom(R_y,j)], b_ij=E[1_Ai* (mu S_*)^j/j!],
including j=0. Here R_y is as in Stage 500, P=#odd primes<=y, y<=X/4. The j=0 terms are stratum mass discrepancies, not automatically zero. Expand U_i,L_i into binomial basis, coefficients u_ij,l_ij; explicitly the coefficient of binom(x,j) is the jth forward difference at 0. Pad missing degrees by zero. Define
E_strat=sum_i sum_{j=0}^{2d_i+1} max(|u_ij|,|l_ij|)|a_ij-b_ij|.
For each retained stratum the expected polynomial brackets are valid; comparing corresponding endpoints and summing gives absolute zero-density discrepancy <= E_strat + total retained model width + both discarded tail probabilities. This follows directly by applying the interval transfer lemma K816.1 to unnormalized contributions (the same proof uses any bracketing polynomials). Thus under E_strat=o(L(mu)) and K826.1, the actual zero density divided by L(mu) tends to 1. This is a sufficient conditional theorem, not an available arithmetic estimate. No PNT substitution for exact mu at exponentially small scales. The conditional hypothesis is on both true tuple counts and their joint distribution with the full arithmetic factor; it does not follow from unconditioned moments or fixed-wheel PNT. It includes finite-population corrections by using actual binomial moments. For H, the O(1/log X) removal bound suffices at the relative scale only in the regime specified in C846.1; otherwise require H-specific estimates and tail normalization.

First missing theorem O951.1: establish the weighted joint-moment error budget above along some growing-mu regime, from independent actual-prime input. No such input identified; this is a strengthened variant of O851.1, not a new independent route to O78.1. Do not restart the same correlation problem under a new name. In the modified support obtained by a fixed finite target-erasing deletion, S(N) and its strata are unchanged; in the range where O(1/log X)=o(L(mu)) the zero-density law is deletion-stable. This does not establish stability of the stronger moment error premise. Even a relative zero-density law cannot exclude a single exception. G960.1 closes dependent arithmetic transfer and direct existence attempts at the missing input. Neither Goldbach nor the three-case conjecture is proved. No new signed exceptional exponent or effective finite bridge.

## 961–980. C969.1 — exact finite experiment and formal scope

First attempted symbolic verifier using general-purpose SymPy expansion and large rational products exceeded a 200-second tool budget, with no completed output; no results counted from that attempt. Replaced with explicit rational monomial polynomial arithmetic and independent Touchard moment functional (Stirling recurrence), plus exact arithmetic factorization by trial division versus prime-multiple updates. Bounded retry completed within 30 seconds. No floating primality or probability. 45 intensity-degree fixtures (lambda=1,2,4,8,16 and d=0..8), 135 shifted Poisson expectation checks, 225 orthogonality checks, 2925 integer inequalities, 90 binomial basis reconstructions; 5550 arithmetic factor rows on three disjoint m=N/2 blocks (X=100,1000,10000), 12 arithmetic moment domination comparisons. These are finite component checks, not independent review of asymptotic statements. No new Lean certification attempted in this block; retain 262 distinct historical audits (261 theorem audits and one definition, across separate runs). The analytical novelty/priority and proof correctness gates remain pending.

Exact stdout:
    intensity_degree_fixtures 45 shifted_poisson_fixtures 135 orthogonality_checks 225 integer_bracket_checks 2925 binomial_reconstructions 90
    arithmetic_block 100 targets 50 moment_orders 4
    arithmetic_block 1000 targets 500 moment_orders 4
    arithmetic_block 10000 targets 5000 moment_orders 4
    PASS: exact polynomial expansion, Touchard expectation, and independent arithmetic factor checks
Reproduce with Python standard library: python results/stages901-1000/verify_charlier.py. Record exact source and stdout digests in ledger/review manifest.

## 981–1000. Stop, external review handoff, next programme

Internal checks: integer-only bracket, Poisson parameter shift, d! normalizations, Chernoff uniformity, actual divisor expansion, full discarded tails, j=0 stratum masses, exact mu, distinction of order vs error precision. Full independent analytic review required for K926.1/K936.1/C946.1 and inherited K826.1. No human peer review or acceptance verified. Grouped windows: 901–910 novelty; 911–920 polynomial inequalities; 921–930 Poisson identities; 931–940 candidate reduced-degree certificate; 941–950 joint error budget; 951–960 stop (dependent correlation proof not executed); 961–970 exact retry; 971–980 no new formalization, preserve historical certification; 981–990 internal audit and external review preparation; 991–1000 integration. Not 100 independently completed theorems. External review dossier covers Stages 191–1000, with 1–190 prior audits as context. Do not promote analytical results based on favorable AI review alone.

Next 1001–1100 NOT EXECUTED: independent-review reconciliation is the first gate, before new direct research. 1001–1010 archive and verify reviewer evidence; 1011–1020 triage fatal/major/minor findings; 1021–1030 independently reproduce any challenged finite computations; 1031–1040 check pinned Lean claims and source scopes; 1041–1050 reconcile primary references; 1051–1060 repair or withdraw analytical candidates with first-gap evidence; 1061–1070 check conditional joint-moment premise and avoid duplicate routes; 1071–1080 revise manuscripts only where justified; 1081–1090 reassess the pointwise novelty/parity gate; 1091–1100 append ledger delta, Spanish report, decision on 1101–1200. If no external report has been returned, mark dependent review stages not executed rather than fabricate an audit.

References: NIST DLMF https://dlmf.nist.gov/18.19 (Table 18.19.1, directly retrieved HTML) and https://dlmf.nist.gov/18.22 (direct HTML, recurrence table); Charlier generating function and monic normalization derived explicitly in this report. Prekopa https://doi.org/10.1287/opre.36.1.145 (abstract search extract, direct reopen unavailable). K826.1/K836.1/C846.1 are inherited internal candidates, not independently accepted theorems. No full-literature novelty claim, no automatic merge or publication.
