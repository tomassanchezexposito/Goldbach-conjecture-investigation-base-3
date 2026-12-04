import ThreeCaseSieve

/-! Stage 80: exact finite exceptional sets and arithmetic obstructions.
No analytic estimate and no universal existence claim is assumed. -/

namespace ThreeCaseExceptional
open ThreeCaseCoverage
open ThreeCaseSieve

noncomputable def ThreeCaseExceptions (X : ℕ) : Finset ℕ := by
  classical
  exact (Finset.range (X + 1)).filter (fun N => InDomain N ∧ ¬ Covered N)

noncomputable def GoldbachExceptions (X : ℕ) : Finset ℕ := by
  classical
  exact (Finset.range (X + 1)).filter (fun N => InDomain N ∧ ¬ GoldbachAt N)

noncomputable def ResidualZeroExceptions (X : ℕ) : Finset ℕ := by
  classical
  exact (Finset.range (X + 1)).filter
    (fun N => Residual N ∧ (I N \ Removed N).card = 0)

theorem mem_threeCaseExceptions (X N : ℕ) :
    N ∈ ThreeCaseExceptions X ↔ N ≤ X ∧ InDomain N ∧ ¬ Covered N := by
  classical
  simp [ThreeCaseExceptions]

theorem mem_goldbachExceptions (X N : ℕ) :
    N ∈ GoldbachExceptions X ↔ N ≤ X ∧ InDomain N ∧ ¬ GoldbachAt N := by
  classical
  simp [GoldbachExceptions]

theorem mem_residualZeroExceptions (X N : ℕ) :
    N ∈ ResidualZeroExceptions X ↔
      N ≤ X ∧ Residual N ∧ (I N \ Removed N).card = 0 := by
  classical
  simp [ResidualZeroExceptions]

