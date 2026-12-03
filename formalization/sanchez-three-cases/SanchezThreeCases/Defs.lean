import Lean

set_option autoImplicit false

namespace SanchezThreeCases

/-- Elementary primality: no proper divisor at least two. -/
def IsPrime (p : Nat) : Prop :=
  2 ≤ p ∧ ∀ d, 2 ≤ d → d < p → ¬ (d ∣ p)

/-- Composite excludes zero and one. -/
def Composite (n : Nat) : Prop := 2 ≤ n ∧ ¬ IsPrime n

def Eligible (N : Nat) : Prop := 4 ≤ N ∧ N % 2 = 0

def CaseOne (N : Nat) : Prop := ∃ p, IsPrime p ∧ N = p + 1

def CaseTwo (N : Nat) : Prop := ∃ p, IsPrime p ∧ N = 2 * p

def CaseThree (N : Nat) : Prop :=
  ∃ p q, IsPrime p ∧ IsPrime q ∧ p < q ∧ N = p + q

def ThreeCases (N : Nat) : Prop := CaseOne N ∨ CaseTwo N ∨ CaseThree N

/-- Residual targets in the author's formulation. -/
def H (N : Nat) : Prop :=
  Eligible N ∧ Composite (N - 1) ∧ Composite (N / 2)

end SanchezThreeCases
