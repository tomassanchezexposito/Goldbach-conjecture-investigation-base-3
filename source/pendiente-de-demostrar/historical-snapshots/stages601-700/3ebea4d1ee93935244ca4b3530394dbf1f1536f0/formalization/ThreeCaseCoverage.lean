import Mathlib

/-! Stage L0: the author's inclusive three-case conjecture.
This file states the universal conjecture as a proposition, not as an axiom.
The theorems below are reductions, not a proof of universal coverage.
Compilation is pending in the target Lean/Mathlib environment. -/

namespace ThreeCaseCoverage

def InDomain (N : ℕ) : Prop := 4 ≤ N ∧ N % 2 = 0

def CaseOne (N : ℕ) : Prop := ∃ p : ℕ, Nat.Prime p ∧ p + 1 = N

def CaseTwo (N : ℕ) : Prop := ∃ p : ℕ, Nat.Prime p ∧ 2 * p = N

def CaseThree (N : ℕ) : Prop :=
  ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p < q ∧ p + q = N ∧
    2 * p < N ∧ N < 2 * q ∧ N - 2 * p = 2 * q - N

def Covered (N : ℕ) : Prop := CaseOne N ∨ CaseTwo N ∨ CaseThree N

def CoverageConjecture : Prop := ∀ N : ℕ, InDomain N → Covered N

-- The set formulation uses domain-restricted sets: CaseOne and CaseThree
-- considered alone can contain odd integers, which are outside the claim.
def EvenDomain : Set ℕ := {N | InDomain N}
def A : Set ℕ := {N | InDomain N ∧ CaseOne N}
def B : Set ℕ := {N | InDomain N ∧ CaseTwo N}
def C : Set ℕ := {N | InDomain N ∧ CaseThree N}

theorem coverage_iff_set_union : CoverageConjecture ↔ EvenDomain = A ∪ B ∪ C := by
  constructor
  · intro h
    ext N
    change InDomain N ↔ ((InDomain N ∧ CaseOne N) ∨
      (InDomain N ∧ CaseTwo N)) ∨ (InDomain N ∧ CaseThree N)
    constructor
    · intro hN
      have hc := h N hN
      change CaseOne N ∨ CaseTwo N ∨ CaseThree N at hc
      rcases hc with h1 | h2 | h3
      · exact Or.inl (Or.inl ⟨hN, h1⟩)
      · exact Or.inl (Or.inr ⟨hN, h2⟩)
      · exact Or.inr ⟨hN, h3⟩
    · intro hN
      rcases hN with (h1 | h2) | h3
      · exact h1.1
      · exact h2.1
      · exact h3.1
  · intro h N hN
    have hm : N ∈ EvenDomain := hN
    rw [h] at hm
    change ((InDomain N ∧ CaseOne N) ∨ (InDomain N ∧ CaseTwo N)) ∨
      (InDomain N ∧ CaseThree N) at hm
    rcases hm with (h1 | h2) | h3
    · exact Or.inl h1.2
    · exact Or.inr (Or.inl h2.2)
    · exact Or.inr (Or.inr h3.2)

-- Both inequalities matter when using truncated natural-number subtraction.
theorem reflection_iff_sum (N p q : ℕ) (hl : 2 * p ≤ N) (hr : N ≤ 2 * q) :
    N - 2 * p = 2 * q - N ↔ p + q = N := by
  omega

theorem reflected_pair_of_sum (N p q : ℕ) (hp : Nat.Prime p)
    (hq : Nat.Prime q) (hpq : p < q) (hs : p + q = N) : CaseThree N := by
  exact ⟨p, q, hp, hq, hpq, hs, by omega, by omega, by omega⟩

theorem case_three_iff_sum (N : ℕ) :
    CaseThree N ↔ ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p < q ∧ p + q = N := by
  constructor
  · rintro ⟨p, q, hp, hq, hlt, hs, _, _, _⟩
    exact ⟨p, q, hp, hq, hlt, hs⟩
  · rintro ⟨p, q, hp, hq, hlt, hs⟩
    exact reflected_pair_of_sum N p q hp hq hlt hs

theorem case_one_iff (N : ℕ) (hN : 4 ≤ N) :
    CaseOne N ↔ Nat.Prime (N - 1) := by
  constructor
  · rintro ⟨p, hp, hs⟩
    have he : N - 1 = p := by omega
    rw [he]
    exact hp
  · intro hp
    exact ⟨N - 1, hp, by omega⟩

theorem case_two_iff (N : ℕ) (heven : N % 2 = 0) :
    CaseTwo N ↔ Nat.Prime (N / 2) := by
  constructor
  · rintro ⟨p, hp, hs⟩
    have he : N / 2 = p := by omega
    rw [he]
    exact hp
  · intro hp
    exact ⟨N / 2, hp, by omega⟩

-- On the stated domain both N - 1 and N / 2 are at least 2,
-- so non-primality here is equivalent to compositeness.
def Residual (N : ℕ) : Prop :=
  InDomain N ∧ ¬ Nat.Prime (N - 1) ∧ ¬ Nat.Prime (N / 2)

