import Mathlib

/-! Stage 133: elementary transfer and exponent bookkeeping.
Draft source; not built with the pinned Lean toolchain in this execution.
No analytic distribution theorem is asserted. -/
namespace ThreeCaseTransferDraft

theorem sparse_square {R : Type*} [CommRing R] (a b d : R) (h : b = a-d) :
    b^2 = a^2-d*a-d*b := by
  rw [h]
  ring

theorem bracket_error {a b x m e : ℝ} (ha : m-e ≤ a) (hab : a ≤ x)
    (hbc : x ≤ b) (hb : b ≤ m+e) : |x-m| ≤ e := by
  rw [abs_le]
  constructor <;> linarith

theorem major_exponent_slack {r : ℝ} (hr : r < 1/12) :
    (3/4 : ℝ)+2*r < 1 ∧ (5/6 : ℝ)+2*r < 1 ∧
    (1/2 : ℝ)+4*r < 1 ∧ (2/3 : ℝ)+3*r < 1 := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

theorem cutoff_parameters {e : ℝ} (he : 0 < e) (he' : e < 1/12) :
    0 < (1/12 : ℝ)-e/2 ∧
    (1/12 : ℝ)-e/2 < (1/12 : ℝ)-e/4 ∧
    (1/12 : ℝ)-e/4 < 1/12 ∧
    0 < 1-e ∧ 1-e < 1 ∧
    1-((1/12 : ℝ)-e/2)*(1-e) < (11/12 : ℝ)+e ∧
    1-((1/12 : ℝ)-e/4) < (11/12 : ℝ)+e := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · linarith
  · linarith
  · linarith
  · linarith
  · linarith
  · nlinarith [sq_nonneg e]
  · linarith

#print axioms sparse_square
#print axioms bracket_error
#print axioms major_exponent_slack
#print axioms cutoff_parameters
end ThreeCaseTransferDraft
