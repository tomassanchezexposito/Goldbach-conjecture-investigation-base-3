import Mathlib

/-! Local arithmetic components of guarded, windowed pair spectra.
The complete packing algorithm and prime distribution are outside the formal scope. -/
namespace ThreeCaseWindow

theorem canonical_partition (a b u v : ℤ)
    (hab : a < b) (hu : u ≤ a + b) (hv : a + b ≤ v) :
    2 * a < u ∨ (u ≤ 2 * a ∧ 2 * a < v) := by
  omega

theorem reflected_clip (a b l h u v L : ℤ)
    (ha : l ≤ a ∧ a ≤ h) (hb : 0 ≤ b ∧ b < L)
    (hs : u ≤ a + b ∧ a + b ≤ v) :
    max 0 (u - h) ≤ b ∧ b ≤ min (L - 1) (v - l) := by
  exact ⟨max_le_iff.mpr ⟨hb.1, by omega⟩,
    le_min_iff.mpr ⟨by omega, by omega⟩⟩

theorem guarded_channels (d D k k' t t' : ℕ)
    (ht : t < d) (hg : D ≤ t + d) (ht' : t' < D)
    (he : d * k + t = d * k' + t') : k = k' ∧ t = t' := by
  have h1 : k ≤ k' := by
    by_contra! hx
    have hm := Nat.mul_le_mul_left d (show k' + 1 ≤ k by omega)
    nlinarith
  have h2 : k' ≤ k := by
    by_contra! hx
    have hm := Nat.mul_le_mul_left d (show k + 1 ≤ k' by omega)
    nlinarith
  have hk := le_antisymm h1 h2
  subst k'
  exact ⟨rfl, by omega⟩

theorem local_stride_bound (n R w D t0 t1 u v l h r q : ℤ)
    (hn : n = h - l + 1) (hR : R = q - r + 1)
    (hD : D = n + R - 1) (hw : w = v - u + 1)
    (huv : u ≤ v) (hr : u - h ≤ r) (hq : q ≤ v - l)
    (ht0 : u - l - r ≤ t0) (ht1 : t1 ≤ v - l - r) :
    n ≤ n + w - 1 ∧ R ≤ n + w - 1 ∧
    t1 + 1 ≤ n + w - 1 ∧ D - t0 ≤ n + w - 1 := by
  omega

theorem upper_guard_failure (d D t : ℕ)
    (hd : d ≤ t) (ht : t < D) :
    t - d < D ∧ d * 0 + t = d * 1 + (t - d) := by
  constructor
  · omega
  · simp only [mul_zero, zero_add, mul_one]
    omega

theorem lower_guard_failure (d D t : ℕ)
    (h : t + d < D) :
    t + d < D ∧ d * 1 + t = d * 0 + (t + d) := by
  constructor
  · exact h
  · simp [Nat.add_comm]

theorem width_one_collision :
    Nat.Prime 5 ∧ ¬ Nat.Prime 9 ∧
    (5 : ℕ) + 9 = 14 ∧
    (3 : ℕ) + 13 = 16 ∧
    ¬ Nat.Prime 15 ∧ ¬ Nat.Prime 8 ∧
    (1 : ℕ) * (1 + 2 * 0) + (1 + 0) = 1 * (0 + 2 * 0) + 2 := by decide

#print axioms canonical_partition
#print axioms reflected_clip
#print axioms guarded_channels
#print axioms local_stride_bound
#print axioms upper_guard_failure
#print axioms lower_guard_failure
#print axioms width_one_collision
end ThreeCaseWindow
