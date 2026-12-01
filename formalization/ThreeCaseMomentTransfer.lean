import ThreeCaseWheel
import Mathlib.Data.Real.Basic

/-! Stage 110: finite second-moment transfer. All analytic inputs are hypotheses. -/
namespace ThreeCaseMomentTransfer
open scoped BigOperators
open ThreeCaseCoverage ThreeCaseSieve ThreeCaseSignedBalance
open ThreeCaseBalanceCoverage ThreeCaseResidualCounting ThreeCaseExceptional

theorem bad_error_square {d m c : ℝ} (hd : d ≤ 0) (hm : c ≤ m) (hc : 0 ≤ c) :
    c^2 ≤ (d-m)^2 := by
  have h : 0 ≤ m-d-c := by linarith
  have h' : 0 ≤ m-d+c := by linarith
  nlinarith [mul_nonneg h h']

theorem bad_error_stronger {d m : ℝ} (hd : d ≤ 0) (hm : 0 ≤ m) :
    m^2+d^2 ≤ (d-m)^2 := by
  nlinarith [mul_nonneg (neg_nonneg.mpr hd) hm]

theorem square_count_bound {ι : Type*} (T B : Finset ι) (e : ι → ℝ) (c : ℝ)
    (hsub : B ⊆ T) (hlarge : ∀ i ∈ B, c^2 ≤ (e i)^2) :
    (B.card : ℝ)*c^2 ≤ ∑ i ∈ T, (e i)^2 := by
  classical
  calc
    _ = ∑ _i ∈ B, c^2 := by simp [mul_comm]
    _ ≤ ∑ i ∈ B, (e i)^2 := Finset.sum_le_sum hlarge
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg hsub (fun i _ _ => sq_nonneg (e i))

theorem square_count_div {ι : Type*} (T B : Finset ι) (e : ι → ℝ) (c : ℝ)
    (hc : 0 < c) (hsub : B ⊆ T) (hlarge : ∀ i ∈ B, c^2 ≤ (e i)^2) :
    (B.card : ℝ) ≤ (∑ i ∈ T, (e i)^2)/c^2 := by
  apply (le_div_iff₀ (sq_pos_of_pos hc)).mpr
  exact square_count_bound T B e c hsub hlarge

theorem bad_balance_square_bound (X : ℕ) (m : ℕ → ℝ) (c : ℝ)
    (hc : 0 ≤ c) (hm : ∀ N ∈ Hset X, c ≤ m N) :
    ((BadBalance X).card : ℝ)*c^2 ≤ ∑ N ∈ Hset X, ((Delta N : ℝ)-m N)^2 := by
  classical
  apply square_count_bound
  · intro N hN
    exact (Finset.mem_filter.mp hN).1
  · intro N hN
    have hh := Finset.mem_filter.mp hN
    have hd : (Delta N : ℝ) ≤ 0 := by exact_mod_cast hh.2
    exact bad_error_square hd (hm N hh.1) hc

theorem coverage_exception_square_bound (X : ℕ) (m : ℕ → ℝ) (c : ℝ)
    (hc : 0 ≤ c) (hm : ∀ N ∈ Hset X, c ≤ m N) :
    ((ThreeCaseExceptions X).card : ℝ)*c^2 ≤ ∑ N ∈ Hset X, ((Delta N : ℝ)-m N)^2 := by
  have hcard : ((ThreeCaseExceptions X).card : ℝ) ≤ (BadBalance X).card := by
    exact_mod_cast exceptions_card_le_bad X
  exact (mul_le_mul_of_nonneg_right hcard (sq_nonneg c)).trans
    (bad_balance_square_bound X m c hc hm)

theorem strict_budget_forces_empty {ι : Type*} (T B : Finset ι) (e : ι → ℝ) (c : ℝ)
    (hc : 0 < c) (hsub : B ⊆ T) (hlarge : ∀ i ∈ B, c^2 ≤ (e i)^2)
    (hbudget : (∑ i ∈ T, (e i)^2) < c^2) : B = ∅ := by
  classical
  by_contra hn
  have hpos : 0 < B.card := Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr hn)
  have hc1 : (1 : ℝ) ≤ B.card := by exact_mod_cast hpos
  have hb := square_count_bound T B e c hsub hlarge
  have hh := mul_le_mul_of_nonneg_right hc1 (sq_nonneg c)
  rw [one_mul] at hh
  linarith

theorem bad_refined_square_bound {ι : Type*} (T B : Finset ι) (d m : ι → ℝ)
    (hsub : B ⊆ T) (hd : ∀ i ∈ B, d i ≤ 0) (hm : ∀ i ∈ B, 0 ≤ m i) :
    (∑ i ∈ B, (m i)^2+(d i)^2) ≤ ∑ i ∈ T, (d i-m i)^2 := by
  classical
  calc
    _ ≤ ∑ i ∈ B, (d i-m i)^2 := Finset.sum_le_sum (fun i hi => bad_error_stronger (hd i hi) (hm i hi))
    _ ≤ _ := Finset.sum_le_sum_of_subset_of_nonneg hsub (fun i _ _ => sq_nonneg (d i-m i))

#print axioms bad_error_square
#print axioms bad_error_stronger
#print axioms square_count_bound
#print axioms square_count_div
#print axioms bad_balance_square_bound
#print axioms coverage_exception_square_bound
#print axioms strict_budget_forces_empty
#print axioms bad_refined_square_bound
end ThreeCaseMomentTransfer
