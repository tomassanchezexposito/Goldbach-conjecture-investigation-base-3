import Mathlib

/-! Model-level split lemma. No C++ refinement or concurrency proof. -/
namespace SanchezParallelValidation

theorem split_interval (P : Nat → Prop) (n k : Nat) (hk : k ≤ n) :
    (∀ i, i < n → P i) ↔
    (∀ i, i < k → P i) ∧ (∀ i, k ≤ i → i < n → P i) := by
  constructor
  · intro h
    exact ⟨fun i hi => h i (by omega), fun i _ hi => h i hi⟩
  · intro h i hi
    by_cases hlt : i < k
    · exact h.1 i hlt
    · exact h.2 i (by omega) hi

end SanchezParallelValidation

#print axioms SanchezParallelValidation.split_interval
