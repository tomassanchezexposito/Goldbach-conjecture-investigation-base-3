# Stages 88–90 — Signed balance, sharp deficit, and residual coverage (L0)

## Gate and scope
Canonical LEDGER and Stage 87 source inspected. K82-PARITY is the known identity to formalize, not a novelty claim. The first missing formal result is a machine-checked link between Mathlib's genuine Liouville function and the exact late survivor partition. Stages 89–90 add the sharp abstract marginal lower bound and the exact bad-balance partition, not a renewed direct existence attack. The universal O78.1 is unchanged; G75.0 remains closed. The relevant background includes T. Tao, A general parity problem obstruction (2014), https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/ . The sharp intersection inequality is classical inclusion-exclusion (Fréchet bound).

## Stage 88
Use the existing LateClass finsets and Mathlib ArithmeticFunction.liouville (integer values). On every late endpoint, lambda=-1 for primes and +1 for semiprimes, including squares. The finite signed score sum is exactly 2 Delta, where Delta=PP-SS=U-V and R=Delta+SS on even N>=8. No analytic sign estimate is assumed.

## Stage 89
Let L=PP+PS and Q=PP+SP be left and right prime marginals; V is the number of late pairs. Then max(0,L+Q-V)<=PP<=min(L,Q). The lower bound is optimal among abstract four-cell tables with fixed marginals, not asserted sharp for genuine primes at a fixed target. Thus marginals alone cannot force a larger lower bound. On the genuine sieve, R>0 iff Delta>-SS, a weaker exact criterion than Delta>0. The abstract converse example is not an actual counterexample on H.

## Stage 90
Let BadBalance(X)={N in H, N<=X, Delta<=0} and CoveredBadBalance={N in BadBalance, R>0}. Then BadBalance is the disjoint union of the existing ThreeCaseExceptions and CoveredBadBalance. Hence the failure count is exactly the bad-balance count minus its covered part. Universal coverage is equivalent to resolving R>0 only on residual targets with nonpositive signed balance; all positive balances are automatically covered. An explicit finite bridge theorem assumes both finite coverage through K and a positive tail, and proves coverage. No threshold or tail estimate is supplied.

## Stop and evidence
The three formalization tasks are independent of new analytic assumptions. The abstract bounds survive in arbitrary four-cell models and therefore cannot remove the parity obstruction. Deleting prime support in the coarse model may destroy a pair while preserving asymptotics; exact genuine-prime identities are not preserved under deletion. Do not infer universal positivity from aggregate K85.1/K86.1. No finite range extension. Initial CI run 46693327719 checked the ten Stage 88 axiom rows but rejected an unnecessary tactic sequencing combinator under warnings-as-errors. The sequence was simplified without weakening the audit. Corrected CI certification pending; 32 new theorem audits proposed (157 total), strict pinned build and historical hashes. No human peer review or universal proof claimed. Main and SSRN unchanged.
