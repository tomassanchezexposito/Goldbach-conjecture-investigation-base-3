import ThreeCaseRefinedBalance

/-! Stages 99–101: finite counting and modular completeness.
All statements concern genuine primes; no existence bound for PP is assumed. -/
namespace ThreeCaseFactorCounting
open ThreeCaseSieve ThreeCaseIntersections ThreeCaseRefinedBalance

def Z (N : ℕ) : ℕ := cubeRoot (N-3)
def SharedOK (N : ℕ) (v : ℕ × ℕ × ℕ) : Prop :=
  OddPrime v.1 ∧ OddPrime v.2.1 ∧ OddPrime v.2.2 ∧
  Z N < v.1 ∧ Z N < v.2.1 ∧ Z N < v.2.2 ∧
  v.2.1 < v.2.2 ∧ v.1*v.2.1+v.1*v.2.2=N

noncomputable def SharedTriples (N : ℕ) : Finset (ℕ × ℕ × ℕ) := by
  classical
  exact ((Finset.range (N+1)).product ((Finset.range (N+1)).product (Finset.range (N+1)))).filter (SharedOK N)

noncomputable def SharedSet (N : ℕ) : Finset ℕ := by
  classical
  exact (LateClass N false false).filter (fun a => Shared (C a) (C (S N-a)))

noncomputable def SquareSet (N : ℕ) : Finset ℕ := by
  classical
  exact (LateClass N false false).filter (fun a => PrimeSquare (C a) ∨ PrimeSquare (C (S N-a)))

theorem mem_shared_triples (N : ℕ) (v : ℕ × ℕ × ℕ) :
    v ∈ SharedTriples N ↔ SharedOK N v := by
  classical
  rcases v with ⟨r,s,t⟩
  simp only [SharedTriples, Finset.mem_filter, Finset.mem_product, Finset.mem_range]
  constructor
  · exact And.right
  · intro h
    obtain ⟨hr,hs,ht,_,_,_,_,he⟩ := h
    have hr2 := hr.1.two_le
    have hs2 := hs.1.two_le
    have ht2 := ht.1.two_le
    exact ⟨⟨by nlinarith,by nlinarith,by nlinarith⟩,h⟩

theorem odd_factors {a r s : ℕ} (hr : Nat.Prime r) (hs : Nat.Prime s)
    (h : C a = r*s) : OddPrime r ∧ OddPrime s := by
  constructor
  · refine ⟨hr,?_⟩
    rcases hr.eq_two_or_odd with h2 | ho
    · rw [h2] at h
      unfold C at h
      omega
    · exact ho
  · refine ⟨hs,?_⟩
    rcases hs.eq_two_or_odd with h2 | ho
    · rw [h2] at h
      unfold C at h
      omega
    · exact ho

theorem large_product_late {N a r s : ℕ} (hr : Nat.Prime r) (hs : Nat.Prime s)
    (hrz : Z N < r) (hsz : Z N < s) (h : C a = r*s) : LateEndpoint N a := by
  intro v hv hcut hf
  have hd := ((forbidden_iff hv).mp hf).2
  rw [h] at hd
  have hle : v ≤ Z N := (le_cubeRoot_iff _ _).mpr hcut
  rcases hv.1.dvd_mul.mp hd with hd | hd
  · have he := (Nat.dvd_prime_two_le hr hv.1.two_le).mp hd
    omega
  · have he := (Nat.dvd_prime_two_le hs hv.1.two_le).mp hd
    omega

