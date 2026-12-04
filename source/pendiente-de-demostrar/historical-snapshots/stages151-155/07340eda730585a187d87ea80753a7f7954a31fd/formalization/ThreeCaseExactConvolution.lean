import ThreeCaseContinuousDensity
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Algebra.Polynomial.Eval.Degree
import Mathlib.Data.Finset.NatAntidiagonal

/-! Stages 121–123: exact interval calculus and radix/convolution algebra. -/
namespace ThreeCaseExactConvolution
open scoped BigOperators
open MeasureTheory Set Polynomial
open ThreeCaseContinuousDensity

theorem density_integral {T l : ℝ} (hl : 0 < l) (hT : 2*l ≤ T) :
    (∫ y in l..(T-l), 1/(2*y*(T-y))) = Real.log ((T-l)/l)/T := by
  have hab : l ≤ T-l := by linarith
  have hp : ∀ y ∈ uIcc l (T-l), 0 < y ∧ y < T := by
    intro y hy
    rw [uIcc_of_le hab] at hy
    constructor <;> linarith [hy.1,hy.2]
  have hc : ContinuousOn (fun y : ℝ => 1/(2*y*(T-y))) (uIcc l (T-l)) := by
    apply continuousOn_const.div ((continuous_const.mul continuous_id).mul
      (continuous_const.sub continuous_id)).continuousOn
    intro y hy
    exact ne_of_gt (mul_pos (mul_pos (by norm_num : (0:ℝ) < 2) (hp y hy).1) (sub_pos.mpr (hp y hy).2))
  rw [← density_log_ratio hl hT]
  exact intervalIntegral.integral_eq_sub_of_hasDerivAt
    (fun y hy => primitive_hasDerivAt (hp y hy).1 (hp y hy).2) hc.intervalIntegrable

theorem density_integral_degenerate {l : ℝ} (hl : 0 < l) :
    (∫ y in l..(2*l-l), 1/(2*y*(2*l-y))) = 0 := by
  rw [density_integral hl (le_refl _)]
  rw [show 2*l-l=l by ring, div_self (ne_of_gt hl), Real.log_one, zero_div]

def radixPack (b : ℕ) : ℕ → (ℕ → ℕ) → ℕ
  | 0, _ => 0
  | n+1, a => a 0 + b * radixPack b n (fun i => a (i+1))

