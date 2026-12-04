import Mathlib

/-! Local centered moments, not a prime-tuple or Poisson-limit proof. -/
namespace ThreeCaseHigherMoments

theorem local_centered_third (p : ℚ) (hp0 : p ≠ 0) (hp1 : p ≠ 1) :
    (1/p)*(1/(p-1))^3 + ((p-1)/p)*(-1/(p-1)^2)^3 =
      (p-2)/(p-1)^5 := by
  have h : p-1 ≠ 0 := sub_ne_zero.mpr hp1
  field_simp [hp0, h]
  ring

theorem local_centered_fourth (p : ℚ) (hp0 : p ≠ 0) (hp1 : p ≠ 1) :
    (1/p)*(1/(p-1))^4 + ((p-1)/p)*(-1/(p-1)^2)^4 =
      (p^2-3*p+3)/(p-1)^7 := by
  have h : p-1 ≠ 0 := sub_ne_zero.mpr hp1
  field_simp [hp0, h]
  ring

#print axioms local_centered_third
#print axioms local_centered_fourth
end ThreeCaseHigherMoments
