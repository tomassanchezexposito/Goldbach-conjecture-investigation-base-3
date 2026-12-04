import ThreeCaseSieve
import SanchezThreeCases.Algebra

/-! Audit of the supplied intrinsic formulation.
Historical Stage 78 proofs are imported unmodified. No open conjecture is
assumed. This file connects the standalone formulation to those proofs. -/

namespace IntrinsicAudit
open ThreeCaseSieve

theorem elementary_prime_iff (p : ℕ) :
    SanchezThreeCases.IsPrime p ↔ Nat.Prime p := by
  exact Nat.prime_def_lt'.symm

theorem standalone_H_iff (N : ℕ) :
    SanchezThreeCases.H N ↔ ThreeCaseCoverage.Residual N := by
  unfold SanchezThreeCases.H SanchezThreeCases.Eligible SanchezThreeCases.Composite
    ThreeCaseCoverage.Residual ThreeCaseCoverage.InDomain
  simp only [elementary_prime_iff]
  constructor
  · rintro ⟨hd, h1, h2⟩
    exact ⟨hd, h1.2, h2.2⟩
  · rintro ⟨hd, h1, h2⟩
    have hn := hd.1
    exact ⟨hd, ⟨by omega, h1⟩, ⟨by omega, h2⟩⟩

theorem standalone_third_iff (N : ℕ) :
    SanchezThreeCases.CaseThree N ↔ ThreeCaseCoverage.CaseThree N := by
  rw [ThreeCaseCoverage.case_three_iff_sum]
  unfold SanchezThreeCases.CaseThree
  simp only [elementary_prime_iff, eq_comm]

theorem standalone_residual_iff :
    SanchezThreeCases.residual_conjecture ↔ ThreeCaseCoverage.ResidualConjecture := by
  unfold SanchezThreeCases.residual_conjecture ThreeCaseCoverage.ResidualConjecture
  constructor
  · intro h N hn
    exact (standalone_third_iff N).mp (h N ((standalone_H_iff N).mpr hn))
  · intro h N hn
    exact (standalone_third_iff N).mpr (h N ((standalone_H_iff N).mp hn))

/-- The coordinate equation itself is true of every odd x at least three. -/
theorem coordinate_identity (x : ℕ) (hx : 3 ≤ x) (ho : x % 2 = 1) :
    C ((x - 3) / 2) = x := by
  unfold C
  omega

/-- Literal use of the coordinate identity as a composite test is false. -/
theorem coordinate_not_composite_test :
    Nat.Prime 3 ∧ C ((3 - 3) / 2) = 3 := by
  exact ⟨by decide, by decide⟩

/-- Composite index iff membership of an anchored progression. -/
theorem composite_iff_forbidden (a : ℕ) :
    SanchezThreeCases.Composite (C a) ↔ ∃ r, OddPrime r ∧ Forbidden r a := by
  classical
  unfold SanchezThreeCases.Composite
  rw [elementary_prime_iff, prime_iff_survives]
  constructor
  · rintro ⟨_, hn⟩
    by_contra h
    apply hn
    intro r hr hf
    exact h ⟨r, hr, hf⟩
  · rintro ⟨r, hr, hf⟩
    refine ⟨by unfold C; omega, ?_⟩
    intro hs
    exact hs r hr hf

/-- Literal intrinsic third case: two surviving indices, ordered endpoints,
    and both equalities of reflected distances in the integers. -/
def IntrinsicThird (N : ℕ) : Prop :=
  ∃ a b : ℕ, a < b ∧ C a + C b = N ∧ Survives a ∧ Survives b ∧
    ((N : ℤ) - 2 * (C a : ℤ) = 2 * (C b : ℤ) - (N : ℤ)) ∧
    ((N : ℤ) - 2 * (C a : ℤ) = (C b : ℤ) - (C a : ℤ))

theorem intrinsic_third_iff (N : ℕ) (hN : 8 ≤ N) (he : N % 2 = 0) :
    SanchezThreeCases.CaseThree N ↔ IntrinsicThird N := by
  rw [standalone_third_iff, caseThree_iff_survivor hN he]
  constructor
  · rintro ⟨a, ha, hp, hq⟩
    have hg := reflected_geometry hN he ha
    refine ⟨a, S N - a, ha, hg.1, hp, hq, ?_, ?_⟩
    · exact (SanchezThreeCases.reflected_double_symmetry N _ _).mpr hg.1
    · exact SanchezThreeCases.reflected_distance N _ _ hg.1
  · rintro ⟨a, b, hab, hs, hp, hq, _, _⟩
    have hb : b = S N - a := by
      unfold C at hs
      unfold S
      omega
    subst b
    exact ⟨a, hab, hp, hq⟩

/-- Exact interval length, including the strict exclusion of the midpoint. -/
theorem candidate_interval (N : ℕ) (hN : 8 ≤ N) (he : N % 2 = 0) :
    I N = Finset.range ((N - 4) / 4) := by
  ext a
  rw [mem_I, Finset.mem_range]
  unfold Candidate S
  omega

