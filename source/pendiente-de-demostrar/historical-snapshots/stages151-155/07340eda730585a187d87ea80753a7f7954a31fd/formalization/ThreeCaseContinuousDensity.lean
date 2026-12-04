import ThreeCaseMomentTransfer
import Mathlib.Analysis.SpecialFunctions.Log.Deriv

/-! Stage 116: calculus of the continuous semiprime profile.
No prime-distribution estimate is asserted in this file. -/
namespace ThreeCaseContinuousDensity

noncomputable def primitive (T y : ℝ) : ℝ :=
  (Real.log y - Real.log (T-y))/(2*T)

theorem primitive_hasDerivAt {T y : ℝ} (hy : 0 < y) (hT : y < T) :
    HasDerivAt (primitive T) (1/(2*y*(T-y))) y := by
  have ht : 0 < T := lt_trans hy hT
  have hd : 0 < T-y := sub_pos.mpr hT
  have h1 := Real.hasDerivAt_log (ne_of_gt hy)
  have h2 := ((hasDerivAt_id y).const_sub T).log (ne_of_gt hd)
  have h := (h1.sub h2).div_const (2*T)
  change HasDerivAt (primitive T) ((y⁻¹ - -1 / (T-y))/(2*T)) y at h
  have he : (y⁻¹ - -1 / (T-y))/(2*T) = 1/(2*y*(T-y)) := by
    field_simp [ne_of_gt hy, ne_of_gt ht, ne_of_gt hd]
    ring
  rwa [he] at h

theorem primitive_deriv {T y : ℝ} (hy : 0 < y) (hT : y < T) :
    deriv (primitive T) y = 1/(2*y*(T-y)) :=
  (primitive_hasDerivAt hy hT).deriv

theorem primitive_difference {T l : ℝ} (hl : 0 < l) (hT : 2*l ≤ T) :
    primitive T (T-l) - primitive T l =
      (Real.log (T-l) - Real.log l)/T := by
  have ht : 0 < T := by linarith
  unfold primitive
  rw [show T-(T-l)=l by ring]
  field_simp [ne_of_gt ht]
  ring

theorem density_log_ratio {T l : ℝ} (hl : 0 < l) (hT : 2*l ≤ T) :
    primitive T (T-l) - primitive T l = Real.log ((T-l)/l)/T := by
  rw [primitive_difference hl hT, Real.log_div (by linarith : T-l ≠ 0) (ne_of_gt hl)]

theorem density_at_cubic {T : ℝ} (hT : 0 < T) :
    primitive T (T-T/3) - primitive T (T/3) = Real.log 2/T := by
  rw [density_log_ratio (by positivity : 0 < T/3) (by linarith)]
  congr 2
  field_simp [ne_of_gt hT]
  ring

#print axioms primitive_hasDerivAt
#print axioms primitive_deriv
#print axioms primitive_difference
#print axioms density_log_ratio
#print axioms density_at_cubic
end ThreeCaseContinuousDensity
