import ThreeCaseBalanceDeficit
import ThreeCaseResidualCounting
import ThreeCaseExceptional

/-! Stage 90: exact bad-balance sets and a conditional finite bridge. -/
namespace ThreeCaseBalanceCoverage
open ThreeCaseCoverage ThreeCaseSieve ThreeCaseSignedBalance
open ThreeCaseBalanceDeficit ThreeCaseResidualCounting ThreeCaseExceptional

theorem R_pos_iff_caseThree (N : ℕ) : 0 < R N ↔ CaseThree N := by
  classical
  rw [R, Finset.card_pos, case_three_iff_sum]
  constructor
  · rintro ⟨pq,hpq⟩
    exact ⟨pq.1,pq.2,(mem_primePairs N pq).mp hpq⟩
  · rintro ⟨p,q,hp,hq,hlt,hs⟩
    exact ⟨(p,q),(mem_primePairs N (p,q)).mpr ⟨hp,hq,hlt,hs⟩⟩

theorem residual_positive_iff (N : ℕ) (h : Residual N) :
    Covered N ↔ 0 < R N := by
  rw [R_pos_iff_caseThree]
  constructor
  · intro hc
    exact (coverage_at_iff_residual N h.1).mp hc h
  · intro hc
    exact Or.inr (Or.inr hc)

theorem signed_sufficient (N : ℕ) (h : Residual N) (hd : 0 < Delta N) :
    Covered N := by
  apply (residual_positive_iff N h).mpr
  have hr := signed_recovery (residual_ge_eight h) h.1.2
  omega

noncomputable def BadBalance (X : ℕ) : Finset ℕ := by
  classical
  exact (Hset X).filter (fun N => Delta N ≤ 0)

noncomputable def CoveredBadBalance (X : ℕ) : Finset ℕ := by
  classical
  exact (BadBalance X).filter (fun N => 0 < R N)

theorem mem_bad (X N : ℕ) :
    N ∈ BadBalance X ↔ (N ≤ X ∧ Residual N) ∧ Delta N ≤ 0 := by
  classical
  rw [BadBalance, Finset.mem_filter, mem_H]

theorem mem_covered_bad (X N : ℕ) :
    N ∈ CoveredBadBalance X ↔ N ∈ BadBalance X ∧ 0 < R N := by
  classical
  rw [CoveredBadBalance, Finset.mem_filter]

theorem exceptions_subset_bad (X : ℕ) : ThreeCaseExceptions X ⊆ BadBalance X := by
  intro N hn
  obtain ⟨hX,hD,hfail⟩ := (mem_threeCaseExceptions X N).mp hn
  have hR := ((no_coverage_iff_residual_no_threeCase N hD).mp hfail).1
  refine (mem_bad X N).mpr ⟨⟨hX,hR⟩, ?_⟩
  by_contra! h
  exact hfail (signed_sufficient N hR h)

theorem bad_partition (X : ℕ) :
    BadBalance X = ThreeCaseExceptions X ∪ CoveredBadBalance X := by
  classical
  ext N
  rw [Finset.mem_union, mem_covered_bad]
  constructor
  · intro hb
    by_cases hr : 0 < R N
    · exact Or.inr ⟨hb,hr⟩
    · have h := (mem_bad X N).mp hb
      exact Or.inl ((mem_threeCaseExceptions X N).mpr
        ⟨h.1.1,h.1.2.1,fun hc => hr ((residual_positive_iff N h.1.2).mp hc)⟩)
  · rintro (he | ⟨hb,_⟩)
    · exact exceptions_subset_bad X he
    · exact hb

theorem bad_partition_disjoint (X : ℕ) :
    Disjoint (ThreeCaseExceptions X) (CoveredBadBalance X) := by
  classical
  rw [Finset.disjoint_left]
  intro N he hb
  have h := (mem_covered_bad X N).mp hb
  have hr := ((mem_bad X N).mp h.1).1.2
  exact ((mem_threeCaseExceptions X N).mp he).2.2 ((residual_positive_iff N hr).mpr h.2)

theorem bad_card_partition (X : ℕ) :
    (BadBalance X).card = (ThreeCaseExceptions X).card + (CoveredBadBalance X).card := by
  classical
  rw [bad_partition X, Finset.card_union_of_disjoint (bad_partition_disjoint X)]

theorem exceptions_card_le_bad (X : ℕ) :
    (ThreeCaseExceptions X).card ≤ (BadBalance X).card :=
  Finset.card_le_card (exceptions_subset_bad X)

theorem coverage_iff_resolve_bad :
    CoverageConjecture ↔ ∀ N, Residual N → Delta N ≤ 0 → 0 < R N := by
  constructor
  · intro h N hr _
    exact (residual_positive_iff N hr).mp (h N hr.1)
  · intro h
    apply coverage_iff_residual.mpr
    intro N hr
    apply (R_pos_iff_caseThree N).mp
    by_cases hd : Delta N ≤ 0
    · exact h N hr hd
    · exact (residual_positive_iff N hr).mp (signed_sufficient N hr (by omega))

/-- The threshold and the tail bound are explicit hypotheses, not axioms. -/
theorem conditional_bridge (K : ℕ)
    (hfinite : ∀ N, InDomain N → N ≤ K → Covered N)
    (htail : ∀ N, Residual N → K < N → 0 < Delta N) :
    CoverageConjecture := by
  apply coverage_iff_resolve_bad.mpr
  intro N hr hd
  by_cases hN : N ≤ K
  · exact (residual_positive_iff N hr).mp (hfinite N hr.1 hN)
  · exact (False.elim ((not_lt_of_ge hd) (htail N hr (by omega))))

#print axioms R_pos_iff_caseThree
#print axioms residual_positive_iff
#print axioms signed_sufficient
#print axioms mem_bad
#print axioms mem_covered_bad
#print axioms exceptions_subset_bad
#print axioms bad_partition
#print axioms bad_partition_disjoint
#print axioms bad_card_partition
#print axioms exceptions_card_le_bad
#print axioms coverage_iff_resolve_bad
#print axioms conditional_bridge

end ThreeCaseBalanceCoverage
