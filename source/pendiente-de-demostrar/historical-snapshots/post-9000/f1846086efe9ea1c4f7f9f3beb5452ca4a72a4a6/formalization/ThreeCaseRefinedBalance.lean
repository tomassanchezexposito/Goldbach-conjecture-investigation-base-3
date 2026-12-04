import ThreeCaseBalanceCoverage

/-! Stages 94–95: exact refined balance and shared-factor structure.
No positivity assertion or analytic estimate is assumed. -/
namespace ThreeCaseRefinedBalance
open ThreeCaseSieve ThreeCaseIntersections ThreeCaseSignedBalance
open ThreeCaseCoverage ThreeCaseBalanceCoverage

def Shared (x y : ℕ) : Prop :=
  ∃ r : ℕ, Nat.Prime r ∧ r ∣ x ∧ r ∣ y

def PrimeSquare (x : ℕ) : Prop :=
  ∃ r : ℕ, Nat.Prime r ∧ x = r * r

def Defective (N a : ℕ) : Prop :=
  Shared (C a) (C (S N-a)) ∨ PrimeSquare (C a) ∨ PrimeSquare (C (S N-a))

noncomputable def Defects (N : ℕ) : Finset ℕ := by
  classical
  exact (LateClass N false false).filter (Defective N)

noncomputable def CleanSS (N : ℕ) : Finset ℕ := by
  classical
  exact (LateClass N false false).filter (fun a => ¬ Defective N a)

noncomputable def D (N : ℕ) : ℕ := (Defects N).card
noncomputable def SS0 (N : ℕ) : ℕ := (CleanSS N).card
noncomputable def DeltaStar (N : ℕ) : ℤ := (PP N : ℤ) - (SS0 N : ℤ)

theorem refined_partition (N : ℕ) :
    LateClass N false false = Defects N ∪ CleanSS N := by
  classical
  ext a
  simp only [Defects, CleanSS, Finset.mem_union, Finset.mem_filter]
  tauto

theorem refined_disjoint (N : ℕ) : Disjoint (Defects N) (CleanSS N) := by
  classical
  rw [Finset.disjoint_left]
  intro a ha hb
  exact (Finset.mem_filter.mp hb).2 (Finset.mem_filter.mp ha).2

theorem refined_card (N : ℕ) : SS N = D N + SS0 N := by
  unfold SS D SS0
  rw [refined_partition N, Finset.card_union_of_disjoint (refined_disjoint N)]

theorem improved_balance (N : ℕ) : DeltaStar N = Delta N + (D N : ℤ) := by
  have h := refined_card N
  unfold DeltaStar Delta
  omega

