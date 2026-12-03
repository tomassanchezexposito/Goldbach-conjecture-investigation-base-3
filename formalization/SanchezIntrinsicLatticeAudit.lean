import Mathlib

/- Elementary audit only. No universal existence claim. -/
namespace SanchezIntrinsicLattice

theorem anchored_factor (r k u : ℤ) (hu : 2 * u = r * r - 3) :
    3 + 2 * (u + k * r) = r * (r + 2 * k) := by
  calc
    3 + 2 * (u + k * r) = 3 + 2 * u + 2 * k * r := by ring
    _ = r * (r + 2 * k) := by rw [hu]; ring

theorem bilinear_factor (a b : ℤ) :
    3 + 2 * (2*a*b + 3*a + 3*b + 3) = (3+2*a)*(3+2*b) := by
  ring

theorem reflected_balance (N p q : ℤ) (h : N = p + q) :
    N - 2*p = q-p ∧ 2*q-N = q-p := by
  constructor <;> omega

theorem root_elimination {G : Type*} [CommGroup G] {a b z : G}
    (ha : a = z) (hb : b = z) : a / b = 1 := by
  rw [ha, hb, div_self]

theorem odd_annihilator {G : Type*} [CommGroup G]
    (z : G) (hz : z^2 = 1) (hne : z ≠ 1) (k : ℕ) :
    z^(2*k+1) ≠ 1 := by
  intro h
  have he : z^(2*k+1) = z := by
    rw [pow_add, pow_mul, hz]
    simp
  exact hne (he.symm.trans h)

theorem square_obstruction {G : Type*} [CommGroup G]
    (x z : G) (hz : z^2 = 1) (hne : z ≠ 1)
    (hx : x^2 = z) (k : ℕ) :
    x^(2*(2*k+1)) ≠ 1 := by
  intro h
  rw [pow_mul, hx] at h
  exact odd_annihilator z hz hne k h

theorem even_relation_cancellation {G : Type*} [CommGroup G]
    (z a b : G) (hz : z^2 = 1) (ha : a = z) (hb : b = z) :
    a * b = 1 := by
  rw [ha, hb]
  simpa [pow_two] using hz

#print axioms anchored_factor
#print axioms bilinear_factor
#print axioms reflected_balance
#print axioms root_elimination
#print axioms odd_annihilator
#print axioms square_obstruction
#print axioms even_relation_cancellation
end SanchezIntrinsicLattice