theorem candidate_interval_card (N : ℕ) (hN : 8 ≤ N) (he : N % 2 = 0) :
    (I N).card = (N - 4) / 4 := by
  rw [candidate_interval N hN he, Finset.card_range]

def IntrinsicConjecture : Prop :=
  ∀ N, SanchezThreeCases.H N → IntrinsicThird N

def NoncoverConjecture : Prop :=
  ∀ N, SanchezThreeCases.H N → ∃ a, a ∈ I N ∧ a ∉ Removed N

theorem original_iff_intrinsic :
    SanchezThreeCases.sanchez_three_cases_conjecture ↔ IntrinsicConjecture := by
  rw [SanchezThreeCases.conjecture_iff_residual]
  unfold SanchezThreeCases.residual_conjecture IntrinsicConjecture
  constructor
  · intro h N hh
    have hr := (standalone_H_iff N).mp hh
    exact (intrinsic_third_iff N (residual_ge_eight hr) hr.1.2).mp (h N hh)
  · intro h N hh
    have hr := (standalone_H_iff N).mp hh
    exact (intrinsic_third_iff N (residual_ge_eight hr) hr.1.2).mpr (h N hh)

theorem original_iff_noncover :
    SanchezThreeCases.sanchez_three_cases_conjecture ↔ NoncoverConjecture := by
  rw [SanchezThreeCases.conjecture_iff_residual, standalone_residual_iff,
    ← ThreeCaseCoverage.coverage_iff_residual, coverage_iff_residual_sieve]
  unfold ResidualSieveConjecture NoncoverConjecture
  constructor
  · intro h N hh
    obtain ⟨a, ha⟩ := h N ((standalone_H_iff N).mp hh)
    exact ⟨a, Finset.mem_sdiff.mp ((mem_unremoved N a).mpr ha)⟩
  · intro h N hh
    obtain ⟨a, ha⟩ := h N ((standalone_H_iff N).mpr hh)
    exact ⟨a, (mem_unremoved N a).mp (Finset.mem_sdiff.mpr ha)⟩

/-- If N-1 is divisible by t, the correct congruence is 2s+5=0 mod t. -/
theorem residual_shift_correct (N t : ℕ) (hN : 8 ≤ N)
    (he : N % 2 = 0) (hd : t ∣ N - 1) :
    t ∣ 2 * S N + 5 := by
  have h : 2 * S N + 5 = N - 1 := by unfold S; omega
  rwa [h]

/-- The proposed s=-2 mod t is impossible under the same hypothesis. -/
theorem residual_shift_not_minus_two (N t : ℕ) (hN : 8 ≤ N)
    (he : N % 2 = 0) (ht : 2 ≤ t) (hd : t ∣ N - 1) :
    ¬ t ∣ S N + 2 := by
  intro hb
  have h1 := residual_shift_correct N t hN he hd
  have h2 : t ∣ 2 * (S N + 2) := dvd_mul_of_dvd_right hb 2
  have h3 := Nat.dvd_sub h1 h2
  have hh : 2 * S N + 5 - 2 * (S N + 2) = 1 := by omega
  rw [hh] at h3
  have h4 := Nat.le_of_dvd (by decide : 0 < 1) h3
  omega

/-- Even when r divides N, the clipped anchored deletion sets can differ.
    N=50 is residual with odd composite midpoint 25, r=5, index a=1. -/
theorem anchored_sets_not_equal :
    ThreeCaseCoverage.Residual 50 ∧ Nat.Prime 5 ∧ 5 ∣ 50 ∧
    5 ∣ 50 / 2 ∧ Candidate 50 1 ∧
    ¬ Forbidden 5 1 ∧ Forbidden 5 (S 50 - 1) := by
  refine ⟨?_, by decide, by decide, by decide, ?_, ?_, ?_⟩
  · unfold ThreeCaseCoverage.Residual ThreeCaseCoverage.InDomain
    decide
  · unfold Candidate S
    decide
  · rintro ⟨k, hk⟩
    norm_num at hk
    omega
  · exact ⟨2, by decide⟩

/-- Boundary proposition, not a claim of strict logical independence. -/
theorem goldbach_boundary_equivalence :
    ThreeCaseCoverage.StrongGoldbach ↔
      SanchezThreeCases.sanchez_three_cases_conjecture ∧ ThreeCaseCoverage.BoundaryConjecture := by
  rw [SanchezThreeCases.conjecture_iff_residual, standalone_residual_iff,
    ← ThreeCaseCoverage.coverage_iff_residual]
  exact ThreeCaseCoverage.goldbach_iff_coverage_and_boundary

#print axioms elementary_prime_iff
#print axioms standalone_H_iff
#print axioms standalone_third_iff
#print axioms standalone_residual_iff
#print axioms coordinate_identity
#print axioms coordinate_not_composite_test
#print axioms composite_iff_forbidden
#print axioms intrinsic_third_iff
#print axioms candidate_interval
#print axioms candidate_interval_card
#print axioms original_iff_intrinsic
#print axioms original_iff_noncover
#print axioms residual_shift_correct
#print axioms residual_shift_not_minus_two
#print axioms anchored_sets_not_equal
#print axioms goldbach_boundary_equivalence

end IntrinsicAudit
