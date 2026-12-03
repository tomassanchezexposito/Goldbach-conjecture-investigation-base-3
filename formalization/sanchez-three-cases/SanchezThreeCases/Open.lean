import SanchezThreeCases.Defs

/-!
# OPEN: the three-case conjecture

The universal statement below is the author's conjecture. It is NOT proved here.
Its proof is the only `sorry` in this project, and it is marked as open on purpose.
Do not remove the `sorry` without a complete, independently checked proof.
-/

namespace SanchezThreeCases

/-- OPEN. The author's three-case conjecture: every even `N ≥ 4` satisfies `ThreeCases N`. -/
theorem sanchez_three_cases_conjecture :
    ∀ N, 4 ≤ N → N % 2 = 0 → ThreeCases N := by
  sorry

end SanchezThreeCases