def ResidualConjecture : Prop := ∀ N : ℕ, Residual N → CaseThree N

-- The actual local coverage reduction, without assuming any global conjecture.
theorem coverage_at_iff_residual (N : ℕ) (hN : InDomain N) :
    Covered N ↔ (Residual N → CaseThree N) := by
  constructor
  · intro hc hr
    change CaseOne N ∨ CaseTwo N ∨ CaseThree N at hc
    rcases hc with h1 | h2 | h3
    · exact (hr.2.1 ((case_one_iff N hN.1).mp h1)).elim
    · exact (hr.2.2 ((case_two_iff N hN.2).mp h2)).elim
    · exact h3
  · intro h
    by_cases h1 : Nat.Prime (N - 1)
    · exact Or.inl ((case_one_iff N hN.1).mpr h1)
    by_cases h2 : Nat.Prime (N / 2)
    · exact Or.inr (Or.inl ((case_two_iff N hN.2).mpr h2))
    · exact Or.inr (Or.inr (h ⟨hN, h1, h2⟩))

theorem coverage_iff_residual : CoverageConjecture ↔ ResidualConjecture := by
  constructor
  · intro h N hr
    exact (coverage_at_iff_residual N hr.1).mp (h N hr.1) hr
  · intro h N hN
    exact (coverage_at_iff_residual N hN).mpr (h N)

-- Strong Goldbach permits equal summands and does not permit the unit.
def GoldbachAt (N : ℕ) : Prop :=
  ∃ p q : ℕ, Nat.Prime p ∧ Nat.Prime q ∧ p + q = N

def StrongGoldbach : Prop := ∀ N : ℕ, InDomain N → GoldbachAt N

theorem goldbach_at_iff (N : ℕ) : GoldbachAt N ↔ CaseTwo N ∨ CaseThree N := by
  constructor
  · rintro ⟨p, q, hp, hq, hs⟩
    by_cases he : p = q
    · exact Or.inl ⟨p, hp, by omega⟩
    by_cases hl : p < q
    · exact Or.inr (reflected_pair_of_sum N p q hp hq hl hs)
    · exact Or.inr (reflected_pair_of_sum N q p hq hp (by omega) (by omega))
  · rintro (h2 | h3)
    · rcases h2 with ⟨p, hp, hs⟩
      exact ⟨p, p, hp, hp, by omega⟩
    · rcases h3 with ⟨p, q, hp, hq, _, hs, _, _, _⟩
      exact ⟨p, q, hp, hq, hs⟩

theorem goldbach_implies_coverage (h : StrongGoldbach) : CoverageConjecture := by
  intro N hN
  exact Or.inr ((goldbach_at_iff N).mp (h N hN))

-- The additional boundary needed to recover strong Goldbach.
def Boundary (N : ℕ) : Prop :=
  InDomain N ∧ Nat.Prime (N - 1) ∧ ¬ Nat.Prime (N / 2)

def BoundaryConjecture : Prop := ∀ N : ℕ, Boundary N → CaseThree N

theorem goldbach_iff_coverage_and_boundary :
    StrongGoldbach ↔ CoverageConjecture ∧ BoundaryConjecture := by
  constructor
  · intro h
    refine ⟨goldbach_implies_coverage h, ?_⟩
    intro N hb
    rcases (goldbach_at_iff N).mp (h N hb.1) with h2 | h3
    · exact (hb.2.2 ((case_two_iff N hb.1.2).mp h2)).elim
    · exact h3
  · rintro ⟨hc, hb⟩ N hN
    apply (goldbach_at_iff N).mpr
    have hcov := hc N hN
    change CaseOne N ∨ CaseTwo N ∨ CaseThree N at hcov
    rcases hcov with h1 | h2 | h3
    · by_cases hm : Nat.Prime (N / 2)
      · exact Or.inl ((case_two_iff N hN.2).mpr hm)
      · exact Or.inr (hb N ⟨hN, (case_one_iff N hN.1).mp h1, hm⟩)
    · exact Or.inl h2
    · exact Or.inr h3

-- Literal inclusion of 2 would make the author's statement false.
theorem two_not_covered : ¬ Covered 2 := by
  intro h
  change CaseOne 2 ∨ CaseTwo 2 ∨ CaseThree 2 at h
  rcases h with h1 | h2 | h3
  · rcases h1 with ⟨p, hp, hs⟩
    have hp2 := hp.two_le
    omega
  · rcases h2 with ⟨p, hp, hs⟩
    have hp2 := hp.two_le
    omega
  · rcases h3 with ⟨p, q, hp, hq, _, hs, _, _, _⟩
    have hp2 := hp.two_le
    have hq2 := hq.two_le
    omega

-- Overlap and genuine residual example.
theorem fourteen_all_cases : CaseOne 14 ∧ CaseTwo 14 ∧ CaseThree 14 := by
  exact ⟨⟨13, by decide, by decide⟩, ⟨7, by decide, by decide⟩,
    reflected_pair_of_sum 14 3 11 (by decide) (by decide) (by decide) (by decide)⟩

