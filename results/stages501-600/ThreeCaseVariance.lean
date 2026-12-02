import Mathlib

/-! Exact local algebra and finite variance transfer; no analytic theorem is formalized. -/
namespace ThreeCaseVariance

theorem local_second_moment (p : ℚ) (hp0 : p ≠ 0) (hp1 : p ≠ 1) :
    (1/p)*(p/(p-1))^2 + ((p-1)/p)*(1-1/(p-1)^2)^2 =
      1+1/(p-1)^3 := by
  have h : p-1 ≠ 0 := sub_ne_zero.mpr hp1
  field_simp [hp0, h] <;> ring

theorem local_shift_moment (p : ℚ) (hp1 : p ≠ 1) (hp2 : p ≠ 2) :
    (1-1/(p-1)^2)*(1+1/((p-1)*(p-2))) = 1+1/(p-1)^3 := by
  have h1 : p-1 ≠ 0 := sub_ne_zero.mpr hp1
  have h2 : p-2 ≠ 0 := sub_ne_zero.mpr hp2
  field_simp [h1, h2] <;> ring

theorem local_divisor_second_moment (p : ℚ)
    (hp0 : p ≠ 0) (hp1 : p ≠ 1) (hp2 : p ≠ 2) :
    (1-1/(p-1)^2)^2*(1+2/(p*(p-2))+1/(p*(p-2)^2)) =
      1+1/(p-1)^3 := by
  have h1 : p-1 ≠ 0 := sub_ne_zero.mpr hp1
  have h2 : p-2 ≠ 0 := sub_ne_zero.mpr hp2
  field_simp [hp0, h1, h2] <;> ring

#print axioms local_second_moment
#print axioms local_shift_moment
#print axioms local_divisor_second_moment
end ThreeCaseVariance
