import IntrinsicAudit

set_option autoImplicit false

namespace O78_1_Cardinality

open ThreeCaseSieve

/-- OPEN proposition, not a proof or an axiom. -/
def SurvivorCardinalityConjecture : Prop :=
  ∀ N : ℕ, SanchezThreeCases.H N →
    1 ≤ ((I N) \ (Removed N)).card

theorem cardinality_iff_noncover :
    SurvivorCardinalityConjecture ↔ IntrinsicAudit.NoncoverConjecture := by
  unfold SurvivorCardinalityConjecture IntrinsicAudit.NoncoverConjecture
  constructor
  · intro h N hN
    obtain ⟨a, ha⟩ := Finset.card_pos.mp (h N hN)
    obtain ⟨haI, haR⟩ := Finset.mem_sdiff.mp ha
    exact ⟨a, haI, haR⟩
  · intro h N hN
    obtain ⟨a, haI, haR⟩ := h N hN
    exact Finset.card_pos.mpr ⟨a, Finset.mem_sdiff.mpr ⟨haI, haR⟩⟩

theorem sanchez_of_cardinality (h : SurvivorCardinalityConjecture) :
    SanchezThreeCases.sanchez_three_cases_conjecture :=
  IntrinsicAudit.original_iff_noncover.mpr (cardinality_iff_noncover.mp h)

#print axioms cardinality_iff_noncover
#print axioms sanchez_of_cardinality

end O78_1_Cardinality
