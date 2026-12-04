import Mathlib

/-! Elementary prime-gap transfer. No assertion about unrestricted Goldbach. -/
namespace ThreeCaseRestrictedGap

theorem last_multiple_four (b : ℕ) (hb : 0 < b) :
    4 * ((b - 1) / 4) < b ∧ b ≤ 4 * ((b - 1) / 4) + 4 := by
  omega

theorem gap_exclusion {a b n p : ℕ}
    (hgap : ∀ q : ℕ, a < q → q < b → ¬ Nat.Prime q)
    (hn : n < b) (hp : 0 < p) (hpa : a + p < n) :
    ¬ Nat.Prime (n - p) := by
  exact hgap (n - p) (by omega) (by omega)

theorem gap_residual_nonprime {a b n k : ℕ}
    (hgap : ∀ q : ℕ, a < q → q < b → ¬ Nat.Prime q)
    (hn : n < b) (ha : a < n - 1) (hk : 2 ≤ k) (hm : n = 4 * k) :
    ¬ Nat.Prime (n - 1) ∧ ¬ Nat.Prime (n / 2) := by
  constructor
  · exact hgap (n - 1) ha (by omega)
  · intro hp
    have he : n / 2 = 2 * k := by omega
    exact (Nat.prime_def_lt'.mp hp).2 2 (by decide) (by omega) ⟨k, he⟩

#print axioms last_multiple_four
#print axioms gap_exclusion
#print axioms gap_residual_nonprime
end ThreeCaseRestrictedGap
