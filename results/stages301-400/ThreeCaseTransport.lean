import Mathlib

/-! Elementary components of the two-target erasure analysis.
No assertion about the existence or propagation of genuine prime exceptions. -/
namespace ThreeCaseTransport

theorem reflection_pair (a b x : ℤ) :
    b - (a - x) = x + (b - a) := by
  ring

theorem no_alternating_return (a b x : ℤ) (m : ℕ)
    (hab : a ≠ b) (hm : 0 < m) :
    x + (m : ℤ) * (b - a) ≠ x := by
  intro h
  have hn : m ≠ 0 := Nat.ne_of_gt hm
  have hc : (m : ℤ) ≠ 0 := by exact_mod_cast hn
  have hd : b - a ≠ 0 := sub_ne_zero.mpr (Ne.symm hab)
  have he : (m : ℤ) * (b - a) = 0 := by linarith
  exact (mul_ne_zero hc hd) he

theorem path_probability_numerator (k : ℕ) :
    (k + 2) * 2 ^ k ≤ 2 * 3 ^ k := by
  induction k with
  | zero => norm_num
  | succ k ih =>
    change (k + 1 + 2) * 2 ^ (k + 1) ≤ 2 * 3 ^ (k + 1)
    have h : (k + 3) * 2 ≤ (k + 2) * 3 := by omega
    calc
      (k + 1 + 2) * 2 ^ (k + 1) = ((k + 3) * 2) * 2 ^ k := by rw [pow_succ]; ring
      _ ≤ ((k + 2) * 3) * 2 ^ k := Nat.mul_le_mul_right _ h
      _ = 3 * ((k + 2) * 2 ^ k) := by ring
      _ ≤ 3 * (2 * 3 ^ k) := Nat.mul_le_mul_left _ ih
      _ = 2 * 3 ^ (k + 1) := by rw [pow_succ]; ring

#print axioms reflection_pair
#print axioms no_alternating_return
#print axioms path_probability_numerator
end ThreeCaseTransport
