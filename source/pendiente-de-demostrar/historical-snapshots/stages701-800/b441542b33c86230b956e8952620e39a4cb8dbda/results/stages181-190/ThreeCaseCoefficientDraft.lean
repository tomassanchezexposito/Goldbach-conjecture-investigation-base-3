import Mathlib

/-! Stage 181 correction of Stage 172: finite algebraic interfaces for the fixed-order moment expansion.
Not a formalization of beta integrals, Taylor remainders or prime distribution. -/
namespace ThreeCaseCoefficientDraft

theorem weighted_signed_coefficients {ι : Type*} (s : Finset ι)
    (p q a b m : ι → ℝ) :
    (∑ i ∈ s, (p i * q i - a i * b i) * m i) =
      (∑ i ∈ s, p i * q i * m i) - (∑ i ∈ s, a i * b i * m i) := by
  calc
    _ = ∑ i ∈ s, (p i * q i * m i - a i * b i * m i) := by
      apply Finset.sum_congr rfl
      intro i _hi
      ring
    _ = _ := Finset.sum_sub_distrib (fun i => p i * q i * m i) (fun i => a i * b i * m i)

theorem alternating_product (k i : ℕ) (hi : i ≤ k) :
    (-1 : ℝ)^i * (-1 : ℝ)^(k-i) = (-1 : ℝ)^k := by
  rw [← pow_add, Nat.add_sub_of_le hi]

#print axioms weighted_signed_coefficients
#print axioms alternating_product
end ThreeCaseCoefficientDraft
