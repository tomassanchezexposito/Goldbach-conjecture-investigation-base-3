import Mathlib

/-! Local algebraic components of labelled sieve spectra.
Not a formalisation of the full packing algorithm or prime distribution. -/
namespace ThreeCaseSpectrum

theorem equal_sums_squares {K : Type*} [Field K] (a b c d : K)
    (h2 : (2 : K) ≠ 0) (hs : a + b = c + d)
    (hq : a ^ 2 + b ^ 2 = c ^ 2 + d ^ 2) :
    (a = c ∧ b = d) ∨ (a = d ∧ b = c) := by
  have hs2 : (a + b) ^ 2 = (c + d) ^ 2 := congrArg (fun x : K => x ^ 2) hs
  have hp0 : (2 : K) * (a * b - c * d) = 0 := by
    linear_combination hs2 - hq
  have hp : a * b = c * d := sub_eq_zero.mp ((mul_eq_zero.mp hp0).resolve_left h2)
  have hr : (a - c) * (a - d) = 0 := by
    calc
      (a - c) * (a - d) = a * a - a * (c + d) + c * d := by ring
      _ = a * a - a * (a + b) + a * b := by rw [← hs, ← hp]
      _ = 0 := by ring
  rcases mul_eq_zero.mp hr with h | h
  · have ha : a = c := sub_eq_zero.mp h
    rw [ha] at hs
    exact Or.inl ⟨ha, add_left_cancel hs⟩
  · have ha : a = d := sub_eq_zero.mp h
    rw [ha, add_comm c d] at hs
    exact Or.inr ⟨ha, add_left_cancel hs⟩

theorem separated_channel (D h k s t : ℕ) (hs : s < D) (ht : t < D)
    (he : D * h + s = D * k + t) : h = k ∧ s = t := by
  have h1 : h ≤ k := by
    by_contra! hx
    have hm := Nat.mul_le_mul_left D (show k + 1 ≤ h by omega)
    nlinarith
  have h2 : k ≤ h := by
    by_contra! hx
    have hm := Nat.mul_le_mul_left D (show h + 1 ≤ k by omega)
    nlinarith
  have h3 := le_antisymm h1 h2
  subst k
  exact ⟨rfl, by omega⟩

theorem suffix_inverse (x a b c : ℤ) :
    (x + a + b + c) - (a + c) - (b + c) + c = x := by ring

theorem linear_collision_at_100 :
    (33 : ℕ) + 67 = 100 ∧ (35 : ℕ) + 65 = 100 ∧
    ¬ Nat.Prime 33 ∧ Nat.Prime 67 ∧ ¬ Nat.Prime 35 ∧ ¬ Nat.Prime 65 ∧
    (33 : ℕ) % 3 = 0 ∧ (35 : ℕ) % 3 ≠ 0 ∧ (65 : ℕ) % 3 ≠ 0 ∧
    ¬ Nat.Prime 99 ∧ ¬ Nat.Prime 50 := by decide

#print axioms equal_sums_squares
#print axioms separated_channel
#print axioms suffix_inverse
#print axioms linear_collision_at_100
end ThreeCaseSpectrum
