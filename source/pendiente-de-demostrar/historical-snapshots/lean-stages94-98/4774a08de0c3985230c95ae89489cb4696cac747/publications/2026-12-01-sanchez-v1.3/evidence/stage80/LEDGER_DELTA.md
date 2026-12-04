# Stage 80 ledger delta — exceptional sets and arithmetic obstructions

## Scope and gate

Worked in `stage80/` against Lean 4.36.0 and the existing Mathlib/Stage 77–79 builds. Read `LEDGER_CANONICAL.md`, the Stage 78 and Stage 79 deltas, and `ThreeCaseCoverage.lean`, `ThreeCaseSieve.lean`, and `stage79/ThreeCaseIntersections.lean`. Reviewed O78.1, O75.1, G75.0 and R79.1. No corresponding exact finite exceptional-set formalization was found in those inspected files. This is a scoped novelty check, not a claim of exhaustive literature novelty.

## Results

1. **Exact finite exceptional sets (Lean theorem).** Defined the author's inclusive three-case failure set, strong-Goldbach failure set, and residual zero-survivor set through cutoff $X$. Proved exact equality of the first and third, inclusion of the first in the Goldbach set, exact cardinality equality, and the resulting cardinality inequality. Proved transfer of any externally supplied strong-Goldbach exceptional-set upper bound. External analytic estimates remain explicit theorem hypotheses; none was added as an axiom.
2. **Arithmetic restriction (Lean theorem).** Given residual $N$ and no Goldbach pair, each odd prime $p<N/2$ has a composite complement $N-p$. Formalized explicit nontrivial factorization and its reflected origin-3 coordinate version. The no-pair premise is required.
3. **Fixed finite set obstruction (elementary proof and executable checks).** For every finite set of odd primes $P$, CRT with pairwise distinct auxiliary primes proves infinitely many $N\equiv0\pmod4$, $N\equiv1\pmod{r_0}$ for which all $N-p$ ($p\in P$) are composite. Size conditions ensure proper factors and valid natural subtraction. This obstructs a fixed finite collection of summands only. It is not a Goldbach counterexample, and no novelty claim is made. The full CRT theorem is documented in the report and exercised by reproducible Python instances; it is not formalized in Lean.
4. **Propagation feasibility (closed).** No justified transformation preserving all prime-pair failures with controlled multiplicity was found. Local translation/scaling preservation inferences are refuted by $N=16,p=7$: $N-p=9$ is composite, but $(N+2)-p=11$ and $3N-p=41$ are prime. These examples do not settle a conditional implication from a genuine exception. The missing lemma is a globally valid exception-preserving transformation and multiplicity control. Pintz and Zhao estimate exceptions directly; no propagation mechanism was found in the reviewed material. Apply deletion-stability and parity gates: finite CRT avoidance does not imply genuine-prime survival, and no parity-breaking input is available. No contradiction with an external bound follows.

## Status and open obligations

- O78.1 remains unchanged: prove a reflected survivor for each residual target. **The direct existence investigation is closed for this stage**; no universal proof was obtained and the unchanged obligation is not restarted.
- O75.1 and G75.0 remain as recorded. R79.1 remains unchanged and was not reused as a substitute for exception control.
- Strong Goldbach and the author's universal three-case conjecture remain open. The formal inclusion gives a transfer direction for upper bounds, not existence.
- Literature distinctions: Pintz's 2018 published/preprint result states an $X^{0.72}$ exceptional bound beyond an ineffective threshold; Zhao v2 (2025/2026 preprint) claims $O(X^{0.7})$ with ineffective constant and was not independently verified here. Bhowmik–Grimmelt (2026 published) reviews the former and supplies an explicit major-arc formula, not an effective version of that exceptional bound. Oliveira e Silva–Herzog–Pardi give finite computation only.

## Verification and preservation

`ThreeCaseExceptional.lean` compiles with no `sorry`, `admit`, custom mathematical axioms or circular existence assumptions. Its axiom audit contains only Lean/Mathlib foundations (`propext`, `Classical.choice`, `Quot.sound`; `CompositeNat` itself has no dependencies). `verify_exceptional.py` uses independent trial-division and deterministic Miller–Rabin primality checks; see `Verification.log` for the bounded checks and CRT instances. Finite evidence is not a universal proof.

Historical source hashes were unchanged at final audit:

| File | SHA-256 |
|---|---|
| `LEDGER_CANONICAL.md` | `f2a04679ede013584a45445e2375ea174c2635ee08a4212e609399e8241520ca` |
| `LEDGER_DELTA.md` | `d356d191bf7b56b09499007e39bd462d83ea347e3189965640421f604cb61b1c` |
| `ThreeCaseCoverage.lean` | `659fcd9e61ab94eb24fc24949b91d3750474ccc2e4a0be5fdc9a72d0d59a3a39` |
| `ThreeCaseSieve.lean` | `265aa8d22a233e36f57c98a6d9491c5ec6876c74f128346c81858b92f0029f17` |
| `stage79/ThreeCaseIntersections.lean` | `2119e20f69829ed797e9c783cb43598953ecac2976201c543c0a1de944015bb1` |
| `stage79/LEDGER_DELTA.md` | `e7773f14f5fb2e2e7085e99add5f701a95c4eac1970e1a69fe350da318b9845a` |

No historical file was edited. No software was reinstalled; no commit, push or GitHub publication was made.
