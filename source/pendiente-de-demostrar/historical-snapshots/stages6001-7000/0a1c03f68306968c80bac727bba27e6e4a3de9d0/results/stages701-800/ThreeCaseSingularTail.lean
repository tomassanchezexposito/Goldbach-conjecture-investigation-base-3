import Mathlib

/-! Exact single-factor threshold and expected factor increment.
No assertion about a prime correlation or an asymptotic distribution. -/
namespace ThreeCaseSingularTail

theorem reciprocal_threshold (p k : ℚ) (hp : 2 < p) (hk : 0 < k)
    (h : p < k + 2) : 1 / k < 1 / (p - 2) := by
  have hp2 : 0 < p - 2 := by linarith
  apply (div_lt_div_iff₀ hk hp2).2
  linarith

theorem factor_mean (p : ℚ) (hp0 : p ≠ 0) (hp2 : p ≠ 2) :
    (1 - 1/p) + (1/p)*((p-1)/(p-2)) = 1 + 1/(p*(p-2)) := by
  have h : p - 2 ≠ 0 := sub_ne_zero.mpr hp2
  field_simp [hp0, h]
  ring

#print axioms reciprocal_threshold
#print axioms factor_mean
end ThreeCaseSingularTail
