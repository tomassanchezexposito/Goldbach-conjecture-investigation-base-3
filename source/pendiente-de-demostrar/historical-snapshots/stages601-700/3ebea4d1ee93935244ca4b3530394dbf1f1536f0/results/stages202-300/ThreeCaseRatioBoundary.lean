import Mathlib

/-! Exact elementary interface between a cube cutoff and a factor ratio.
No assertion of the existence of a prime pair or of either sieve count. -/
namespace ThreeCaseRatioBoundary

theorem cube_ratio_exclusion {x r q : ℕ}
    (hprod : r * q ≤ x) (hrough : x < r ^ 3) (hratio : r ^ 2 ≤ q) :
    False := by
  have h : r ^ 3 ≤ r * q := by
    calc
      r ^ 3 = r * (r ^ 2) := by ring
      _ ≤ r * q := Nat.mul_le_mul_left r hratio
  omega

theorem cube_ratio_selector {x r q : ℕ}
    (hprod : r * q ≤ x) (hrough : r = 1 ∨ x < r ^ 3)
    (hratio : r ^ 2 ≤ q) : r = 1 := by
  rcases hrough with h | h
  · exact h
  · exact False.elim (cube_ratio_exclusion hprod h hratio)

#print axioms cube_ratio_exclusion
#print axioms cube_ratio_selector
end ThreeCaseRatioBoundary
