import ThreeCaseBalanceCoverage

/-! Stages 91–92: remove common-factor pairs without losing prime pairs.
Stage 93 is the scoped stopping analysis in the accompanying report. -/
namespace ThreeCaseCoprimeBalance
open ThreeCaseSieve ThreeCaseIntersections ThreeCaseSignedBalance

theorem shared_prime_divides_target {N p q r : ℕ}
    (hs : p + q = N) (hp : r ∣ p) (hq : r ∣ q) : r ∣ N := by
  rw [← hs]
  exact dvd_add hp hq

theorem semiprime_prime_divisor {n r : ℕ} (hn : Semiprime n)
    (hr : Nat.Prime r) (hd : r ∣ n) :
    ∃ t, Nat.Prime t ∧ n = r * t := by
  obtain ⟨p,q,hp,hq,he⟩ := hn
  rw [he] at hd
  rcases hr.dvd_mul.mp hd with h | h
  · have e := (hp.eq_one_or_self_of_dvd r h).resolve_left hr.ne_one
    exact ⟨q,hq,by rw [he,e]⟩
  · have e := (hq.eq_one_or_self_of_dvd r h).resolve_left hr.ne_one
    exact ⟨p,hp,by rw [he,e,mul_comm]⟩

theorem late_composite_divisor_large {N a r : ℕ}
    (ha : LateEndpoint N a) (hc : ¬ Nat.Prime (C a))
    (hr : Nat.Prime r) (hd : r ∣ C a) : cubeRoot (N-3) < r := by
  let t := (C a).minFac
  have hn : 3 ≤ C a := by unfold C; omega
  have ht : Nat.Prime t := Nat.minFac_prime (by omega)
  have htd : t ∣ C a := Nat.minFac_dvd _
  have htr : t ≤ r := Nat.minFac_le_of_dvd hr.two_le hd
  have hts : t^2 ≤ C a := Nat.minFac_sq_le_self (by omega) hc
  have hodd : OddPrime t := by
    refine ⟨ht, ?_⟩
    rcases ht.eq_two_or_odd with h2 | ho
    · have hm := Nat.mod_eq_zero_of_dvd htd
      rw [h2] at hm
      simp [C, Nat.add_mod] at hm
    · exact ho
  by_contra! h
  have htcut : t ≤ cubeRoot (N-3) := le_trans htr h
  exact ha t hodd ((le_cubeRoot_iff _ _).mp htcut)
    ((forbidden_iff hodd).mpr ⟨hts,htd⟩)

theorem shared_late_factor_large {N a r : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (ha : a ∈ Late N) (hr : Nat.Prime r)
    (hp : r ∣ C a) (hq : r ∣ C (S N-a)) :
    r ∣ N ∧ cubeRoot (N-3) < r := by
  have hh := (mem_late N a).mp ha
  have hg := reflected_geometry hN he hh.1
  refine ⟨shared_prime_divides_target hg.1 hp hq, ?_⟩
  have hc : ¬ Nat.Prime (C (S N-a)) := by
    intro hprime
    have e := (hprime.eq_one_or_self_of_dvd r hq).resolve_left hr.ne_one
    have hle := Nat.le_of_dvd (show 0 < C a by unfold C; omega) hp
    omega
  exact late_composite_divisor_large hh.2.2 hc hr hq

theorem shared_semiprime_factorization {N p q r : ℕ}
    (hp : Semiprime p) (hq : Semiprime q) (hr : Nat.Prime r)
    (hdp : r ∣ p) (hdq : r ∣ q) (hlt : p < q) (hs : p + q = N) :
    ∃ u v, Nat.Prime u ∧ Nat.Prime v ∧ u < v ∧
      p = r*u ∧ q = r*v ∧ N = r*(u+v) := by
  obtain ⟨u,hu,hpu⟩ := semiprime_prime_divisor hp hr hdp
  obtain ⟨v,hv,hqv⟩ := semiprime_prime_divisor hq hr hdq
  have huv : u < v := by
    by_contra! h
    have hh := Nat.mul_le_mul_left r h
    omega
  refine ⟨u,v,hu,hv,huv,hpu,hqv,?_⟩
  calc
    N = p+q := hs.symm
    _ = r*(u+v) := by rw [hpu,hqv]; ring

theorem pp_coprime_filter {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    (LateClass N true true).filter (fun a => Nat.Coprime (C a) (C (S N-a))) =
      LateClass N true true := by
  classical
  ext a
  rw [Finset.mem_filter]
  constructor
  · exact And.left
  · intro h
    refine ⟨h,?_⟩
    simp only [LateClass, Finset.mem_filter, ite_true] at h
    have hg := reflected_geometry hN he ((mem_late N a).mp h.1.1).1
    exact (Nat.coprime_primes h.1.2 h.2).mpr (ne_of_lt hg.2.1)

noncomputable def CoprimeSS (N : ℕ) : ℕ :=
  ((LateClass N false false).filter (fun a => Nat.Coprime (C a) (C (S N-a)))).card

noncomputable def SharedSS (N : ℕ) : ℕ :=
  ((LateClass N false false).filter (fun a => ¬ Nat.Coprime (C a) (C (S N-a)))).card

noncomputable def CoprimeDelta (N : ℕ) : ℤ := (PP N : ℤ) - (CoprimeSS N : ℤ)

theorem ss_split (N : ℕ) : CoprimeSS N + SharedSS N = SS N := by
  classical
  exact Finset.card_filter_add_card_filter_not
    (s := LateClass N false false) (fun a => Nat.Coprime (C a) (C (S N-a)))

theorem coprime_balance_gain (N : ℕ) :
    CoprimeDelta N = Delta N + (SharedSS N : ℤ) := by
  have h := ss_split N
  unfold CoprimeDelta Delta
  omega

theorem coprime_balance_improves (N : ℕ) : Delta N ≤ CoprimeDelta N := by
  rw [coprime_balance_gain]
  omega

theorem coprime_balance_sufficient {N : ℕ} (h : ThreeCaseCoverage.Residual N)
    (hd : 0 < CoprimeDelta N) : ThreeCaseCoverage.Covered N := by
  apply (ThreeCaseBalanceCoverage.residual_positive_iff N h).mpr
  have hp := pp_eq_R (residual_ge_eight h) h.1.2
  unfold CoprimeDelta at hd
  omega

#print axioms shared_prime_divides_target
#print axioms semiprime_prime_divisor
#print axioms late_composite_divisor_large
#print axioms shared_late_factor_large
#print axioms shared_semiprime_factorization
#print axioms pp_coprime_filter
#print axioms ss_split
#print axioms coprime_balance_gain
#print axioms coprime_balance_improves
#print axioms coprime_balance_sufficient

end ThreeCaseCoprimeBalance