theorem no_coverage_iff_residual_no_threeCase (N : ℕ) (hN : InDomain N) :
    ¬ Covered N ↔ Residual N ∧ ¬ CaseThree N := by
  constructor
  · intro hnot
    rcases hN with ⟨h4, he⟩
    have h1 : ¬ Nat.Prime (N - 1) := by
      intro hp
      exact hnot (Or.inl ((case_one_iff N h4).mpr hp))
    have h2 : ¬ Nat.Prime (N / 2) := by
      intro hp
      exact hnot (Or.inr (Or.inl ((case_two_iff N he).mpr hp)))
    refine ⟨⟨⟨h4, he⟩, h1, h2⟩, ?_⟩
    intro h3
    exact hnot (Or.inr (Or.inr h3))
  · rintro ⟨hR, h3⟩ hcov
    have hcov' := (coverage_at_iff_residual N hN).mp hcov
    exact h3 (hcov' hR)

theorem no_reflected_iff_zero_card (N : ℕ) (hN : 8 ≤ N) (he : N % 2 = 0) :
    (¬ ∃ a, ReflectedSurvivor N a) ↔ (I N \ Removed N).card = 0 := by
  constructor
  · intro h
    apply Finset.card_eq_zero.mpr
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro a ha
    have hf := (mem_unremoved N a).mp ha
    have hr := (finite_cutoff hN he).mpr hf
    exact h ⟨a, hr⟩
  · intro hzero hex
    rcases hex with ⟨a, ha⟩
    have hf := (finite_cutoff hN he).mp ha
    have hm : a ∈ I N \ Removed N := (mem_unremoved N a).mpr hf
    have hempty := Finset.card_eq_zero.mp hzero
    rw [hempty] at hm
    simp at hm

theorem no_threeCase_iff_zero_card (N : ℕ) (hR : Residual N) :
    ¬ CaseThree N ↔ (I N \ Removed N).card = 0 := by
  have hN : 8 ≤ N := residual_ge_eight hR
  have he : N % 2 = 0 := hR.1.2
  constructor
  · intro h3
    apply (no_reflected_iff_zero_card N hN he).mp
    intro hex
    exact h3 ((caseThree_iff_survivor hN he).mpr hex)
  · intro hz h3
    have hex := (caseThree_iff_survivor hN he).mp h3
    exact (no_reflected_iff_zero_card N hN he).mpr hz hex

theorem threeCase_iff_residualZero (N : ℕ) (hN : InDomain N) :
    ¬ Covered N ↔ Residual N ∧ (I N \ Removed N).card = 0 := by
  rw [no_coverage_iff_residual_no_threeCase N hN]
  constructor
  · rintro ⟨hR, h3⟩
    exact ⟨hR, (no_threeCase_iff_zero_card N hR).mp h3⟩
  · rintro ⟨hR, hz⟩
    exact ⟨hR, (no_threeCase_iff_zero_card N hR).mpr hz⟩

theorem threeCaseExceptions_eq_residualZero (X : ℕ) :
    ThreeCaseExceptions X = ResidualZeroExceptions X := by
  classical
  ext N
  rw [mem_threeCaseExceptions, mem_residualZeroExceptions]
  constructor
  · rintro ⟨hX, hD, hfail⟩
    exact ⟨hX, (threeCase_iff_residualZero N hD).mp hfail⟩
  · rintro ⟨hX, hR, hz⟩
    exact ⟨hX, hR.1, (threeCase_iff_residualZero N hR.1).mpr ⟨hR, hz⟩⟩

theorem threeCase_eq_residualZero_card (X : ℕ) :
    (ThreeCaseExceptions X).card = (ResidualZeroExceptions X).card := by
  rw [threeCaseExceptions_eq_residualZero]

theorem threeCaseExceptions_subset_goldbachExceptions (X : ℕ) :
    ThreeCaseExceptions X ⊆ GoldbachExceptions X := by
  intro N hN
  rw [mem_threeCaseExceptions] at hN
  rw [mem_goldbachExceptions]
  refine ⟨hN.1, hN.2.1, ?_⟩
  intro hg
  rcases (goldbach_at_iff N).mp hg with htwo | hthree
  · exact hN.2.2 (Or.inr (Or.inl htwo))
  · exact hN.2.2 (Or.inr (Or.inr hthree))

theorem threeCase_card_le_goldbach_card (X : ℕ) :
    (ThreeCaseExceptions X).card ≤ (GoldbachExceptions X).card :=
  Finset.card_le_card (threeCaseExceptions_subset_goldbachExceptions X)

/-- Any externally proved bound for strong-Goldbach exceptions transfers to
both the author's failure count and the exact residual zero-survivor count. -/
theorem transfer_goldbach_exception_bound (B : ℕ → ℕ)
    (hB : ∀ X, (GoldbachExceptions X).card ≤ B X) :
    ∀ X, (ThreeCaseExceptions X).card ≤ B X ∧
      (ResidualZeroExceptions X).card ≤ B X := by
  intro X
  constructor
  · exact (threeCase_card_le_goldbach_card X).trans (hB X)
  · rw [← threeCase_eq_residualZero_card]
    exact (threeCase_card_le_goldbach_card X).trans (hB X)

/-- Composite natural numbers, with an explicit nontrivial factorization. -/
def CompositeNat (n : ℕ) : Prop :=
  ∃ a b, a < n ∧ b < n ∧ a * b = n

/-- A residual target with no Goldbach pair has a composite complement for
 each odd prime strictly below its midpoint. -/
theorem residual_composite_complement {N p : ℕ} (hR : Residual N)
    (hNG : ¬ GoldbachAt N) (hp : Nat.Prime p)
    (hodd : p % 2 = 1) (hmid : p < N / 2) :
    CompositeNat (N - p) := by
  have hN8 := residual_ge_eight hR
  have he := hR.1.2
  have hq2 : 2 ≤ N - p := by omega
  have hq_not_prime : ¬ Nat.Prime (N - p) := by
    intro hq
    apply hNG
    exact ⟨p, N - p, hp, hq, by omega⟩
  exact (Nat.not_prime_iff_exists_mul_eq hq2).mp hq_not_prime

/-- The same obstruction in the certified origin-3 coordinates: if the left
index survives, its reflected complement is composite whenever N has no
prime pair. -/
theorem origin3_reflected_composite {N a : ℕ} (hR : Residual N)
    (hNG : ¬ GoldbachAt N) (ha : Candidate N a) (hs : Survives a) :
    CompositeNat (C (S N - a)) := by
  have hN8 := residual_ge_eight hR
  have he := hR.1.2
  have hg := reflected_geometry hN8 he ha
  have hp : Nat.Prime (C a) := (prime_iff_survives a).mpr hs
  have hmid : C a < N / 2 := by omega
  have hc := residual_composite_complement hR hNG hp (by
    have hp3 : 3 ≤ ThreeCaseSieve.C a := by unfold ThreeCaseSieve.C; omega
    rcases hp.eq_two_or_odd with hp2 | hpo
    · omega
    · exact hpo) hmid
  have heq : N - C a = C (S N - a) := by omega
  simpa [heq] using hc

/- Every audited theorem is included; the output log is the dependency record. -/
#print axioms mem_threeCaseExceptions
#print axioms mem_goldbachExceptions
#print axioms mem_residualZeroExceptions
#print axioms no_coverage_iff_residual_no_threeCase
#print axioms no_reflected_iff_zero_card
#print axioms no_threeCase_iff_zero_card
#print axioms threeCase_iff_residualZero
#print axioms threeCaseExceptions_eq_residualZero
#print axioms threeCase_eq_residualZero_card
#print axioms threeCaseExceptions_subset_goldbachExceptions
#print axioms threeCase_card_le_goldbach_card
#print axioms transfer_goldbach_exception_bound
#print axioms CompositeNat
#print axioms residual_composite_complement
#print axioms origin3_reflected_composite

end ThreeCaseExceptional
