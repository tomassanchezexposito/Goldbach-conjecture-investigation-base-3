# Sánchez Conjecture — parity-sensitive majority audit

**Status:** L2, conditional reduction and finite experiment; not a universal proof. Stage 82 continuation. O78.1 remains open. No modification of main or any historical source. No novelty claim for the majority criterion. No Lean compilation or human review of this delta.

## Gate

Reviewed the canonical ledger (blob 6bda0d0ff8eece93e2ca78fcc2d4a270dcc412a8), Stage 62 (wheel-normalized singular-series obstruction), Stage 79 (cube-root classification), Stage 80 (CRT fixed-prime avoidance), and Stage 81 (explicit square obstruction). The existing G75.0 closed signed Type II route is not restarted. Related parity theory: T. Tao, *A general parity problem obstruction* (2014), https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/ ; *The linear sieve and Chen's theorem* (2015), https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/ . Related non-refereed research on the same rough-prime majority approach was found; no priority or novelty asserted. The first missing existence theorem is still O78.1.

## K — Elementary sufficient condition

For every even N>=8, let z=floor(cuberoot(N-3)). T consists of ordered-by-size odd endpoint pairs 3<=p<q, p+q=N, surviving the square-start sieve at primes r<=z. Each endpoint has Omega equal to 1 or 2. Let PP, PS, SP, SS count the four respective classes, U=2PP+PS+SP count prime endpoints, and V=PP+PS+SP+SS count pairs. Then R=PP, and L=U-V=PP-SS=-sum_{(p,q) in T}(lambda(p)+lambda(q))/2. Thus R>=max(0,L). L>=1 on H would suffice to prove the Sánchez Conjecture, but has not been proved. A sign-sensitive identity is not a parity-breaking estimate. U>V is a stronger sufficient criterion, not assumed as a theorem. No independent proof of a uniform positive lower bound was obtained.

## C — Computation

All even N=8..100000 tested (49,997 targets), including 35,947 residual targets. Python (NumPy least-prime-factor sieve) and C++ (trial factorization) agree on the reported aggregate counts and sample values. On H: PP=18,626,980; PS=10,967,886; SP=6,754,832; SS=3,931,535; min L=2; no nonpositive L. On 14,050 other targets, no nonpositive L either. The experiment does not establish a residual-specific advantage or an asymptotic constant. The sum of Liouville products PP+SS-PS-SP is nonpositive on 45 residual targets (e.g. N=28: PP=2, PS=3, SP=1, SS=0). This refutes universal strict positivity of that product statistic, not the conjecture. Finite checks are not a proof.

## K — Local obstruction, extension of existing CRT argument

For any even W>=2, any even a in [0,W), any finite set P of odd primes, and any M, there exists N in H with N>M, N=a mod W, and 2p<N and N-p composite for all p in P. Choose pairwise distinct odd primes r,s,t_p coprime to W. Use CRT with N=a mod W, N=0 mod r, N=1 mod s, N=p mod t_p. Arbitrarily large solutions have proper divisors r of N/2, s of N-1, and t_p of N-p. Thus H meets every even class of each fixed wheel and can avoid any fixed list of summands within that class. This does not exclude other summands or rule out every arithmetic argument. Checked all 1,275 even classes of W=30,210,2310 with P={3,5,7} using exact CRT arithmetic. The argument is elementary and not a literature novelty claim.

## Stop / open obligation

A majority among single-number rough survivors does not imply a majority after imposing reflected joint survival. The missing uniform estimate is U(N)>V(N) for N in H, or a genuinely weaker independent sufficient criterion for O78.1. Neither a fixed wheel nor bounded summand exclusions provide it. Ordinary unsigned sieve statistics are not sufficient to determine the Liouville signs in the joint set. The exact signed statistic uses genuine factor parity, so the existing coarse deletion no-go does not refute it; no positive estimate has been derived. Do not restart the same majority conjecture or signed Type II line without new input. The original universal statement remains open; no publication, merge, or push was made in this stage.

Reproduce: `python verify_parity.py` (NumPy), `g++ -O3 -std=c++17 verify_parity.cpp -o verify_parity && ./verify_parity`, `python verify_residue_classes.py`. See Verification.log for outputs. Computational scopes and algebraic conclusions are explicitly distinct.
