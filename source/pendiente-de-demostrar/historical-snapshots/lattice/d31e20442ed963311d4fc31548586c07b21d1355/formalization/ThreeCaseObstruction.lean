import ThreeCaseExceptional

/-! Stage 81 (L0): a square construction for the fixed-summand obstruction.
This proves the Stage 80 elementary CRT conclusion by a different method.
No assertion of existence of prime pairs or literature novelty is made. -/

namespace ThreeCaseObstruction
open ThreeCaseCoverage ThreeCaseExceptional

theorem composite_of_proper_dvd {n d : ℕ} (hd2 : 2 ≤ d)
    (hdn : d < n) (hd : d ∣ n) : CompositeNat n := by
  apply (Nat.not_prime_iff_exists_mul_eq (by omega : 2 ≤ n)).mp
  intro hp
  exact (Nat.prime_def_lt'.mp hp).2 d hd2 hdn hd

theorem four_mul_le_even_square (a : ℕ) (ha : 1 ≤ a) :
    4 * a ≤ (2 * a)^2 := by
  calc
    4 * a = (2 * a) * 2 := by ring
    _ ≤ (2 * a) * (2 * a) := Nat.mul_le_mul_left _ (by omega)
    _ = (2 * a)^2 := by ring

/-- Every square of an even integer at least four is a residual target. -/
theorem even_square_residual (a : ℕ) (ha : 2 ≤ a) :
    Residual ((2 * a)^2) := by
  let t := 2 * a
  change Residual (t^2)
  have ht : 4 ≤ t := by dsimp [t]; omega
  have ht2 : 2 * t ≤ t^2 := by
    calc
      2 * t = t * 2 := by ring
      _ ≤ t * t := Nat.mul_le_mul_left _ (by omega)
      _ = t^2 := by ring
  have heq : t^2 = 4 * a^2 := by dsimp [t]; ring
  have hmid : t^2 / 2 = 2 * a^2 := by omega
  have hfac : t^2 - 1 = (t - 1) * (t + 1) := by
    obtain ⟨j, hj⟩ : ∃ j : ℕ, t = j + 1 := ⟨t - 1, by omega⟩
    rw [hj]
    have hsub : j + 1 - 1 = j := by omega
    rw [hsub]
    have hid : (j + 1)^2 = j * (j + 1 + 1) + 1 := by ring
    omega
  refine ⟨⟨by omega, by omega⟩, ?_, ?_⟩
  · intro hp
    exact (Nat.prime_def_lt'.mp hp).2 (t - 1) (by omega) (by omega) ⟨t + 1, hfac⟩
  · intro hp
    exact (Nat.prime_def_lt'.mp hp).2 2 (by decide) (by omega) ⟨a^2, hmid⟩

/-- Any nontrivial divisor of the square's half-root is excluded as a summand. -/
theorem even_square_obstruction (a p : ℕ) (ha : 2 ≤ a)
    (hp : 2 ≤ p) (hd : p ∣ a) :
    2 * p < (2 * a)^2 ∧ CompositeNat ((2 * a)^2 - p) := by
  have hpa : p ≤ a := Nat.le_of_dvd (by omega) hd
  have hb := four_mul_le_even_square a (by omega)
  have hdN : p ∣ (2 * a)^2 := by
    obtain ⟨j, hj⟩ := hd
    refine ⟨4 * p * j^2, ?_⟩
    rw [hj]
    ring
  exact ⟨by omega, composite_of_proper_dvd hp (by omega) (Nat.dvd_sub hdN (dvd_refl p))⟩

/-- The explicit square family excludes every integer summand in [2,B].
The uniform k >= 2 hypothesis also handles B = 0 and B = 1. -/
theorem factorial_square_family (B k : ℕ) (hk : 2 ≤ k) :
    Residual ((2 * (B.factorial * k))^2) ∧
    k < (2 * (B.factorial * k))^2 ∧
    ∀ p : ℕ, 2 ≤ p → p ≤ B →
      2 * p < (2 * (B.factorial * k))^2 ∧
      CompositeNat ((2 * (B.factorial * k))^2 - p) := by
  let a := B.factorial * k
  change Residual ((2 * a)^2) ∧ k < (2 * a)^2 ∧
    ∀ p : ℕ, 2 ≤ p → p ≤ B → 2 * p < (2 * a)^2 ∧ CompositeNat ((2 * a)^2 - p)
  have hf : 1 ≤ B.factorial := Nat.factorial_pos B
  have hka : k ≤ a := by
    calc
      k = 1 * k := by simp
      _ ≤ B.factorial * k := Nat.mul_le_mul_right _ hf
      _ = a := rfl
  have ha : 2 ≤ a := by omega
  have hb := four_mul_le_even_square a (by omega)
  refine ⟨even_square_residual a ha, by omega, ?_⟩
  intro p hp hpB
  have hd : p ∣ a :=
    dvd_trans (Nat.dvd_factorial (by omega) hpB) (show B.factorial ∣ a from ⟨k, rfl⟩)
  exact even_square_obstruction a p ha hp hd

theorem bounded_summands_obstruction (B M : ℕ) :
    ∃ N : ℕ, Residual N ∧ M < N ∧
      ∀ p : ℕ, 2 ≤ p → p ≤ B → 2 * p < N ∧ CompositeNat (N - p) := by
  have h := factorial_square_family B (M + 2) (by omega)
  exact ⟨_, h.1, by have hlt := h.2.1; omega, h.2.2⟩

theorem finite_summands_obstruction (P : Finset ℕ)
    (hP : ∀ p ∈ P, 2 ≤ p) (M : ℕ) :
    ∃ N : ℕ, Residual N ∧ M < N ∧
      ∀ p ∈ P, 2 * p < N ∧ CompositeNat (N - p) := by
  obtain ⟨N, hR, hM, h⟩ := bounded_summands_obstruction (P.sup id) M
  refine ⟨N, hR, hM, ?_⟩
  intro p hp
  exact h p (hP p hp) (Finset.le_sup (f := id) hp)

theorem fixed_finite_prime_obstruction (P : Finset ℕ)
    (hP : ∀ p ∈ P, Nat.Prime p) (M : ℕ) :
    ∃ N : ℕ, Residual N ∧ M < N ∧
      ∀ p ∈ P, 2 * p < N ∧ CompositeNat (N - p) :=
  finite_summands_obstruction P (fun p hp => (hP p hp).two_le) M

/-- If a Goldbach pair exists at these targets, both summands exceed B.
The theorem deliberately does not assert existence of such a pair. -/
theorem no_bounded_prime_sum (B M : ℕ) :
    ∃ N : ℕ, Residual N ∧ M < N ∧
      ∀ p q : ℕ, Nat.Prime p → Nat.Prime q → p + q = N → B < p ∧ B < q := by
  obtain ⟨N, hR, hM, h⟩ := bounded_summands_obstruction B M
  refine ⟨N, hR, hM, ?_⟩
  intro p q hp hq hs
  constructor
  · by_contra! hle
    have hc := (h p hp.two_le hle).2
    have he : N - p = q := by omega
    rw [he] at hc
    exact ((Nat.not_prime_iff_exists_mul_eq hq.two_le).mpr hc) hq
  · by_contra! hle
    have hc := (h q hq.two_le hle).2
    have he : N - q = p := by omega
    rw [he] at hc
    exact ((Nat.not_prime_iff_exists_mul_eq hp.two_le).mpr hc) hp

#print axioms composite_of_proper_dvd
#print axioms four_mul_le_even_square
#print axioms even_square_residual
#print axioms even_square_obstruction
#print axioms factorial_square_family
#print axioms bounded_summands_obstruction
#print axioms finite_summands_obstruction
#print axioms fixed_finite_prime_obstruction
#print axioms no_bounded_prime_sum

end ThreeCaseObstruction