theorem radixPack_eq_sum (b n : ℕ) (a : ℕ → ℕ) :
    radixPack b n a = ∑ i ∈ Finset.range n, a i*b^i := by
  induction n generalizing a with
  | zero => simp [radixPack]
  | succ n ih =>
    rw [radixPack, ih, Finset.sum_range_succ', Finset.mul_sum]
    simp only [pow_zero, mul_one, pow_succ]
    rw [add_comm]
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    ring

theorem radix_digit {b n k : ℕ} (a : ℕ → ℕ) (hb : 0 < b) (hk : k < n)
    (ha : ∀ i < n, a i < b) :
    radixPack b n a / b^k % b = a k := by
  induction k generalizing n a with
  | zero =>
    cases n with
    | zero => omega
    | succ n =>
      have h := ha 0 (by omega)
      simp [radixPack, Nat.mod_eq_of_lt h]
  | succ k ih =>
    cases n with
    | zero => omega
    | succ n =>
      have h0 := ha 0 (by omega)
      have hd : radixPack b (n+1) a / b = radixPack b n (fun i => a (i+1)) := by
        rw [radixPack, Nat.add_mul_div_left _ _ hb, Nat.div_eq_of_lt h0, zero_add]
      rw [pow_succ, Nat.mul_comm (b^k) b, ← Nat.div_div_eq_div_mul, hd]
      exact ih (fun i => a (i+1)) (by omega) (fun i hi => ha (i+1) (by omega))

theorem polynomial_digit (p : Polynomial ℕ) {b n k : ℕ} (hb : 0 < b)
    (hn : p.natDegree < n) (hk : k < n) (ha : ∀ i < n, p.coeff i < b) :
    p.eval b / b^k % b = p.coeff k := by
  rw [Polynomial.eval_eq_sum_range' hn, ← radixPack_eq_sum]
  exact radix_digit p.coeff hb hk ha

theorem convolution_digit (p q : Polynomial ℕ) {b n k : ℕ} (hb : 0 < b)
    (hn : (p*q).natDegree < n) (hk : k < n) (ha : ∀ i < n, (p*q).coeff i < b) :
    p.eval b * q.eval b / b^k % b =
      ∑ v ∈ Finset.HasAntidiagonal.antidiagonal k, p.coeff v.1 * q.coeff v.2 := by
  rw [← Polynomial.eval_mul, polynomial_digit (p*q) hb hn hk ha, Polynomial.coeff_mul]

theorem binary_coeff_le_length (p q : Polynomial ℕ) (L k : ℕ)
    (hp : ∀ i, p.coeff i ≤ 1) (hq : ∀ i, q.coeff i ≤ 1)
    (hz : ∀ i, L ≤ i → p.coeff i = 0) : (p*q).coeff k ≤ L := by
  classical
  rw [Polynomial.coeff_mul]
  let S := (Finset.HasAntidiagonal.antidiagonal k).filter (fun v => v.1 < L)
  have hsub : S ⊆ Finset.HasAntidiagonal.antidiagonal k := Finset.filter_subset _ _
  have hs : ∑ v ∈ S, p.coeff v.1*q.coeff v.2 =
      ∑ v ∈ Finset.HasAntidiagonal.antidiagonal k, p.coeff v.1*q.coeff v.2 := by
    apply Finset.sum_subset hsub
    intro v hv hn
    have hh : ¬ v.1 < L := fun ht => hn (Finset.mem_filter.mpr ⟨hv,ht⟩)
    rw [hz _ (Nat.le_of_not_gt hh),zero_mul]
  rw [← hs]
  calc
    _ ≤ ∑ _v ∈ S, (1:ℕ) := Finset.sum_le_sum (fun v _ => by
      simpa using Nat.mul_le_mul (hp v.1) (hq v.2))
    _ = S.card := by simp
    _ ≤ L := by
      rw [← Finset.card_range L]
      apply Finset.card_le_card_of_injOn (fun v : ℕ × ℕ => v.1)
      · intro v hv
        exact Finset.mem_range.mpr (Finset.mem_filter.mp hv).2
      · intro v hv w hw he
        change v.1 = w.1 at he
        have h1 : v.1 + v.2 = k := Finset.HasAntidiagonal.mem_antidiagonal.mp (Finset.mem_filter.mp hv).1
        have h2 : w.1 + w.2 = k := Finset.HasAntidiagonal.mem_antidiagonal.mp (Finset.mem_filter.mp hw).1
        exact Prod.ext he (by omega)

theorem binary_convolution_digit (p q : Polynomial ℕ) {b n k L : ℕ}
    (hb : L < b) (hn : (p*q).natDegree < n) (hk : k < n)
    (hp : ∀ i, p.coeff i ≤ 1) (hq : ∀ i, q.coeff i ≤ 1)
    (hz : ∀ i, L ≤ i → p.coeff i = 0) :
    p.eval b * q.eval b / b^k % b =
      ∑ v ∈ Finset.HasAntidiagonal.antidiagonal k, p.coeff v.1*q.coeff v.2 := by
  exact convolution_digit p q (by omega) hn hk
    (fun i _ => lt_of_le_of_lt (binary_coeff_le_length p q L i hp hq hz) hb)

theorem cutoff_square_update (b d : Polynomial ℤ) :
    (b-d)^2 = b^2 - 2*b*d + d^2 := by ring

theorem packed_square_update (b d : ℤ) :
    (b-d)^2 = b^2 - 2*b*d + d^2 := by ring

theorem ordered_to_distinct {ordered distinct diagonal : ℕ}
    (h : ordered = 2*distinct+diagonal) :
    (ordered-diagonal)/2=distinct := by omega

#print axioms density_integral
#print axioms density_integral_degenerate
#print axioms radixPack_eq_sum
#print axioms radix_digit
#print axioms polynomial_digit
#print axioms convolution_digit
#print axioms binary_coeff_le_length
#print axioms binary_convolution_digit
#print axioms cutoff_square_update
#print axioms packed_square_update
#print axioms ordered_to_distinct
end ThreeCaseExactConvolution
