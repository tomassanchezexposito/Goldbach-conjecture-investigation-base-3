import SanchezThreeCases.Defs

set_option autoImplicit false

namespace SanchezThreeCases

/-- OPEN proposition, not a proof, theorem or assumed axiom. -/
def sanchez_three_cases_conjecture : Prop :=
  ∀ N : Nat, 4 ≤ N → N % 2 = 0 → ThreeCases N

/-- OPEN equivalent residual proposition. -/
def residual_conjecture : Prop :=
  ∀ N : Nat, H N → CaseThree N

/-- Distinct statement: ordinary strong Goldbach permits equal summands. -/
def strong_goldbach_conjecture : Prop :=
  ∀ N : Nat, Eligible N → ∃ p q, IsPrime p ∧ IsPrime q ∧ N = p + q

end SanchezThreeCases