theorem refined_recovery {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    (R N : ℤ) = DeltaStar N + (SS0 N : ℤ) := by
  have h := pp_eq_R hN he
  unfold DeltaStar
  omega

theorem refined_positive_iff {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    0 < R N ↔ -(SS0 N : ℤ) < DeltaStar N := by
  have h := refined_recovery hN he
  omega

theorem refined_bad_subset (N : ℕ) (h : DeltaStar N ≤ 0) : Delta N ≤ 0 := by
  have hh := improved_balance N
  omega

theorem refined_sufficient (N : ℕ) (h : Residual N) (hd : 0 < DeltaStar N) :
    Covered N := by
  apply (residual_positive_iff N h).mpr
  have hr := refined_recovery (residual_ge_eight h) h.1.2
  omega

theorem coverage_iff_resolve_refined :
    CoverageConjecture ↔ ∀ N, Residual N → DeltaStar N ≤ 0 → 0 < R N := by
  constructor
  · intro h N hr _
    exact (residual_positive_iff N hr).mp (h N hr.1)
  · intro h
    apply coverage_iff_residual.mpr
    intro N hr
    apply (R_pos_iff_caseThree N).mp
    by_cases hd : DeltaStar N ≤ 0
    · exact h N hr hd
    · exact (residual_positive_iff N hr).mp (refined_sufficient N hr (by omega))

theorem shared_iff_not_coprime (x y : ℕ) : Shared x y ↔ ¬ Nat.Coprime x y := by
  classical
  constructor
  · rintro ⟨r, hr, hx, hy⟩ hc
    have hg : Nat.gcd x y = 1 := hc
    have hd := Nat.dvd_gcd hx hy
    rw [hg] at hd
    have h := Nat.le_of_dvd (by decide : 0 < 1) hd
    have hp := hr.two_le
    omega
  · intro h
    by_cases hs : Shared x y
    · exact hs
    · exact False.elim (h (Nat.coprime_of_dvd fun k hk hx hy => hs ⟨k,hk,hx,hy⟩))

theorem semiprime_factor_of_dvd {x r : ℕ} (hx : Semiprime x)
    (hr : Nat.Prime r) (hd : r ∣ x) :
    ∃ s, Nat.Prime s ∧ x = r*s := by
  obtain ⟨p,q,hp,hq,he⟩ := hx
  rw [he] at hd
  rcases hr.dvd_mul.mp hd with h | h
  · have hh := (Nat.dvd_prime_two_le hp hr.two_le).mp h
    subst p
    exact ⟨q,hq,he⟩
  · have hh := (Nat.dvd_prime_two_le hq hr.two_le).mp h
    subst q
    exact ⟨p,hp,by simpa [Nat.mul_comm] using he⟩

theorem shared_factorization {x y : ℕ} (hx : Semiprime x) (hy : Semiprime y) :
    Shared x y ↔ ∃ r s t, Nat.Prime r ∧ Nat.Prime s ∧ Nat.Prime t ∧
      x = r*s ∧ y = r*t := by
  constructor
  · rintro ⟨r,hr,hdx,hdy⟩
    obtain ⟨s,hs,he⟩ := semiprime_factor_of_dvd hx hr hdx
    obtain ⟨t,ht,hf⟩ := semiprime_factor_of_dvd hy hr hdy
    exact ⟨r,s,t,hr,hs,ht,he,hf⟩
  · rintro ⟨r,s,t,hr,_,_,he,hf⟩
    exact ⟨r,hr,⟨s,he⟩,⟨t,hf⟩⟩

theorem shared_sum_divisor {N r s t : ℕ} (h : r*s+r*t=N) :
    r ∣ N := ⟨s+t, by rw [← h]; ring⟩

theorem ordered_late_factors_large {N a r s : ℕ} (hr : Nat.Prime r)
    (hrs : r ≤ s) (hprod : C a = r*s) (hl : LateEndpoint N a) :
    cubeRoot (N-3) < r ∧ cubeRoot (N-3) < s := by
  have hodd : OddPrime r := by
    refine ⟨hr, ?_⟩
    rcases hr.eq_two_or_odd with htwo | ho
    · rw [htwo] at hprod
      unfold ThreeCaseSieve.C at hprod
      omega
    · exact ho
  have hlarge : cubeRoot (N-3) < r := by
    by_contra! hle
    apply hl r hodd ((le_cubeRoot_iff _ _).mp hle)
    apply (forbidden_iff hodd).mpr
    refine ⟨?_,⟨s,hprod⟩⟩
    rw [hprod, pow_two]
    exact Nat.mul_le_mul_left r hrs
  exact ⟨hlarge, lt_of_lt_of_le hlarge hrs⟩

theorem three_large_factors_impossible {m z r s t : ℕ} (hm : 0 < m)
    (hb : m < (z+1)^3) (hr : z < r) (hs : z < s) (ht : z < t)
    (hd : r*s*t ∣ m) : False := by
  have h1 : (z+1)*(z+1) ≤ r*s :=
    Nat.mul_le_mul (by omega) (by omega)
  have h2 : (z+1)*(z+1)*(z+1) ≤ r*s*t :=
    Nat.mul_le_mul h1 (by omega)
  have h3 := Nat.le_of_dvd hm hd
  rw [show (z+1)^3 = (z+1)*(z+1)*(z+1) by ring] at hb
  omega

theorem modular_necessary {N r s t u : ℕ} (h : r*s+t*u=N) :
    (r*s) % t = N % t := by
  rw [← h, Nat.add_mod, Nat.mul_mod t u t]
  simp


theorem late_factors_large {N a r s : ℕ} (hr : Nat.Prime r) (hs : Nat.Prime s)
    (hprod : C a = r*s) (hl : LateEndpoint N a) :
    cubeRoot (N-3) < r ∧ cubeRoot (N-3) < s := by
  by_cases h : r ≤ s
  · exact ordered_late_factors_large hr h hprod hl
  · have hh := ordered_late_factors_large hs (by omega : s ≤ r)
      (by simpa [Nat.mul_comm] using hprod) hl
    exact ⟨hh.2,hh.1⟩

theorem shared_prime_unique {r s t v : ℕ} (hr : Nat.Prime r)
    (hs : Nat.Prime s) (ht : Nat.Prime t) (hv : Nat.Prime v)
    (hne : s ≠ t) (hx : v ∣ r*s) (hy : v ∣ r*t) : v = r := by
  rcases hv.dvd_mul.mp hx with h | h
  · exact (Nat.dvd_prime_two_le hr hv.two_le).mp h
  · have hvs := (Nat.dvd_prime_two_le hs hv.two_le).mp h
    rcases hv.dvd_mul.mp hy with h' | h'
    · exact (Nat.dvd_prime_two_le hr hv.two_le).mp h'
    · have hvt := (Nat.dvd_prime_two_le ht hv.two_le).mp h'
      exact False.elim (hne (hvs.symm.trans hvt))

theorem shared_midpoint_divisor {N r s t : ℕ} (hr : OddPrime r)
    (he : N % 2 = 0) (h : r*s+r*t=N) : r ∣ N/2 := by
  have hd := shared_sum_divisor h
  have hh : N = 2*(N/2) := by omega
  rw [hh] at hd
  rcases hr.1.dvd_mul.mp hd with htwo | hmid
  · have hle := Nat.le_of_dvd (by decide : 0 < 2) htwo
    have h3 := oddPrime_three_le hr
    omega
  · exact hmid

theorem late_shared_parametrization {N a : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (ha : a ∈ LateClass N false false) :
    Shared (C a) (C (S N-a)) ↔
      ∃ r s t : ℕ, Nat.Prime r ∧ Nat.Prime s ∧ Nat.Prime t ∧
        cubeRoot (N-3) < r ∧ cubeRoot (N-3) < s ∧ cubeRoot (N-3) < t ∧
        s < t ∧ C a = r*s ∧ C (S N-a) = r*t := by
  classical
  simp only [LateClass, Finset.mem_filter, Bool.false_eq_true, ite_false] at ha
  obtain ⟨⟨hl,hp⟩,hq⟩ := ha
  have hsem := late_class_semantics hN he hl
  have hc := (mem_late N a).mp hl
  have hg := reflected_geometry hN he hc.1
  constructor
  · intro hs
    obtain ⟨r,s,t,hr,hs',ht,hx,hy⟩ :=
      (shared_factorization (hsem.1.mp hp) (hsem.2.mp hq)).mp hs
    have hL := late_factors_large hr hs' hx hc.2.1
    have hR := late_factors_large hr ht hy hc.2.2
    have hst : s < t := by
      by_contra! hle
      have hmul := Nat.mul_le_mul_left r hle
      omega
    exact ⟨r,s,t,hr,hs',ht,hL.1,hL.2,hR.2,hst,hx,hy⟩
  · rintro ⟨r,s,t,hr,_,_,_,_,_,_,hx,hy⟩
    exact ⟨r,hr,⟨s,hx⟩,⟨t,hy⟩⟩

theorem three_large_prime_divisors_impossible {m z r s t : ℕ} (hm : 0 < m)
    (hb : m < (z+1)^3) (hr : Nat.Prime r) (hs : Nat.Prime s) (ht : Nat.Prime t)
    (hrs : r ≠ s) (htr : t ≠ r) (hts : t ≠ s)
    (hrz : z < r) (hsz : z < s) (htz : z < t)
    (hdr : r ∣ m) (hds : s ∣ m) (hdt : t ∣ m) : False := by
  obtain ⟨k,hk⟩ := Nat.Prime.dvd_mul_of_dvd_ne hrs hr hs hdr hds
  rw [hk] at hdt
  rcases ht.dvd_mul.mp hdt with h | h
  · rcases ht.dvd_mul.mp h with h' | h'
    · exact htr ((Nat.dvd_prime_two_le hr ht.two_le).mp h')
    · exact hts ((Nat.dvd_prime_two_le hs ht.two_le).mp h')
  · obtain ⟨j,hj⟩ := h
    apply three_large_factors_impossible hm hb hrz hsz htz
    refine ⟨j,?_⟩
    rw [hk,hj]
    ring

#print axioms refined_partition
#print axioms refined_disjoint
#print axioms refined_card
#print axioms improved_balance
#print axioms refined_recovery
#print axioms refined_positive_iff
#print axioms refined_bad_subset
#print axioms refined_sufficient
#print axioms coverage_iff_resolve_refined
#print axioms shared_iff_not_coprime
#print axioms semiprime_factor_of_dvd
#print axioms shared_factorization
#print axioms shared_sum_divisor
#print axioms ordered_late_factors_large
#print axioms three_large_factors_impossible
#print axioms modular_necessary
#print axioms late_factors_large
#print axioms shared_prime_unique
#print axioms shared_midpoint_divisor
#print axioms late_shared_parametrization
#print axioms three_large_prime_divisors_impossible

end ThreeCaseRefinedBalance
