import ThreeCaseCoverage

/-! Stage 78: exact origin-3 additive and reflected sieves.
All results below are reductions; no universal survivor assertion is assumed.
Natural subtraction is truncated, and all required bounds are proved explicitly.
-/

namespace ThreeCaseSieve

def C (a : ℕ) : ℕ := 3 + 2 * a
def OddPrime (r : ℕ) : Prop := Nat.Prime r ∧ r % 2 = 1
def Forbidden (r a : ℕ) : Prop := ∃ k : ℕ, a = (r ^ 2 - 3) / 2 + k * r
def Survives (a : ℕ) : Prop := ∀ r, OddPrime r → ¬ Forbidden r a

theorem oddPrime_three_le {r : ℕ} (hr : OddPrime r) : 3 ≤ r := by
  have := hr.1.two_le
  have := hr.2
  omega

theorem anchor_exact {r : ℕ} (hr : OddPrime r) :
    3 + 2 * ((r ^ 2 - 3) / 2) = r ^ 2 := by
  have h3 := oddPrime_three_le hr
  have hs : 3 ≤ r ^ 2 := by nlinarith
  have hm : r ^ 2 % 2 = 1 := by
    simp [pow_two, Nat.mul_mod, hr.2]
  omega

theorem forbidden_iff {r a : ℕ} (hr : OddPrime r) :
    Forbidden r a ↔ r ^ 2 ≤ C a ∧ r ∣ C a := by
  have he := anchor_exact hr
  have h3 := oddPrime_three_le hr
  constructor
  · rintro ⟨k, hk⟩
    have hc : C a = r ^ 2 + 2 * k * r := by unfold C; nlinarith [hk]
    refine ⟨by nlinarith, r + 2 * k, ?_⟩
    rw [hc]
    ring
  · rintro ⟨hs, t, ht⟩
    have hrt : r ≤ t := by nlinarith
    have hmod : t % 2 = 1 := by
      have hm := congrArg (fun n : ℕ => n % 2) ht
      simpa [C, Nat.add_mod, Nat.mul_mod, hr.2] using hm.symm
    have ht' : t = r + 2 * ((t - r) / 2) := by have := hr.2; omega
    refine ⟨(t - r) / 2, ?_⟩
    unfold C at ht
    nlinarith

theorem prime_iff_survives (a : ℕ) : Nat.Prime (C a) ↔ Survives a := by
  constructor
  · intro hp r hr hf
    obtain ⟨hs, hd⟩ := (forbidden_iff hr).mp hf
    have h3 := oddPrime_three_le hr
    rcases hp.eq_one_or_self_of_dvd r hd with h | h
    · omega
    · nlinarith
  · intro h
    by_contra hp
    let r := (C a).minFac
    have hc : 3 ≤ C a := by unfold C; omega
    have hr : Nat.Prime r := Nat.minFac_prime (by omega)
    have hd : r ∣ C a := Nat.minFac_dvd _
    have hs : r ^ 2 ≤ C a := Nat.minFac_sq_le_self (by omega) hp
    have ho : r % 2 = 1 := by
      rcases hr.eq_two_or_odd with h2 | ho
      · have hm := Nat.mod_eq_zero_of_dvd hd
        rw [h2] at hm
        simp [C, Nat.add_mod] at hm
      · exact ho
    exact h r ⟨hr, ho⟩ ((forbidden_iff ⟨hr, ho⟩).mpr ⟨hs, hd⟩)

theorem prime_iff_finite_sieve (a : ℕ) :
    Nat.Prime (C a) ↔ ∀ r, OddPrime r → r ^ 2 ≤ C a → ¬ Forbidden r a := by
  rw [prime_iff_survives]
  constructor
  · intro h r hr _; exact h r hr
  · intro h r hr hf
    exact h r hr ((forbidden_iff hr).mp hf).1 hf

def S (N : ℕ) : ℕ := N / 2 - 3
def Candidate (N a : ℕ) : Prop := a < S N - a
def ReflectedSurvivor (N a : ℕ) : Prop :=
  Candidate N a ∧ Survives a ∧ Survives (S N - a)
def FiniteSurvivor (N a : ℕ) : Prop :=
  Candidate N a ∧ ∀ r, OddPrime r → r ^ 2 ≤ N - 3 →
    ¬ Forbidden r a ∧ ¬ Forbidden r (S N - a)

