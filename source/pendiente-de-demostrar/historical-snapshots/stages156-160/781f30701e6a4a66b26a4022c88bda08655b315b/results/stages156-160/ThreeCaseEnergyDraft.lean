import Mathlib

/-! Stage 156 corrected revision of Stage 153: finite algebraic interfaces only. Draft, not compiled.
The Plancherel and real-power inputs must be established separately. -/
namespace ThreeCaseEnergyDraft

theorem finite_product_domination {i : Type*} (s : Finset i)
    (f g : i → ℝ) (hf : ∀ j ∈ s, 0 ≤ f j)
    (hfg : ∀ j ∈ s, f j ≤ g j) :
    (∏ j ∈ s, f j) ≤ ∏ j ∈ s, g j := by
  exact Finset.prod_le_prod₀ hf hfg

theorem scalar_energy_bound {a b d : ℝ} (_ha : 0 ≤ a) (_hb : 0 ≤ b)
    (hd : |d| ≤ a+b) : d^2 ≤ 2*a^2+2*b^2 := by
  have h := abs_le.mp hd
  have hp : 0 ≤ a+b-d := by linarith [h.2]
  have hm : 0 ≤ a+b+d := by linarith [h.1]
  nlinarith [mul_nonneg hp hm, sq_nonneg (a-b)]

theorem signed_error_transfer {p s a b e : ℝ}
    (hp : |p-a| ≤ e) (hs : |s-b| ≤ e) :
    |(p-s)-(a-b)| ≤ 2*e := by
  have h1 := abs_le.mp hp
  have h2 := abs_le.mp hs
  rw [abs_le]
  constructor <;> linarith [h1.1,h1.2,h2.1,h2.2]

#print axioms finite_product_domination
#print axioms scalar_energy_bound
#print axioms signed_error_transfer
end ThreeCaseEnergyDraft
