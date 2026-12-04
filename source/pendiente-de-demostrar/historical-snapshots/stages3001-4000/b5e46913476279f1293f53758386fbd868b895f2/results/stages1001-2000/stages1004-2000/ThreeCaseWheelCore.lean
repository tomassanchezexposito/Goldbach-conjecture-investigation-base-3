import Mathlib

/-! Elementary arithmetic components of the wheel-core reduction.
No formalisation of the full graph algorithms or prime-distribution claims. -/
namespace ThreeCaseWheelCore

theorem same_side_hits_core (A B t p q : ℤ)
    (hA : A ≤ 2 * t) (hB : 2 * t ≤ B)
    (hp : 2 * p ≠ B) (hq : 2 * q ≠ B) (hd : p ≠ q)
    (hlo : A ≤ p + q) (hhi : p + q ≤ B)
    (hs : (p ≤ t ∧ q ≤ t) ∨ (t < p ∧ t < q)) :
    (A < 2 * p ∧ 2 * p < B) ∨ (A < 2 * q ∧ 2 * q < B) := by
  omega

theorem central_spacing (A B r g k l : ℤ)
    (hk : A < 2 * (r + g * k)) (hl : 2 * (r + g * l) < B) :
    2 * g * (l - k) < B - A := by
  nlinarith

theorem wheel_divisibility_shift (x g W : ℤ) :
    W ∣ x ↔ W ∣ x + g * W := by
  constructor
  · rintro ⟨a, ha⟩
    refine ⟨a + g, ?_⟩
    rw [ha]
    ring
  · rintro ⟨a, ha⟩
    refine ⟨a - g, ?_⟩
    calc
      x = (x + g * W) - g * W := by ring
      _ = W * a - g * W := by rw [ha]
      _ = W * (a - g) := by ring

theorem triangle_coordinates (A B C p q r : ℤ)
    (h1 : p + q = A) (h2 : p + r = B) (h3 : q + r = C) :
    2 * p = A + B - C ∧ 2 * q = A + C - B ∧ 2 * r = B + C - A := by
  omega

theorem seven_cycle_certificate :
    List.Nodup ([3, 67, 11, 59, 19, 31, 47] : List ℕ) ∧
    Nat.Prime 3 ∧ Nat.Prime 67 ∧ Nat.Prime 11 ∧ Nat.Prime 59 ∧
    Nat.Prime 19 ∧ Nat.Prime 31 ∧ Nat.Prime 47 ∧
    3 + 67 = 70 ∧ 67 + 11 = 78 ∧ 11 + 59 = 70 ∧ 59 + 19 = 78 ∧
    19 + 31 = 50 ∧ 31 + 47 = 78 ∧ 47 + 3 = 50 := by decide

theorem seven_cycle_targets_residual :
    ¬ Nat.Prime 49 ∧ ¬ Nat.Prime 25 ∧ ¬ Nat.Prime 69 ∧
    ¬ Nat.Prime 35 ∧ ¬ Nat.Prime 77 ∧ ¬ Nat.Prime 39 := by decide

theorem no_ordered_triangle_certificate (p q r : ℕ)
    (hp : Nat.Prime p) (h1 : p + q = 50) (h2 : p + r = 70)
    (h3 : q + r = 78) : False := by
  have h : p = 21 := by omega
  subst p
  exact (by decide : ¬ Nat.Prime 21) hp

#print axioms same_side_hits_core
#print axioms central_spacing
#print axioms wheel_divisibility_shift
#print axioms triangle_coordinates
#print axioms seven_cycle_certificate
#print axioms seven_cycle_targets_residual
#print axioms no_ordered_triangle_certificate
end ThreeCaseWheelCore
