import Mathlib

/-! Model lemmas for portable arithmetic, not a proof of C or WebAssembly semantics. -/
namespace SanchezPortable

theorem addmod_model (a b n : ℕ) (ha : a < n) (hb : b < n) :
    (if n-b ≤ a then a-(n-b) else a+b) = (a+b)%n := by
  by_cases h : n-b ≤ a
  · rw [if_pos h]
    have hr : a-(n-b) < n := by omega
    have he : a+b = n+(a-(n-b)) := by omega
    calc
      a-(n-b) = (a-(n-b))%n := (Nat.mod_eq_of_lt hr).symm
      _ = (n+(a-(n-b)))%n := by rw [Nat.add_mod]; simp
      _ = (a+b)%n := by rw [← he]
  · rw [if_neg h]
    exact (Nat.mod_eq_of_lt (by omega)).symm

theorem short_delta_bound (t k d : ℕ) (ht : t ≤ 2^32) (hk : k ≤ 63)
    (hd : d < 2*t) : d+2*(t*k)+k*k < 2^64 := by
  have htk : t*k ≤ 2^32*63 := Nat.mul_le_mul ht hk
  have hkk : k*k ≤ 63*63 := Nat.mul_le_mul hk hk
  omega

end SanchezPortable
#print axioms SanchezPortable.addmod_model
#print axioms SanchezPortable.short_delta_bound
