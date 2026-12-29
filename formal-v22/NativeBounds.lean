import Mathlib

/-! Arithmetic bounds for the pinned C prototype (blob c938ae80701daf586ea36f5ba2e684dc0a5aeb3a).
Natural-number lemmas only: no C semantics, floating-point, or whole-program refinement. -/
namespace SanchezNativeBounds

theorem uint64_product (a b : ℕ) (ha : a < 2^64) (hb : b < 2^64) :
    a*b < 2^128 := by
  calc
    a*b ≤ a*(2^64-1) := Nat.mul_le_mul_left _ (by omega)
    _ ≤ (2^64-1)*(2^64-1) := Nat.mul_le_mul_right _ (by omega)
    _ < 2^128 := by decide

theorem upper_numerator (M : ℕ) (hM : M < 2^64) :
    M+9 < 2^128 := by omega

theorem upper_bound (M : ℕ) (hM : M < 2^64) :
    (M+9)/6 < 2^62 := by omega

theorem next_midpoint_bound (M m h : ℕ) (hM : M < 2^64)
    (hm : m ≤ (M+9)/6) (hh : h ≤ 60060) :
    m+h < 2^63 := by omega

theorem next_midpoint_square (m h : ℕ) (hm : m+h < 2^63) :
    (m+h)*(m+h) < 2^128 := by
  apply uint64_product <;> omega

theorem increment_identity (m h : ℕ) :
    m*m+h*(2*m+h) = (m+h)*(m+h) := by ring

theorem delta_update (M m h : ℕ) (hm : M ≤ m*m) :
    (m*m-M)+h*(2*m+h) = (m+h)*(m+h)-M := by
  have he := increment_identity m h
  omega

theorem delta_bound (M m h : ℕ) (hm : m+h < 2^63) :
    (m+h)*(m+h)-M < 2^128 := by
  have hs := next_midpoint_square m h hm
  omega

theorem recovered_sum_bound (m d : ℕ) (hm : m < 2^63) (hd : d ≤ m) :
    m+d < 2^64 := by omega

theorem modular_product_bound (a b n : ℕ) (hn : 0 < n) :
    (a*b)%n < n := Nat.mod_lt _ hn

theorem wheel_square_bound (a w : ℕ) (ha : a < w) (hw : w ≤ 60060) :
    a*a < 2^64 := by
  have h : a*a ≤ 60060*60060 := Nat.mul_le_mul (by omega) (by omega)
  omega

theorem wheel_index_bound (a w : ℕ) (hw : 0 < w) (hmax : w ≤ 60060) :
    a%w < 60060 := by
  have h := Nat.mod_lt a hw
  omega

theorem counter_increment (tested limit : ℕ) (ht : tested < limit) (hl : limit < 2^64) :
    tested+1 ≤ limit ∧ tested+1 < 2^64 := by omega

end SanchezNativeBounds

#print axioms SanchezNativeBounds.uint64_product
#print axioms SanchezNativeBounds.upper_numerator
#print axioms SanchezNativeBounds.upper_bound
#print axioms SanchezNativeBounds.next_midpoint_bound
#print axioms SanchezNativeBounds.next_midpoint_square
#print axioms SanchezNativeBounds.increment_identity
#print axioms SanchezNativeBounds.delta_update
#print axioms SanchezNativeBounds.delta_bound
#print axioms SanchezNativeBounds.recovered_sum_bound
#print axioms SanchezNativeBounds.modular_product_bound
#print axioms SanchezNativeBounds.wheel_square_bound
#print axioms SanchezNativeBounds.wheel_index_bound
#print axioms SanchezNativeBounds.counter_increment