theorem sixteen_residual : Residual 16 := by
  refine ⟨⟨by decide, by decide⟩, ?_, ?_⟩
  · change ¬ Nat.Prime 15
    decide
  · change ¬ Nat.Prime 8
    decide

theorem sixteen_case_three : CaseThree 16 := by
  exact reflected_pair_of_sum 16 5 11 (by decide) (by decide) (by decide) (by decide)

-- A finite certificate with explicit witnesses. No native_decide.
theorem bounded_coverage_100 (N : ℕ) (hN : InDomain N) (hBound : N ≤ 100) : Covered N := by
  rcases hN with ⟨hlo, heven⟩
  interval_cases N <;> norm_num at heven
  · exact Or.inl ⟨3, by decide, by decide⟩
  · exact Or.inl ⟨5, by decide, by decide⟩
  · exact Or.inl ⟨7, by decide, by decide⟩
  · exact Or.inr (Or.inl ⟨5, by decide, by decide⟩)
  · exact Or.inl ⟨11, by decide, by decide⟩
  · exact Or.inl ⟨13, by decide, by decide⟩
  · exact Or.inr (Or.inr (reflected_pair_of_sum 16 3 13 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inl ⟨17, by decide, by decide⟩
  · exact Or.inl ⟨19, by decide, by decide⟩
  · exact Or.inr (Or.inl ⟨11, by decide, by decide⟩)
  · exact Or.inl ⟨23, by decide, by decide⟩
  · exact Or.inr (Or.inl ⟨13, by decide, by decide⟩)
  · exact Or.inr (Or.inr (reflected_pair_of_sum 28 5 23 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inl ⟨29, by decide, by decide⟩
  · exact Or.inl ⟨31, by decide, by decide⟩
  · exact Or.inr (Or.inl ⟨17, by decide, by decide⟩)
  · exact Or.inr (Or.inr (reflected_pair_of_sum 36 5 31 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inl ⟨37, by decide, by decide⟩
  · exact Or.inr (Or.inr (reflected_pair_of_sum 40 3 37 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inl ⟨41, by decide, by decide⟩
  · exact Or.inl ⟨43, by decide, by decide⟩
  · exact Or.inr (Or.inl ⟨23, by decide, by decide⟩)
  · exact Or.inl ⟨47, by decide, by decide⟩
  · exact Or.inr (Or.inr (reflected_pair_of_sum 50 3 47 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inr (Or.inr (reflected_pair_of_sum 52 5 47 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inl ⟨53, by decide, by decide⟩
  · exact Or.inr (Or.inr (reflected_pair_of_sum 56 3 53 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inr (Or.inl ⟨29, by decide, by decide⟩)
  · exact Or.inl ⟨59, by decide, by decide⟩
  · exact Or.inl ⟨61, by decide, by decide⟩
  · exact Or.inr (Or.inr (reflected_pair_of_sum 64 3 61 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inr (Or.inr (reflected_pair_of_sum 66 5 61 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inl ⟨67, by decide, by decide⟩
  · exact Or.inr (Or.inr (reflected_pair_of_sum 70 3 67 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inl ⟨71, by decide, by decide⟩
  · exact Or.inl ⟨73, by decide, by decide⟩
  · exact Or.inr (Or.inr (reflected_pair_of_sum 76 3 73 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inr (Or.inr (reflected_pair_of_sum 78 5 73 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inl ⟨79, by decide, by decide⟩
  · exact Or.inr (Or.inl ⟨41, by decide, by decide⟩)
  · exact Or.inl ⟨83, by decide, by decide⟩
  · exact Or.inr (Or.inl ⟨43, by decide, by decide⟩)
  · exact Or.inr (Or.inr (reflected_pair_of_sum 88 5 83 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inl ⟨89, by decide, by decide⟩
  · exact Or.inr (Or.inr (reflected_pair_of_sum 92 3 89 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inr (Or.inl ⟨47, by decide, by decide⟩)
  · exact Or.inr (Or.inr (reflected_pair_of_sum 96 7 89 (by decide) (by decide) (by decide) (by decide)))
  · exact Or.inl ⟨97, by decide, by decide⟩
  · exact Or.inr (Or.inr (reflected_pair_of_sum 100 3 97 (by decide) (by decide) (by decide) (by decide)))

-- Audit dependencies after compilation.
#print axioms coverage_iff_set_union
#print axioms reflection_iff_sum
#print axioms case_three_iff_sum
#print axioms case_one_iff
#print axioms case_two_iff
#print axioms coverage_at_iff_residual
#print axioms coverage_iff_residual
#print axioms goldbach_iff_coverage_and_boundary
#print axioms two_not_covered
#print axioms fourteen_all_cases
#print axioms sixteen_residual
#print axioms sixteen_case_three
#print axioms bounded_coverage_100

end ThreeCaseCoverage
