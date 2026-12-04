import Mathlib

/-! Elementary arithmetic at a moving cubic sieve boundary.
The full aggregate prime-count estimate is not formalised here. -/
namespace ThreeCaseCubeJump

theorem cube_gap (k : ℤ) (hk : 1 ≤ k) :
    k ^ 3 + 2 < (k + 1) ^ 3 := by
  nlinarith [sq_nonneg k]

theorem first_factor_eq (k a b c : ℤ)
    (hk : 0 < k) (ha : k ≤ a) (hb : k ≤ b) (hc : k ≤ c)
    (h : a * b * c ≤ k ^ 3) : a = k := by
  have hbc : k * k ≤ b * c := calc
    k * k ≤ b * k := mul_le_mul_of_nonneg_right hb (le_of_lt hk)
    _ ≤ b * c := mul_le_mul_of_nonneg_left hc (le_trans (le_of_lt hk) hb)
  by_contra hne
  have hka : k < a := lt_of_le_of_ne ha (Ne.symm hne)
  have hstrict : k * (k * k) < a * (k * k) :=
    mul_lt_mul_of_pos_right hka (mul_pos hk hk)
  have hle : a * (k * k) ≤ a * (b * c) :=
    mul_le_mul_of_nonneg_left hbc (le_trans (le_of_lt hk) ha)
  nlinarith only [hstrict, hle, h]

theorem unique_removed_endpoint (k p q c : ℤ)
    (hs : p + q = k ^ 3 + c) (hc : ¬ k ∣ c) (hp : k ∣ p) :
    ¬ k ∣ q := by
  intro hq
  have hsum := dvd_add hp hq
  rw [hs] at hsum
  have hcube : k ∣ k ^ 3 := ⟨k ^ 2, by ring⟩
  have hd := dvd_sub hsum hcube
  have he : k ^ 3 + c - k ^ 3 = c := by ring
  rw [he] at hd
  exact hc hd

theorem residue3_certificate :
    ∀ k q : Fin 3, k.val ≠ 0 → q.val ≠ 0 →
      (k.val ^ 3 + 3) % 3 ≠ (k.val * q.val) % 3 → q.val = 2 := by decide

theorem two_path_balance (a b c d : ℤ) :
    (b - a) - (b - c) = c - a ∧
      (c - d) - (a - d) = c - a ∧
      (b - a) - (c - d) = (b - c) - (a - d) := by
  constructor
  · ring
  · constructor <;> ring

#print axioms cube_gap
#print axioms first_factor_eq
#print axioms unique_removed_endpoint
#print axioms residue3_certificate
#print axioms two_path_balance
end ThreeCaseCubeJump
