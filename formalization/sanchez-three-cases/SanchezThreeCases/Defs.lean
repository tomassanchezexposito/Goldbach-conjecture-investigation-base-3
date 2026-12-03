/-!
# Definitions for the three-case formulation

A natural number `p` is prime in the elementary sense: `2 ≤ p` and no `d` with `2 ≤ d < p`
divides `p`. This avoids depending on Mathlib.

For an even `N ≥ 4` the author's three cases are:
* case 1: `N = p + 1` with `p` prime;
* case 2: `N = 2p` with `p` prime;
* case 3: `N = p + q` with `p < q` both prime.
-/

namespace SanchezThreeCases

/-- Elementary primality. -/
def IsPrime (p : ℕ) : Prop :=
  2 ≤ p ∧ ∀ d, 2 ≤ d → d < p → ¬ (d ∣ p)


/-- Case 1: `N = p + 1`. -/
def CaseOne (N : ℕ) : Prop := ∃ p, IsPrime p ∧ N = p + 1

/-- Case 2: `N = 2p`. -/
def CaseTwo (N : ℕ) : Prop := ∃ p, IsPrime p ∧ N = 2 * p

/-- Case 3: `N = p + q` with `p < q` prime. -/
def CaseThree (N : ℕ) : Prop := ∃ p q, IsPrime p ∧ IsPrime q ∧ p < q ∧ N = p + q

/-- The three-case statement for a single `N`. -/
def ThreeCases (N : ℕ) : Prop := CaseOne N ∨ CaseTwo N ∨ CaseThree N

end SanchezThreeCases
