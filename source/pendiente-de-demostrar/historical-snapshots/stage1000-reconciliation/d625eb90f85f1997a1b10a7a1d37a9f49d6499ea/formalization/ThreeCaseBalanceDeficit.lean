import ThreeCaseSignedBalance

/-! Stage 89: sharp marginal bounds and the exact deficit. -/
namespace ThreeCaseBalanceDeficit
open ThreeCaseSieve ThreeCaseIntersections ThreeCaseSignedBalance

noncomputable def L (N : ℕ) : ℕ := PP N + PS N
noncomputable def Q (N : ℕ) : ℕ := PP N + SP N

theorem left_count (N : ℕ) :
    ((Late N).filter (fun a => Nat.Prime (C a))).card = L N := by
  classical
  have h := Finset.card_filter_add_card_filter_not
    (s := (Late N).filter (fun a => Nat.Prime (C a))) (fun a => Nat.Prime (C (S N-a)))
  simpa [L, PP, PS, LateClass] using h.symm

theorem right_count (N : ℕ) :
    ((Late N).filter (fun a => Nat.Prime (C (S N-a)))).card = Q N := by
  classical
  have h := Finset.card_filter_add_card_filter_not
    (s := (Late N).filter (fun a => Nat.Prime (C (S N-a)))) (fun a => Nat.Prime (C a))
  simpa [Q, PP, SP, LateClass, Finset.filter_filter, and_comm] using h.symm

theorem endpoint_total (N : ℕ) : U N = L N + Q N := by
  unfold U L Q
  omega

theorem marginal_bounds (N : ℕ) :
    L N + Q N - V N ≤ PP N ∧ PP N ≤ min (L N) (Q N) := by
  have h := total_classes N
  unfold L Q
  constructor
  · omega
  · exact le_min (by omega) (by omega)

/-- The lower bound is optimal from abstract marginal counts alone.
This is not a construction of actual prime pairs. -/
theorem marginal_bound_sharp (v l r : ℕ) (hl : l ≤ v) (hr : r ≤ v) :
    ∃ pp ps sp ss : ℕ, pp + ps + sp + ss = v ∧
      pp + ps = l ∧ pp + sp = r ∧ pp = l + r - v := by
  let pp := l + r - v
  refine ⟨pp, l-pp, r-pp, v-(l+r-pp), ?_, ?_, ?_, rfl⟩
  all_goals dsimp [pp]; omega

theorem majority_prime {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (h : V N < U N) : 0 < R N := by
  have hd := signed_balance N
  have hr := signed_recovery hN he
  omega

theorem exact_deficit_iff {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    0 < R N ↔ -(SS N : ℤ) < Delta N := by
  have h := signed_recovery hN he
  omega

theorem zero_pair_iff {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    R N = 0 ↔ Delta N = -(SS N : ℤ) := by
  have h := signed_recovery hN he
  omega

theorem nonpositive_iff_deficit (N : ℕ) : Delta N ≤ 0 ↔ PP N ≤ SS N := by
  unfold Delta
  omega

/-- Abstract counts can have a positive PP count and a nonpositive balance.
The statement does not assert such an example at a genuine residual target. -/
theorem abstract_converse_fails :
    ∃ pp ss : ℕ, 0 < pp ∧ (pp : ℤ) - (ss : ℤ) ≤ 0 := by
  exact ⟨1,1,by decide,by decide⟩

#print axioms left_count
#print axioms right_count
#print axioms endpoint_total
#print axioms marginal_bounds
#print axioms marginal_bound_sharp
#print axioms majority_prime
#print axioms exact_deficit_iff
#print axioms zero_pair_iff
#print axioms nonpositive_iff_deficit
#print axioms abstract_converse_fails

end ThreeCaseBalanceDeficit
