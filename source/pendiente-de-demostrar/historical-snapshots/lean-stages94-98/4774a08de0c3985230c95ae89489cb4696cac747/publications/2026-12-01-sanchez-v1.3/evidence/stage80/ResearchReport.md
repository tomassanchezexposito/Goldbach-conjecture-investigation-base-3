# Stage 80 — Exceptional sets and arithmetic obstructions

**Status.** Universal three-case coverage and strong Goldbach remain open. O78.1 is unchanged: for each residual even target, prove a reflected survivor. No direct Type II proof was restarted. This work proves exact finite-set reductions and an elementary fixed-finite-prime obstruction; it gives no counterexample or universal existence theorem.

## Exact sets and Lean results

For cutoff $X$, let $E_3(X)$ be the even $N$, $4\le N\le X$, failing inclusive three-case coverage; let $E_G(X)$ be those with no prime pair; and let $E_0(X)$ be residual targets whose finite reflected sieve has no survivor. `ThreeCaseExceptional.lean` proves

$$E_3(X)=E_0(X),\qquad E_3(X)\subseteq E_G(X),\qquad |E_3(X)|=|E_0(X)|\le |E_G(X)|.$$

It also transfers any externally supplied bound on $|E_G(X)|$ to both other counts. An analytic estimate is a theorem hypothesis, not a custom axiom. The implication is one-way; its converse retains the boundary obligation recorded in Stage 77.

If residual $N$ has no prime pair, every odd prime $p<N/2$ has composite complement $N-p$. Lean gives an explicit nontrivial factorization and proves the origin-3 reflected-endpoint version. The no-pair premise is necessary: residual membership alone allows a surviving pair.

## Fixed finite-prime obstruction

For finite odd-prime $P$, fix odd prime $r_0$ and choose distinct odd primes $q_p>\max(P\cup\{r_0\})$. CRT gives a class satisfying

$$N\equiv0\pmod4,\quad N\equiv1\pmod{r_0},\quad N\equiv p\pmod{q_p}\ (p\in P).$$

For sufficiently large members, $q_p\mid N-p$ and $N-p>q_p$, while $r_0\mid N-1$ and $N-1>r_0$. Also $N/2$ is even and greater than $2$. Thus infinitely many residual targets have composite complements for every $p\in P$. Choosing $N>\max(P)$ handles natural subtraction. This standard CRT argument obstructs any fixed finite summand set, not the full sieve whose cutoff grows with $N$; no novelty is claimed. Python checks reproducible progressions; the infinite-family proof is given here, not encoded in Lean.

## Propagation, novelty and literature

Stage 78 already formalizes the residual sieve and cardinality identity; Stage 79 covers intersection counts and the least-prime telescope, including R79.1. The inspected Stage 77–79 sources did not contain these finite exception sets, zero-survivor correspondence or bound transfer. O78.1, O75.1, G75.0 and R79.1 were reviewed; no unchanged existence proof was repeated.

No justified map from a hypothetical exception to further exceptions was found. The local inferences fail: for $N=16,p=7$, $N-p=9$ is composite but $(N+2)-p=11$ and $3N-p=41$ are prime. This does not test an implication conditional on a genuine Goldbach exception; none is known. The missing lemma is a transformation preserving all prime-pair failures with controlled multiplicity. Pintz and Zhao estimate exceptions directly; the reviewed sources provide no such propagation rule. The deletion-stability gate rules out inferring prime survivors from finite CRT avoidance; the parity gate has no parity-breaking input here. Close this route.

- Pintz, [arXiv:1804.09084v2](https://arxiv.org/abs/1804.09084), Theorem 1: $E(X)<X^{0.72}$ beyond an **ineffective** threshold. Bhowmik–Grimmelt, [Analysis Mathematica 52 (2026)](https://doi.org/10.1007/s10476-026-00191-z), §6, restates the ineffective estimate; its explicit major-arc formula does not make that bound effective.
- Zhao, [arXiv:2511.05631v2](https://arxiv.org/abs/2511.05631v2), Theorem 1.1 (23 Jan 2026): preprint claim $E(X)=O(X^{0.7})$, with ineffective constant; not independently reviewed or formalized here. Bhowmik–Grimmelt still reports Pintz's $0.72$ result.
- Oliveira e Silva, Herzog and Pardi, [2014 computational record](https://sweet.ua.pt/tos/bib/4.12.html): even Goldbach checked through $4\cdot10^{18}$ and an auxiliary odd range through $8.37\cdot10^{26}$. Finite evidence only.

## Verification and limits

Lean 4.36.0 compiles the added theorems. Printed dependencies are only `propext`, `Classical.choice`, and `Quot.sound`; there is no `sorry`, `admit`, custom axiom or existence assumption. Python compares trial division and deterministic 64-bit Miller–Rabin on $0\ldots10{,}000$, then checks all 4,999 even targets through 10,000: set identities, inclusion, and sieve/primality agreement. It finds no exceptions in that range and checks four members of each of four CRT progressions. These finite checks do not prove infinitude or universal coverage. No independent human review was performed. Historical files were preserved; no installation, commit, push or GitHub publication occurred.