theorem odd_pair_coordinate {N x y : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (hx : 3 ≤ x) (hy : 3 ≤ y) (hxo : x % 2 = 1) (hyo : y % 2 = 1)
    (hlt : x < y) (hsum : x+y=N) :
    Candidate N ((x-3)/2) ∧ C ((x-3)/2)=x ∧ C (S N-(x-3)/2)=y := by
  unfold Candidate C S
  omega

theorem late_ss_of_products {N a r s t u : ℕ} (hr : Nat.Prime r) (hs : Nat.Prime s)
    (ht : Nat.Prime t) (hu : Nat.Prime u)
    (hrz : Z N < r) (hsz : Z N < s) (htz : Z N < t) (huz : Z N < u)
    (hc : Candidate N a) (hx : C a=r*s) (hy : C (S N-a)=t*u) :
    a ∈ LateClass N false false := by
  classical
  have hl : a ∈ Late N := (mem_late N a).mpr
    ⟨hc,large_product_late hr hs hrz hsz hx,large_product_late ht hu htz huz hy⟩
  have hnp : ¬ Nat.Prime (C a) := fun hp => prime_not_semiprime hp ⟨r,s,hr,hs,hx⟩
  have hnq : ¬ Nat.Prime (C (S N-a)) := fun hp => prime_not_semiprime hp ⟨t,u,ht,hu,hy⟩
  simp [LateClass,hl,hnp,hnq]

def tripleCoord (v : ℕ × ℕ × ℕ) : ℕ := (v.1*v.2.1-3)/2

theorem triple_coordinate {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    {v : ℕ × ℕ × ℕ} (hv : SharedOK N v) :
    Candidate N (tripleCoord v) ∧ C (tripleCoord v)=v.1*v.2.1 ∧
      C (S N-tripleCoord v)=v.1*v.2.2 := by
  rcases v with ⟨r,s,t⟩
  obtain ⟨hr,hs,ht,_,_,_,hst,hsum⟩ := hv
  have hr3 := oddPrime_three_le hr
  have hs3 := oddPrime_three_le hs
  have ht3 := oddPrime_three_le ht
  have hxo : (r*s)%2=1 := by simp [Nat.mul_mod,hr.2,hs.2]
  have hyo : (r*t)%2=1 := by simp [Nat.mul_mod,hr.2,ht.2]
  exact odd_pair_coordinate hN he (by nlinarith) (by nlinarith) hxo hyo
    (Nat.mul_lt_mul_of_pos_left hst (by omega)) hsum

theorem triple_maps_shared {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    {v : ℕ × ℕ × ℕ} (hv : v ∈ SharedTriples N) : tripleCoord v ∈ SharedSet N := by
  classical
  have hok := (mem_shared_triples N v).mp hv
  have hc := triple_coordinate hN he hok
  obtain ⟨hr,hs,ht,hrz,hsz,htz,_,_⟩ := hok
  unfold SharedSet
  exact Finset.mem_filter.mpr
    ⟨late_ss_of_products hr.1 hs.1 hr.1 ht.1 hrz hsz hrz htz hc.1 hc.2.1 hc.2.2,
     ⟨v.1,hr.1,⟨v.2.1,hc.2.1⟩,⟨v.2.2,hc.2.2⟩⟩⟩

theorem triple_injective {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    {v w : ℕ × ℕ × ℕ} (hv : SharedOK N v) (hw : SharedOK N w)
    (h : tripleCoord v=tripleCoord w) : v=w := by
  have hc := triple_coordinate hN he hv
  have hd := triple_coordinate hN he hw
  have hx : v.1*v.2.1=w.1*w.2.1 := by rw [← hc.2.1,← hd.2.1,h]
  have hy : v.1*v.2.2=w.1*w.2.2 := by rw [← hc.2.2,← hd.2.2,h]
  obtain ⟨hr,hs,ht,_,_,_,hst,_⟩ := hv
  obtain ⟨hr',_,_,_,_,_,_,_⟩ := hw
  have hrr : w.1=v.1 := shared_prime_unique hr.1 hs.1 ht.1 hr'.1 (ne_of_lt hst)
    ⟨w.2.1,hx⟩ ⟨w.2.2,hy⟩
  rw [hrr] at hx hy
  have hss : v.2.1=w.2.1 := Nat.eq_of_mul_eq_mul_left hr.1.pos hx
  have htt : v.2.2=w.2.2 := Nat.eq_of_mul_eq_mul_left hr.1.pos hy
  exact Prod.ext hrr.symm (Prod.ext hss htt)

theorem triple_surjective {N a : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (ha : a ∈ SharedSet N) : ∃ v ∈ SharedTriples N, tripleCoord v=a := by
  classical
  obtain ⟨hl,hh⟩ := Finset.mem_filter.mp ha
  obtain ⟨r,s,t,hr,hs,ht,hrz,hsz,htz,hst,hx,hy⟩ :=
    (late_shared_parametrization hN he hl).mp hh
  have hlo : a ∈ Late N := by
    simp only [LateClass,Finset.mem_filter,Bool.false_eq_true,ite_false] at hl
    exact hl.1.1
  have hg := reflected_geometry hN he ((mem_late N a).mp hlo).1
  have ho := odd_factors hr hs hx
  have ho' := odd_factors hr ht hy
  refine ⟨(r,s,t),(mem_shared_triples N _).mpr
    ⟨ho.1,ho.2,ho'.2,hrz,hsz,htz,hst,by omega⟩,?_⟩
  unfold tripleCoord C at *
  omega

theorem shared_count_exact {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    (SharedTriples N).card = (SharedSet N).card := by
  classical
  apply Finset.card_nbij tripleCoord
  · intro v hv
    exact triple_maps_shared hN he hv
  · intro v hv w hw h
    exact triple_injective hN he ((mem_shared_triples N v).mp hv) ((mem_shared_triples N w).mp hw) h
  · intro a ha
    exact triple_surjective hN he ha

noncomputable def LargeDivs (N : ℕ) : Finset ℕ := by
  classical
  exact (Finset.range (N/2+1)).filter (fun r => OddPrime r ∧ Z N < r ∧ r ∣ N/2)

theorem large_divisors_card {N : ℕ} (hN : 8 ≤ N) : (LargeDivs N).card ≤ 2 := by
  classical
  by_contra! h
  obtain ⟨r,s,t,hr,hs,ht,hrs,hrt,hst⟩ := Finset.two_lt_card_iff.mp h
  simp only [LargeDivs,Finset.mem_filter,Finset.mem_range] at hr hs ht
  have hb : N/2 < (Z N+1)^3 := by
    have h := (cubeRoot_bounds (N-3)).2
    unfold Z
    omega
  exact three_large_prime_divisors_impossible (by omega) hb
    hr.2.1.1 hs.2.1.1 ht.2.1.1 hrs hrt.symm hst.symm
    hr.2.2.1 hs.2.2.1 ht.2.2.1 hr.2.2.2 hs.2.2.2 ht.2.2.2

theorem triple_index_bound {N : ℕ} {v : ℕ × ℕ × ℕ} (hv : SharedOK N v) :
    v.2.1/2 < N/(4*(Z N+1)) := by
  rcases v with ⟨r,s,t⟩
  obtain ⟨_,hs,ht,hrz,_,_,hst,hsum⟩ := hv
  have hsodd := hs.2
  have htodd := ht.2
  have hst' : 4*(s/2+1) ≤ s+t := by omega
  have hmul := Nat.mul_le_mul (show Z N+1 ≤ r by omega) hst'
  have hmul' : (s/2+1)*(4*(Z N+1)) ≤ N := by
    calc
      _ = (Z N+1)*(4*(s/2+1)) := by ring
      _ ≤ r*(s+t) := hmul
      _ = N := by rw [Nat.mul_add,hsum]
  have hd := (Nat.le_div_iff_mul_le (by positivity : 0 < 4*(Z N+1))).mpr hmul'
  omega

theorem shared_card_bound {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    (SharedSet N).card ≤ 2*(N/(4*(Z N+1))) := by
  classical
  rw [← shared_count_exact hN he]
  calc
    _ ≤ ((LargeDivs N).product (Finset.range (N/(4*(Z N+1))))).card := by
      apply Finset.card_le_card_of_injOn (fun v => (v.1,v.2.1/2))
      · intro v hv
        have hok := (mem_shared_triples N v).mp hv
        obtain ⟨hr,_,_,hrz,_,_,_,hsum⟩ := hok
        have hd := shared_midpoint_divisor hr he hsum
        have hle := Nat.le_of_dvd (by omega : 0 < N/2) hd
        exact Finset.mem_product.mpr ⟨Finset.mem_filter.mpr
          ⟨Finset.mem_range.mpr (by omega),hr,hrz,hd⟩,
          Finset.mem_range.mpr (triple_index_bound hok)⟩
      · intro v hv w hw h
        have hv' := (mem_shared_triples N v).mp hv
        have hw' := (mem_shared_triples N w).mp hw
        have hr : v.1=w.1 := congrArg Prod.fst h
        have hi : v.2.1/2=w.2.1/2 := congrArg Prod.snd h
        have hso := hv'.2.1.2
        have hso' := hw'.2.1.2
        have hs : v.2.1=w.2.1 := by omega
        have hx := hv'.2.2.2.2.2.2.2
        have hy := hw'.2.2.2.2.2.2.2
        rw [← hr,← hs] at hy
        have ht : v.1*v.2.2=v.1*w.2.2 := by omega
        exact Prod.ext hr (Prod.ext hs (Nat.eq_of_mul_eq_mul_left hv'.1.1.pos ht))
    _ ≤ _ := by
      rw [Finset.card_product,Finset.card_range]
      exact Nat.mul_le_mul_right _ (large_divisors_card hN)

theorem square_card_bound {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    (SquareSet N).card ≤ Nat.primeCounting (Nat.sqrt (N-3)) := by
  classical
  rw [← Nat.primesLE_card_eq_primeCounting]
  apply Finset.card_le_card_of_surjOn (fun r : ℕ => (min (r*r) (N-r*r)-3)/2)
  intro a ha
  obtain ⟨hl,hs⟩ := Finset.mem_filter.mp ha
  simp only [LateClass,Finset.mem_filter,Bool.false_eq_true,ite_false] at hl
  have hg := reflected_geometry hN he ((mem_late N a).mp hl.1.1).1
  rcases hs with ⟨r,hr,hx⟩ | ⟨r,hr,hy⟩
  · refine ⟨r,Nat.mem_primesLE.mpr ⟨Nat.le_sqrt.mpr (by omega),hr⟩,?_⟩
    have hmin : min (r*r) (N-r*r)=C a := by
      rw [← hx]
      exact min_eq_left (by omega)
    rw [hmin]
    unfold C
    omega
  · refine ⟨r,Nat.mem_primesLE.mpr ⟨Nat.le_sqrt.mpr (by omega),hr⟩,?_⟩
    have hmin : min (r*r) (N-r*r)=C a := by
      rw [← hy]
      have h : N-C (S N-a)=C a := by omega
      rw [h,min_eq_right (by omega)]
    rw [hmin]
    unfold C
    omega

theorem defect_union (N : ℕ) : Defects N = SharedSet N ∪ SquareSet N := by
  classical
  ext a
  simp only [Defects,SharedSet,SquareSet,Defective,Finset.mem_filter,Finset.mem_union]
  tauto

theorem defect_card_bound {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    D N ≤ 2*(N/(4*(Z N+1))) + Nat.primeCounting (Nat.sqrt (N-3)) := by
  unfold D
  rw [defect_union]
  exact (Finset.card_union_le _ _).trans (Nat.add_le_add (shared_card_bound hN he) (square_card_bound hN he))

theorem modular_sufficient {N r s t : ℕ} (ht : 0 < t) (h : r*s ≤ N)
    (hm : (r*s)%t=N%t) : r*s+t*((N-r*s)/t)=N := by
  have hx := Nat.mod_add_div (r*s) t
  have hn := Nat.mod_add_div N t
  have hdiv : (r*s)/t ≤ N/t := Nat.div_le_div_right h
  have hd : N-r*s=t*(N/t-(r*s)/t) := by
    rw [Nat.mul_sub]
    omega
  have hdd : t ∣ N-r*s := ⟨_,hd⟩
  have hh := Nat.mul_div_cancel' hdd
  omega

theorem factor_order_unique {r s t u : ℕ} (hr : Nat.Prime r) (hs : Nat.Prime s)
    (ht : Nat.Prime t) (hu : Nat.Prime u) (h1 : r ≤ s) (h2 : t ≤ u)
    (h : r*s=t*u) : r=t ∧ s=u := by
  have hd : r ∣ t*u := ⟨s,h.symm⟩
  rcases hr.dvd_mul.mp hd with hd | hd
  · have he := (Nat.dvd_prime_two_le ht hr.two_le).mp hd
    subst t
    exact ⟨rfl,Nat.eq_of_mul_eq_mul_left hr.pos h⟩
  · have he := (Nat.dvd_prime_two_le hu hr.two_le).mp hd
    subst u
    have hh : r*s=r*t := by rw [h,Nat.mul_comm t r]
    have hst := Nat.eq_of_mul_eq_mul_left hr.pos hh
    omega

theorem coprime_four_factors {r s t u : ℕ} (hr : Nat.Prime r) (hs : Nat.Prime s)
    (ht : Nat.Prime t) (hu : Nat.Prime u) :
    ¬ Shared (r*s) (t*u) ↔ r≠t ∧ r≠u ∧ s≠t ∧ s≠u := by
  constructor
  · intro h
    refine ⟨?_,?_,?_,?_⟩
    · intro he; subst t; exact h ⟨r,hr,dvd_mul_right _ _,dvd_mul_right _ _⟩
    · intro he; subst u; exact h ⟨r,hr,dvd_mul_right _ _,dvd_mul_left _ _⟩
    · intro he; subst t; exact h ⟨s,hs,dvd_mul_left _ _,dvd_mul_right _ _⟩
    · intro he; subst u; exact h ⟨s,hs,dvd_mul_left _ _,dvd_mul_left _ _⟩
  · rintro ⟨h1,h2,h3,h4⟩ ⟨v,hv,hx,hy⟩
    rcases hv.dvd_mul.mp hx with hx | hx <;> rcases hv.dvd_mul.mp hy with hy | hy
    · exact h1 (((Nat.dvd_prime_two_le hr hv.two_le).mp hx).symm.trans ((Nat.dvd_prime_two_le ht hv.two_le).mp hy))
    · exact h2 (((Nat.dvd_prime_two_le hr hv.two_le).mp hx).symm.trans ((Nat.dvd_prime_two_le hu hv.two_le).mp hy))
    · exact h3 (((Nat.dvd_prime_two_le hs hv.two_le).mp hx).symm.trans ((Nat.dvd_prime_two_le ht hv.two_le).mp hy))
    · exact h4 (((Nat.dvd_prime_two_le hs hv.two_le).mp hx).symm.trans ((Nat.dvd_prime_two_le hu hv.two_le).mp hy))

theorem square_iff_equal_factors {r s : ℕ} (hr : Nat.Prime r) (hs : Nat.Prime s) :
    PrimeSquare (r*s) ↔ r=s := by
  constructor
  · rintro ⟨v,hv,h⟩
    have hd : r ∣ v*v := ⟨s,h.symm⟩
    have he := (Nat.dvd_prime_two_le hv hr.two_le).mp
      ((hr.dvd_mul.mp hd).elim id id)
    subst v
    exact (Nat.eq_of_mul_eq_mul_left hr.pos h).symm
  · intro h
    subst s
    exact ⟨r,hr,rfl⟩

#print axioms mem_shared_triples
#print axioms odd_factors
#print axioms large_product_late
#print axioms odd_pair_coordinate
#print axioms late_ss_of_products
#print axioms triple_coordinate
#print axioms triple_maps_shared
#print axioms triple_injective
#print axioms triple_surjective
#print axioms shared_count_exact
#print axioms large_divisors_card
#print axioms triple_index_bound
#print axioms shared_card_bound
#print axioms square_card_bound
#print axioms defect_union
#print axioms defect_card_bound
#print axioms modular_sufficient
#print axioms factor_order_unique
#print axioms coprime_four_factors
#print axioms square_iff_equal_factors
end ThreeCaseFactorCounting