theorem reflected_geometry {N a : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (ha : Candidate N a) :
    C a + C (S N - a) = N ∧ C a < C (S N - a) ∧
    N - 2 * C a = 2 * C (S N - a) - N ∧
    N - 2 * C a = 2 * ((S N - a) - a) ∧
    C (S N - a) - C a = 2 * ((S N - a) - a) ∧
    C a ≤ N - 3 ∧ C (S N - a) ≤ N - 3 := by
  unfold Candidate S at ha
  unfold C S
  omega

theorem simultaneous_primes_iff (N a : ℕ) :
    Nat.Prime (C a) ∧ Nat.Prime (C (S N - a)) ↔
    Survives a ∧ Survives (S N - a) := by
  rw [prime_iff_survives, prime_iff_survives]

theorem finite_cutoff {N a : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    ReflectedSurvivor N a ↔ FiniteSurvivor N a := by
  constructor
  · rintro ⟨ha, hp, hq⟩
    exact ⟨ha, fun r hr _ => ⟨hp r hr, hq r hr⟩⟩
  · rintro ⟨ha, hf⟩
    have hg := reflected_geometry hN he ha
    refine ⟨ha, ?_, ?_⟩
    · intro r hr hb
      have hs := (forbidden_iff hr).mp hb
      exact (hf r hr (le_trans hs.1 hg.2.2.2.2.2.1)).1 hb
    · intro r hr hb
      have hs := (forbidden_iff hr).mp hb
      exact (hf r hr (le_trans hs.1 hg.2.2.2.2.2.2)).2 hb

theorem pair_odd {N p q : ℕ} (he : N % 2 = 0)
    (hp : Nat.Prime p) (hq : Nat.Prime q) (hlt : p < q) (hs : p + q = N) :
    3 ≤ p ∧ p % 2 = 1 ∧ 3 ≤ q ∧ q % 2 = 1 := by
  have hp2 := hp.two_le
  have hq2 := hq.two_le
  rcases hp.eq_two_or_odd with hp' | hp' <;>
    rcases hq.eq_two_or_odd with hq' | hq' <;> omega

theorem pair_unique_index {N p q : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (hp : Nat.Prime p) (hq : Nat.Prime q) (hlt : p < q) (hs : p + q = N) :
    ∃! a, ReflectedSurvivor N a ∧ C a = p ∧ C (S N - a) = q := by
  obtain ⟨hp3, hpo, hq3, hqo⟩ := pair_odd he hp hq hlt hs
  let a := (p - 3) / 2
  have hpa : C a = p := by unfold C a; omega
  have hqa : C (S N - a) = q := by unfold C S a; omega
  have ha : Candidate N a := by unfold Candidate S a; omega
  refine ⟨a, ⟨⟨ha, ?_, ?_⟩, hpa, hqa⟩, ?_⟩
  · apply (prime_iff_survives a).mp
    rwa [hpa]
  · apply (prime_iff_survives (S N - a)).mp
    rwa [hqa]
  · intro a' h'
    have hh := h'.2.1
    unfold C at hh hpa
    omega

theorem caseThree_iff_survivor {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    ThreeCaseCoverage.CaseThree N ↔ ∃ a, ReflectedSurvivor N a := by
  rw [ThreeCaseCoverage.case_three_iff_sum]
  constructor
  · rintro ⟨p, q, hp, hq, hlt, hs⟩
    obtain ⟨a, ha, _⟩ := pair_unique_index hN he hp hq hlt hs
    exact ⟨a, ha.1⟩
  · rintro ⟨a, ha, hp, hq⟩
    have hg := reflected_geometry hN he ha
    exact ⟨C a, C (S N - a), (prime_iff_survives _).mpr hp,
      (prime_iff_survives _).mpr hq, hg.2.1, hg.1⟩

theorem four_six_covered :
    ThreeCaseCoverage.Covered 4 ∧ ThreeCaseCoverage.Covered 6 := by
  exact ⟨Or.inl ⟨3, by decide, by decide⟩,
    Or.inl ⟨5, by decide, by decide⟩⟩

theorem four_six_not_residual :
    ¬ ThreeCaseCoverage.Residual 4 ∧ ¬ ThreeCaseCoverage.Residual 6 := by
  constructor
  · intro h; exact h.2.1 (by decide)
  · intro h; exact h.2.1 (by decide)

theorem residual_ge_eight {N : ℕ} (h : ThreeCaseCoverage.Residual N) : 8 ≤ N := by
  have hn4 : N ≠ 4 := fun he => four_six_not_residual.1 (he ▸ h)
  have hn6 : N ≠ 6 := fun he => four_six_not_residual.2 (he ▸ h)
  have hd := h.1
  unfold ThreeCaseCoverage.InDomain at hd
  omega

def ResidualSieveConjecture : Prop :=
  ∀ N, ThreeCaseCoverage.Residual N → ∃ a, FiniteSurvivor N a

theorem coverage_iff_residual_sieve :
    ThreeCaseCoverage.CoverageConjecture ↔ ResidualSieveConjecture := by
  rw [ThreeCaseCoverage.coverage_iff_residual]
  constructor
  · intro h N hR
    obtain ⟨a, ha⟩ := (caseThree_iff_survivor (residual_ge_eight hR) hR.1.2).mp (h N hR)
    exact ⟨a, (finite_cutoff (residual_ge_eight hR) hR.1.2).mp ha⟩
  · intro h N hR
    obtain ⟨a, ha⟩ := h N hR
    apply (caseThree_iff_survivor (residual_ge_eight hR) hR.1.2).mpr
    exact ⟨a, (finite_cutoff (residual_ge_eight hR) hR.1.2).mpr ha⟩

theorem pair_unique_finite_index {N p q : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (hp : Nat.Prime p) (hq : Nat.Prime q) (hlt : p < q) (hs : p + q = N) :
    ∃! a, FiniteSurvivor N a ∧ C a = p ∧ C (S N - a) = q := by
  obtain ⟨a, ha, hu⟩ := pair_unique_index hN he hp hq hlt hs
  refine ⟨a, ⟨(finite_cutoff hN he).mp ha.1, ha.2⟩, ?_⟩
  intro b hb
  exact hu b ⟨(finite_cutoff hN he).mpr hb.1, hb.2⟩

/-! Finite sets: sorted representatives count each unordered distinct pair once.
The removed positions are the union of forbidden and reflected forbidden
positions, intersected with the candidate set. Classical decidability here
defines finite sets; no computational oracle is used to prove existence. -/

noncomputable def I (N : ℕ) : Finset ℕ := by
  classical
  exact (Finset.range (S N + 1)).filter (Candidate N)

noncomputable def Removed (N : ℕ) : Finset ℕ := by
  classical
  exact (I N).filter (fun a => ∃ r, OddPrime r ∧ r ^ 2 ≤ N - 3 ∧
    (Forbidden r a ∨ Forbidden r (S N - a)))

noncomputable def PrimePairs (N : ℕ) : Finset (ℕ × ℕ) := by
  classical
  exact ((Finset.range (N + 1)) ×ˢ (Finset.range (N + 1))).filter
    (fun pq => Nat.Prime pq.1 ∧ Nat.Prime pq.2 ∧ pq.1 < pq.2 ∧ pq.1 + pq.2 = N)

noncomputable def R (N : ℕ) : ℕ := (PrimePairs N).card

theorem mem_I (N a : ℕ) : a ∈ I N ↔ Candidate N a := by
  classical
  simp only [I, Finset.mem_filter, Finset.mem_range]
  constructor
  · exact fun h => h.2
  · intro h
    refine ⟨?_, h⟩
    unfold Candidate at h
    omega

theorem mem_unremoved (N a : ℕ) : a ∈ I N \ Removed N ↔ FiniteSurvivor N a := by
  classical
  simp only [Finset.mem_sdiff, Removed, Finset.mem_filter, mem_I]
  unfold FiniteSurvivor
  constructor
  · rintro ⟨ha, hn⟩
    refine ⟨ha, ?_⟩
    intro r hr hs
    exact ⟨fun hf => hn ⟨ha, r, hr, hs, Or.inl hf⟩,
      fun hf => hn ⟨ha, r, hr, hs, Or.inr hf⟩⟩
  · rintro ⟨ha, hf⟩
    refine ⟨ha, ?_⟩
    rintro ⟨_, r, hr, hs, hb⟩
    exact hb.elim (hf r hr hs).1 (hf r hr hs).2

theorem mem_primePairs (N : ℕ) (pq : ℕ × ℕ) :
    pq ∈ PrimePairs N ↔
    Nat.Prime pq.1 ∧ Nat.Prime pq.2 ∧ pq.1 < pq.2 ∧ pq.1 + pq.2 = N := by
  classical
  simp only [PrimePairs, Finset.mem_filter, Finset.mem_product, Finset.mem_range]
  constructor
  · exact fun h => h.2
  · intro h
    exact ⟨⟨by omega, by omega⟩, h⟩

theorem cardinality_identity {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    R N = (I N \ Removed N).card := by
  classical
  unfold R
  symm
  apply Finset.card_bij (fun a _ => (C a, C (S N - a)))
  · intro a ha
    have hf := (mem_unremoved N a).mp ha
    have hr := (finite_cutoff hN he).mpr hf
    have hg := reflected_geometry hN he hr.1
    exact (mem_primePairs N _).mpr ⟨(prime_iff_survives _).mpr hr.2.1,
      (prime_iff_survives _).mpr hr.2.2, hg.2.1, hg.1⟩
  · intro a ha b hb hab
    have hc : C a = C b := congrArg Prod.fst hab
    unfold C at hc
    omega
  · intro pq hpq
    obtain ⟨hp, hq, hlt, hs⟩ := (mem_primePairs N pq).mp hpq
    obtain ⟨a, ha, _⟩ := pair_unique_finite_index hN he hp hq hlt hs
    exact ⟨a, (mem_unremoved N a).mpr ha.1, Prod.ext ha.2.1 ha.2.2⟩

-- Audit every theorem introduced by this module, including supporting lemmas.
#print axioms oddPrime_three_le
#print axioms anchor_exact
#print axioms forbidden_iff
#print axioms prime_iff_survives
#print axioms prime_iff_finite_sieve
#print axioms reflected_geometry
#print axioms simultaneous_primes_iff
#print axioms finite_cutoff
#print axioms pair_odd
#print axioms pair_unique_index
#print axioms caseThree_iff_survivor
#print axioms four_six_covered
#print axioms four_six_not_residual
#print axioms residual_ge_eight
#print axioms coverage_iff_residual_sieve
#print axioms pair_unique_finite_index
#print axioms mem_I
#print axioms mem_unremoved
#print axioms mem_primePairs
#print axioms cardinality_identity

end ThreeCaseSieve
