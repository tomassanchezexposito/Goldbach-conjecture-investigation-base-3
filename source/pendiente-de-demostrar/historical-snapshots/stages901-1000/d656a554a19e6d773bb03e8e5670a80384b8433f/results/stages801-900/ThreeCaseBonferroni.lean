import Mathlib

/-! Local interval-transfer algebra, not a prime-moment theorem. -/
namespace ThreeCaseBonferroni

theorem interval_transfer (l u l' u' x z e w : ℝ)
    (hx : l ≤ x) (hxu : x ≤ u) (hz : l' ≤ z) (hzu : z ≤ u')
    (hl : |l - l'| ≤ e) (hu : |u - u'| ≤ e)
    (hw : u' - l' ≤ w) : |x - z| ≤ e + w := by
  have hl' := abs_le.mp hl
  have hu' := abs_le.mp hu
  apply abs_le.mpr
  constructor
  · linarith [hl'.1]
  · linarith [hu'.2]

theorem interval_radius (l u x : ℝ) :
    (u - l) / 2 ≤ max (x - l) (u - x) := by
  have h₁ := le_max_left (x - l) (u - x)
  have h₂ := le_max_right (x - l) (u - x)
  linarith

#print axioms interval_transfer
#print axioms interval_radius
end ThreeCaseBonferroni
