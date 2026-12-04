import ThreeCaseSieve

/-! Stage 79. Exact finite structural statements, with no existence premise.
The report distinguishes proved Lean statements from paper-only formulas.
-/
namespace ThreeCaseIntersections
open ThreeCaseSieve
open scoped BigOperators

def anchor (r : ℕ) : ℕ := (r ^ 2 - 3) / 2

theorem candidate_interval (N a : ℕ) :
    Candidate N a ↔ a < (S N + 1) / 2 := by
  unfold Candidate
  omega

theorem progression_congruence (r a : ℕ) :
    Forbidden r a ↔ anchor r ≤ a ∧ Nat.ModEq r a (anchor r) := by
  constructor
  · rintro ⟨k, rfl⟩
    exact ⟨by dsimp [anchor]; omega, by simp [anchor, Nat.ModEq, Nat.add_mod]⟩
  · rintro ⟨hle, hm⟩
    obtain ⟨k, hk⟩ := (Nat.modEq_iff_exists_eq_add hle).mp hm.symm
    exact ⟨k, by simpa [anchor, Nat.mul_comm] using hk⟩

noncomputable def Direct (N r : ℕ) : Finset ℕ := by
  classical
  exact (I N).filter (Forbidden r)
noncomputable def Reflected (N r : ℕ) : Finset ℕ := by
  classical
  exact (I N).filter (fun a => Forbidden r (S N - a))

theorem direct_direct (N r t a : ℕ) :
    a ∈ Direct N r ∩ Direct N t ↔
    a < (S N + 1) / 2 ∧ max (anchor r) (anchor t) ≤ a ∧
    Nat.ModEq r a (anchor r) ∧ Nat.ModEq t a (anchor t) := by
  classical
  simp only [Direct, Finset.mem_inter, Finset.mem_filter, mem_I,
    candidate_interval, progression_congruence, max_le_iff]
  tauto

theorem reflected_congruence {N r a : ℕ} (ha : Candidate N a) :
    Forbidden r (S N - a) ↔ anchor r ≤ S N ∧ a ≤ S N - anchor r ∧
      Nat.ModEq r a (S N - anchor r) := by
  have has : a ≤ S N := by unfold Candidate at ha; omega
  rw [progression_congruence]
  constructor
  · rintro ⟨hu, hm⟩
    have hus : anchor r ≤ S N := by omega
    refine ⟨hus, by omega, ?_⟩
    have hh := Nat.ModEq.sub_left (by omega : S N - a ≤ S N) hus hm
    simpa [Nat.sub_sub_self has] using hh
  · rintro ⟨hus, hau, hm⟩
    refine ⟨by omega, ?_⟩
    have hh := Nat.ModEq.sub_left has (by omega : S N - anchor r ≤ S N) hm
    simpa [Nat.sub_sub_self hus] using hh

theorem reflected_reflected (N r t a : ℕ) :
    a ∈ Reflected N r ∩ Reflected N t ↔
    Candidate N a ∧ anchor r ≤ S N ∧ anchor t ≤ S N ∧
    a ≤ min (S N - anchor r) (S N - anchor t) ∧
    Nat.ModEq r a (S N - anchor r) ∧ Nat.ModEq t a (S N - anchor t) := by
  classical
  simp only [Reflected, Finset.mem_inter, Finset.mem_filter, mem_I]
  constructor
  · rintro ⟨⟨ha, hr⟩, ⟨_, ht⟩⟩
    obtain ⟨hr1, hr2, hr3⟩ := (reflected_congruence ha).mp hr
    obtain ⟨ht1, ht2, ht3⟩ := (reflected_congruence ha).mp ht
    exact ⟨ha, hr1, ht1, le_min hr2 ht2, hr3, ht3⟩
  · rintro ⟨ha, hr1, ht1, hab, hr3, ht3⟩
    exact ⟨⟨ha, (reflected_congruence ha).mpr ⟨hr1, (le_min_iff.mp hab).1, hr3⟩⟩,
      ⟨ha, (reflected_congruence ha).mpr ⟨ht1, (le_min_iff.mp hab).2, ht3⟩⟩⟩

theorem direct_reflected (N r t a : ℕ) :
    a ∈ Direct N r ∩ Reflected N t ↔
    Candidate N a ∧ anchor t ≤ S N ∧ anchor r ≤ a ∧ a ≤ S N - anchor t ∧
    Nat.ModEq r a (anchor r) ∧ Nat.ModEq t a (S N - anchor t) := by
  classical
  simp only [Direct, Reflected, Finset.mem_inter, Finset.mem_filter, mem_I]
  constructor
  · rintro ⟨⟨ha, hr⟩, ⟨_, ht⟩⟩
    obtain ⟨hr1, hr2⟩ := (progression_congruence r a).mp hr
    obtain ⟨ht1, ht2, ht3⟩ := (reflected_congruence ha).mp ht
    exact ⟨ha, ht1, hr1, ht2, hr2, ht3⟩
  · rintro ⟨ha, ht1, hr1, ht2, hr2, ht3⟩
    exact ⟨⟨ha, (progression_congruence r a).mpr ⟨hr1, hr2⟩⟩,
      ⟨ha, (reflected_congruence ha).mpr ⟨ht1, ht2, ht3⟩⟩⟩

-- CRT is an exact equivalence, including empty finite intervals.
theorem crt_congruences {r t a b x : ℕ} (hc : r.Coprime t) :
    (Nat.ModEq r x a ∧ Nat.ModEq t x b) ↔
    Nat.ModEq (r*t) x (Nat.chineseRemainder hc a b).val := by
  constructor
  · exact fun h => Nat.chineseRemainder_modEq_unique hc h.1 h.2
  · intro h
    exact ⟨(h.of_dvd (dvd_mul_right r t)).trans (Nat.chineseRemainder hc a b).prop.1,
      (h.of_dvd (dvd_mul_left t r)).trans (Nat.chineseRemainder hc a b).prop.2⟩

-- A finite residue interval is represented by its progression parameter.
def residueInterval (L U c m : ℕ) : Finset ℕ :=
  (Finset.Ico L U).filter (fun a => a % m = c)

def progressionCount (L U c m : ℕ) : ℕ :=
  ((U + m - 1 - c) / m) - ((L + m - 1 - c) / m)

theorem parameter_lt_count {U c m k : ℕ} (hm : 0 < m) (hc : c < m) :
    k < (U + m - 1 - c) / m ↔ c + m*k < U := by
  rw [← Nat.succ_le_iff, Nat.le_div_iff_mul_le hm]
  simp only [Nat.succ_mul]
  rw [Nat.mul_comm k m]
  omega

theorem residue_interval_card {L U c m : ℕ} (hm : 0 < m) (hc : c < m) :
    (residueInterval L U c m).card = progressionCount L U c m := by
  classical
  unfold progressionCount
  rw [← Nat.card_Ico]
  symm
  apply Finset.card_bij (fun k _ => c + m*k)
  · intro k hk
    simp only [Finset.mem_Ico] at hk
    have hl := (parameter_lt_count (U := L) hm hc (k := k)).not
    have hu := parameter_lt_count (U := U) hm hc (k := k)
    simp only [residueInterval, Finset.mem_filter, Finset.mem_Ico]
    refine ⟨⟨by omega, hu.mp hk.2⟩, ?_⟩
    simp [Nat.add_mod, Nat.mod_eq_of_lt hc]
  · intro k hk l hl hkl
    nlinarith
  · intro x hx
    simp only [residueInterval, Finset.mem_filter, Finset.mem_Ico] at hx
    have heq : c + m*(x/m) = x := by
      simpa [hx.2] using Nat.mod_add_div x m
    refine ⟨x/m, ?_, heq⟩
    simp only [Finset.mem_Ico]
    constructor
    · have hh := (parameter_lt_count (U := L) hm hc (k := x/m)).not
      omega
    · apply (parameter_lt_count hm hc).mpr
      omega

theorem crt_interval_count {L U r t a b : ℕ} (hc : r.Coprime t)
    (hr : 0 < r) (ht : 0 < t) :
    ((Finset.Ico L U).filter (fun x => Nat.ModEq r x a ∧ Nat.ModEq t x b)).card =
    progressionCount L U (Nat.chineseRemainder hc a b).val (r*t) := by
  have hlt := Nat.chineseRemainder_lt_mul hc a b (by omega) (by omega)
  have heq : ((Finset.Ico L U).filter (fun x => Nat.ModEq r x a ∧ Nat.ModEq t x b)) =
      residueInterval L U (Nat.chineseRemainder hc a b).val (r*t) := by
    ext x
    simp only [Finset.mem_filter, residueInterval]
    rw [crt_congruences hc]
    simp only [Nat.ModEq, Nat.mod_eq_of_lt hlt]
  rw [heq]
  exact residue_interval_card (Nat.mul_pos hr ht) hlt

def congruenceInterval (L U r t a b : ℕ) : Finset ℕ :=
  (Finset.Ico L U).filter (fun x => Nat.ModEq r x a ∧ Nat.ModEq t x b)

theorem same_modulus_interval_count {L U r a b : ℕ} (hr : 0 < r) :
    (congruenceInterval L U r r a b).card =
    if Nat.ModEq r a b then progressionCount L U (a % r) r else 0 := by
  by_cases hab : Nat.ModEq r a b
  · rw [ite_eq_left hab]
    have heq : congruenceInterval L U r r a b = residueInterval L U (a % r) r := by
      ext x
      simp only [congruenceInterval, residueInterval, Finset.mem_filter]
      constructor
      · rintro ⟨hx, hxa, _⟩
        exact ⟨hx, hxa⟩
      · rintro ⟨hx, hxa⟩
        exact ⟨hx, hxa, (show Nat.ModEq r x a from hxa).trans hab⟩
    rw [heq]
    exact residue_interval_card hr (Nat.mod_lt _ hr)
  · rw [ite_eq_right hab]
    apply Finset.card_eq_zero.mpr
    apply Finset.eq_empty_iff_forall_notMem.mpr
    intro x hx
    have hh := (Finset.mem_filter.mp hx).2
    exact hab (hh.1.symm.trans hh.2)

theorem direct_direct_interval (N r t : ℕ) :
    Direct N r ∩ Direct N t =
    congruenceInterval (max (anchor r) (anchor t)) ((S N + 1)/2)
      r t (anchor r) (anchor t) := by
  classical
  ext a
  rw [direct_direct]
  simp only [congruenceInterval, Finset.mem_filter, Finset.mem_Ico]
  tauto

theorem reflected_reflected_interval {N r t : ℕ}
    (hr : anchor r ≤ S N) (ht : anchor t ≤ S N) :
    Reflected N r ∩ Reflected N t =
    congruenceInterval 0 (min ((S N + 1)/2) (S N - max (anchor r) (anchor t) + 1))
      r t (S N - anchor r) (S N - anchor t) := by
  classical
  ext a
  rw [reflected_reflected]
  simp only [congruenceInterval, Finset.mem_filter, Finset.mem_Ico, candidate_interval]
  constructor <;> intro h
  · exact ⟨⟨by omega, by omega⟩, h.2.2.2.2⟩
  · exact ⟨h.1.2.trans_le (min_le_left _ _), hr, ht, by omega, h.2⟩

theorem direct_reflected_interval {N r t : ℕ} (ht : anchor t ≤ S N) :
    Direct N r ∩ Reflected N t =
    congruenceInterval (anchor r) (min ((S N + 1)/2) (S N - anchor t + 1))
      r t (anchor r) (S N - anchor t) := by
  classical
  ext a
  rw [direct_reflected]
  simp only [congruenceInterval, Finset.mem_filter, Finset.mem_Ico, candidate_interval]
  constructor
  · rintro ⟨ha, _, hr, hat, hc⟩
    exact ⟨⟨hr, by omega⟩, hc⟩
  · rintro ⟨⟨hr, ha⟩, hc⟩
    exact ⟨by omega, ht, hr, by omega, hc⟩

theorem reflected_empty {N r : ℕ} (hr : S N < anchor r) : Reflected N r = ∅ := by
  classical
  apply Finset.eq_empty_iff_forall_notMem.mpr
  intro a ha
  have hh := Finset.mem_filter.mp ha
  have hs := ((reflected_congruence ((mem_I N a).mp hh.1)).mp hh.2).1
  omega

theorem distinct_prime_interval_count {L U r t a b : ℕ}
    (hr : OddPrime r) (ht : OddPrime t) (hne : r ≠ t) :
    (congruenceInterval L U r t a b).card = progressionCount L U
      (Nat.chineseRemainder ((Nat.coprime_primes hr.1 ht.1).mpr hne) a b).val (r*t) := by
  exact crt_interval_count _ hr.1.pos ht.1.pos

-- Compatibility with signed reflected residues: no truncated subtraction occurs here.
theorem same_prime_compatibility {N r : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (hr : OddPrime r) :
    Int.ModEq (r:ℤ) (anchor r : ℤ) ((S N:ℤ) - anchor r) ↔ r ∣ N := by
  have hanchor := anchor_exact hr
  change 3 + 2 * anchor r = r^2 at hanchor
  have hsum : 2 * S N + 6 = N := by unfold S; omega
  have hr3 := oddPrime_three_le hr
  rw [Int.modEq_iff_dvd]
  have heq : 2 * ((S N:ℤ) - anchor r - anchor r) = (N:ℤ) - 2*r^2 := by
    have haZ : 3 + 2 * (anchor r : ℤ) = (r:ℤ)^2 := by exact_mod_cast hanchor
    have hsZ : 2 * (S N:ℤ) + 6 = (N:ℤ) := by exact_mod_cast hsum
    linarith
  constructor
  · intro hd
    have hd2 : (r:ℤ) ∣ 2 * ((S N:ℤ) - anchor r - anchor r) := dvd_mul_of_dvd_right hd 2
    rw [heq] at hd2
    have hh : (r:ℤ) ∣ (N:ℤ) := by
      have hs : (r:ℤ) ∣ 2*(r:ℤ)^2 := by exact ⟨2*r, by ring⟩
      simpa using dvd_add hd2 hs
    exact_mod_cast hh
  · intro hd
    have hdN : (r:ℤ) ∣ (N:ℤ) := by exact_mod_cast hd
    have hd2 : (r:ℤ) ∣ 2 * ((S N:ℤ) - anchor r - anchor r) := by
      rw [heq]
      exact dvd_sub hdN ⟨2*r, by ring⟩
    have hpint : Prime (r:ℤ) := (Nat.prime_iff_prime_int).mp hr.1
    rcases hpint.dvd_mul.mp hd2 with htwo | hdiff
    · have htwo' : r ∣ 2 := by exact_mod_cast htwo
      have := Nat.le_of_dvd (by decide : 0 < 2) htwo'
      omega
    · exact hdiff

theorem same_prime_natural_compatibility {N r : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (hr : OddPrime r) (hu : anchor r ≤ S N) :
    Nat.ModEq r (anchor r) (S N - anchor r) ↔ r ∣ N := by
  rw [← Int.natCast_modEq_iff, Int.ofNat_sub hu]
  exact same_prime_compatibility hN he hr

theorem same_prime_nonempty {N r : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (hr : OddPrime r) :
    (Direct N r ∩ Reflected N r).Nonempty ↔ r ∣ N ∧ 2*r^2 < N := by
  classical
  constructor
  · rintro ⟨a, ha⟩
    have hh := Finset.mem_inter.mp ha
    have hl := Finset.mem_filter.mp hh.1
    have hright := Finset.mem_filter.mp hh.2
    have hc := (mem_I N a).mp hl.1
    have hg := reflected_geometry hN he hc
    have hlf := (forbidden_iff hr).mp hl.2
    have hrf := (forbidden_iff hr).mp hright.2
    refine ⟨?_, ?_⟩
    · rw [← hg.1]
      exact dvd_add hlf.2 hrf.2
    · nlinarith [hg.2.1]
  · rintro ⟨hd, hsize⟩
    have hu := anchor_exact hr
    change 3 + 2 * anchor r = r^2 at hu
    have hsum : 2 * S N + 6 = N := by unfold S; omega
    have hc : Candidate N (anchor r) := by unfold Candidate; omega
    have hg := reflected_geometry hN he hc
    have hleft : Forbidden r (anchor r) := ⟨0, by simp [anchor]⟩
    have hright : Forbidden r (S N - anchor r) := by
      apply (forbidden_iff hr).mpr
      have hx : C (anchor r) = r^2 := hu
      have hy : C (S N - anchor r) = N - r^2 := by rw [hx] at hg; omega
      refine ⟨by rw [hy]; omega, ?_⟩
      rw [hy]
      exact Nat.dvd_sub hd (dvd_pow_self r (by decide))
    exact ⟨anchor r, Finset.mem_inter.mpr
      ⟨Finset.mem_filter.mpr ⟨(mem_I N _).mpr hc, hleft⟩,
       Finset.mem_filter.mpr ⟨(mem_I N _).mpr hc, hright⟩⟩⟩

theorem mixed_square_necessary {N r t a : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (hr : OddPrime r) (ht : OddPrime t) (ha : a ∈ Direct N r ∩ Reflected N t) :
    r^2 + t^2 ≤ N := by
  classical
  have hh := Finset.mem_inter.mp ha
  have hl := Finset.mem_filter.mp hh.1
  have hright := Finset.mem_filter.mp hh.2
  have hg := reflected_geometry hN he ((mem_I N a).mp hl.1)
  have hlf := (forbidden_iff hr).mp hl.2
  have hrf := (forbidden_iff ht).mp hright.2
  omega

-- The least prime assignment uses all eligible square-start filters.
def Eliminates (N r a : ℕ) : Prop :=
  OddPrime r ∧ r ^ 2 ≤ N - 3 ∧ (Forbidden r a ∨ Forbidden r (S N - a))
noncomputable def Class (N r : ℕ) : Finset ℕ := by
  classical
  exact (I N).filter (fun a => Eliminates N r a ∧ ∀ t < r, ¬ Eliminates N t a)

theorem classes_disjoint (N : ℕ) {r t : ℕ} (hne : r ≠ t) :
    Disjoint (Class N r) (Class N t) := by
  classical
  apply Finset.disjoint_left.mpr
  intro a har hat
  have hr := (Finset.mem_filter.mp har).2
  have ht := (Finset.mem_filter.mp hat).2
  rcases lt_or_gt_of_ne hne with h | h
  · exact ht.2 r h hr.1
  · exact hr.2 t h ht.1

theorem removed_decomposition (N : ℕ) :
    Removed N = (Finset.range (N+1)).biUnion (Class N) := by
  classical
  ext a
  simp only [Removed, Finset.mem_filter, Finset.mem_biUnion, Finset.mem_range]
  constructor
  · rintro ⟨ha, hex⟩
    have hex' : ∃ r, Eliminates N r a := hex
    let r := Nat.find hex'
    have hr : Eliminates N r a := Nat.find_spec hex'
    have hbound : r < N + 1 := by
      have hs := hr.2.1
      nlinarith [Nat.sub_le N 3, sq_nonneg (r:ℤ)]
    refine ⟨r, hbound, Finset.mem_filter.mpr ⟨ha, hr, ?_⟩⟩
    intro t ht
    exact Nat.find_min hex' ht
  · rintro ⟨r, _, har⟩
    have hh := Finset.mem_filter.mp har
    exact ⟨hh.1, r, hh.2.1⟩

theorem removed_cardinality (N : ℕ) :
    (Removed N).card = ∑ r ∈ Finset.range (N+1), (Class N r).card := by
  classical
  rw [removed_decomposition]
  apply Finset.card_biUnion
  intro r _ t _ hne
  exact classes_disjoint N hne

theorem survivor_telescope {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    R N + ∑ r ∈ Finset.range (N+1), (Class N r).card = (I N).card := by
  classical
  rw [← removed_cardinality, cardinality_identity hN he]
  exact Finset.card_sdiff_add_card_eq_card (by intro a ha; exact (Finset.mem_filter.mp ha).1)

def Semiprime (n : ℕ) : Prop := ∃ p q, Nat.Prime p ∧ Nat.Prime q ∧ n = p*q

def cubeRoot (x : ℕ) : ℕ := Nat.findGreatest (fun r => r^3 ≤ x) x

theorem cubeRoot_spec (x : ℕ) : (cubeRoot x)^3 ≤ x := by
  exact Nat.findGreatest_spec (P := fun r => r^3 ≤ x) (m := 0) (by omega) (by simp)

theorem le_cubeRoot_iff (x r : ℕ) : r ≤ cubeRoot x ↔ r^3 ≤ x := by
  constructor
  · intro h
    exact le_trans (Nat.pow_le_pow_left h 3) (cubeRoot_spec x)
  · intro h
    apply Nat.le_findGreatest (show r ≤ x from ?_) h
    nlinarith [Nat.le_self_pow (by decide : 3 ≠ 0) r]

theorem cubeRoot_bounds (x : ℕ) : (cubeRoot x)^3 ≤ x ∧ x < (cubeRoot x + 1)^3 := by
  refine ⟨cubeRoot_spec x, ?_⟩
  have hh := (le_cubeRoot_iff x (cubeRoot x + 1)).not
  omega

def LateEndpoint (N a : ℕ) : Prop :=
  ∀ r, OddPrime r → r ^ 3 ≤ N - 3 → ¬ Forbidden r a

theorem late_endpoint_prime_or_semiprime {N a : ℕ} (hb : C a ≤ N - 3)
    (h : LateEndpoint N a) : Nat.Prime (C a) ∨ Semiprime (C a) := by
  by_cases hp : Nat.Prime (C a)
  · exact Or.inl hp
  right
  let n := C a
  let p := n.minFac
  let q := n / p
  have hn : 3 ≤ n := by dsimp [n, C]; omega
  have hpp : Nat.Prime p := Nat.minFac_prime (by omega)
  have hpd : p ∣ n := Nat.minFac_dvd n
  have hpq : p*q = n := Nat.mul_div_cancel' hpd
  have hplq : p ≤ q := Nat.minFac_le_div (by omega) hp
  have hp2 := hpp.two_le
  have hpo : OddPrime p := by
    refine ⟨hpp, ?_⟩
    rcases hpp.eq_two_or_odd with h2 | ho
    · have hm := Nat.mod_eq_zero_of_dvd hpd
      rw [h2] at hm
      simp [n, C, Nat.add_mod] at hm
    · exact ho
  refine ⟨p, q, hpp, ?_, hpq.symm⟩
  by_contra hq
  let t := q.minFac
  have htp : Nat.Prime t := Nat.minFac_prime (by omega)
  have htd : t ∣ n := (Nat.minFac_dvd q).trans ⟨p, by nlinarith [hpq]⟩
  have hpt : p ≤ t := Nat.minFac_le_of_dvd htp.two_le htd
  have ht2 : t^2 ≤ q := Nat.minFac_sq_le_self (by omega) hq
  have hsmall : p^3 ≤ n := by
    have hs : p^2 ≤ t^2 := Nat.pow_le_pow_left hpt 2
    have hh := Nat.mul_le_mul_left p (le_trans hs ht2)
    nlinarith [hpq]
  exact h p hpo (le_trans hsmall hb)
    ((forbidden_iff hpo).mpr ⟨Nat.minFac_sq_le_self (by omega) hp, hpd⟩)

theorem prime_not_semiprime {n : ℕ} (hn : Nat.Prime n) : ¬ Semiprime n := by
  rintro ⟨p, q, hp, hq, rfl⟩
  have := hp.two_le
  have := hq.two_le
  rcases hn.eq_one_or_self_of_dvd p (dvd_mul_right p q) with h | h <;> nlinarith

def LateCandidate (N a : ℕ) : Prop :=
  Candidate N a ∧ LateEndpoint N a ∧ LateEndpoint N (S N - a)

theorem late_four_classes {N a : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (ha : LateCandidate N a) :
    (Nat.Prime (C a) ∧ Nat.Prime (C (S N - a))) ∨
    (Nat.Prime (C a) ∧ Semiprime (C (S N - a))) ∨
    (Semiprime (C a) ∧ Nat.Prime (C (S N - a))) ∨
    (Semiprime (C a) ∧ Semiprime (C (S N - a))) := by
  have hg := reflected_geometry hN he ha.1
  have hp := late_endpoint_prime_or_semiprime hg.2.2.2.2.2.1 ha.2.1
  have hq := late_endpoint_prime_or_semiprime hg.2.2.2.2.2.2 ha.2.2
  tauto

noncomputable def Late (N : ℕ) : Finset ℕ := by
  classical
  exact (I N).filter (fun a => LateEndpoint N a ∧ LateEndpoint N (S N - a))

-- On Late, false means semiprime, by late_class_semantics below.
noncomputable def LateClass (N : ℕ) (left right : Bool) : Finset ℕ := by
  classical
  exact ((Late N).filter (fun a => if left then Nat.Prime (C a) else ¬ Nat.Prime (C a))).filter
    (fun a => if right then Nat.Prime (C (S N - a)) else ¬ Nat.Prime (C (S N - a)))

theorem mem_late (N a : ℕ) : a ∈ Late N ↔ LateCandidate N a := by
  classical
  simp [Late, LateCandidate, mem_I]

theorem late_class_semantics {N a : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (ha : a ∈ Late N) :
    (¬ Nat.Prime (C a) ↔ Semiprime (C a)) ∧
    (¬ Nat.Prime (C (S N - a)) ↔ Semiprime (C (S N - a))) := by
  have hh := (mem_late N a).mp ha
  have hg := reflected_geometry hN he hh.1
  have hl := late_endpoint_prime_or_semiprime hg.2.2.2.2.2.1 hh.2.1
  have hr := late_endpoint_prime_or_semiprime hg.2.2.2.2.2.2 hh.2.2
  exact ⟨⟨fun h => hl.resolve_left h, fun h hp => prime_not_semiprime hp h⟩,
    ⟨fun h => hr.resolve_left h, fun h hp => prime_not_semiprime hp h⟩⟩

theorem late_classes_disjoint (N : ℕ) {l r l' r' : Bool} (hne : (l,r) ≠ (l',r')) :
    Disjoint (LateClass N l r) (LateClass N l' r') := by
  classical
  apply Finset.disjoint_left.mpr
  intro a ha hb
  simp only [LateClass, Finset.mem_filter] at ha hb
  cases l <;> cases r <;> cases l' <;> cases r' <;> simp_all

theorem late_cardinality (N : ℕ) :
    (Late N).card = (LateClass N true true).card + (LateClass N true false).card +
      (LateClass N false true).card + (LateClass N false false).card := by
  classical
  have h1 := Finset.card_filter_add_card_filter_not (s := Late N) (fun a => Nat.Prime (C a))
  have h2 := Finset.card_filter_add_card_filter_not
    (s := (Late N).filter (fun a => Nat.Prime (C a))) (fun a => Nat.Prime (C (S N-a)))
  have h3 := Finset.card_filter_add_card_filter_not
    (s := (Late N).filter (fun a => ¬ Nat.Prime (C a))) (fun a => Nat.Prime (C (S N-a)))
  simp only [LateClass, Bool.false_eq_true, ite_false, ite_true]
  omega

theorem late_prime_prime {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    LateClass N true true = I N \ Removed N := by
  classical
  ext a
  simp only [LateClass, Finset.mem_filter, ite_true, mem_late, mem_unremoved]
  constructor
  · rintro ⟨⟨ha, hp⟩, hq⟩
    apply (finite_cutoff hN he).mp
    exact ⟨ha.1, (prime_iff_survives _).mp hp, (prime_iff_survives _).mp hq⟩
  · intro ha
    have hh := (finite_cutoff hN he).mpr ha
    refine ⟨⟨⟨hh.1, ?_, ?_⟩, (prime_iff_survives _).mpr hh.2.1⟩,
      (prime_iff_survives _).mpr hh.2.2⟩
    · exact fun r hr _ => hh.2.1 r hr
    · exact fun r hr _ => hh.2.2 r hr

theorem remaining_elimination_count {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    (Late N \ (I N \ Removed N)).card =
      (LateClass N true false).card + (LateClass N false true).card +
      (LateClass N false false).card := by
  classical
  rw [← late_prime_prime hN he]
  have hsub : LateClass N true true ⊆ Late N := by
    intro a ha
    exact (Finset.mem_filter.mp (Finset.mem_filter.mp ha).1).1
  have hh := Finset.card_sdiff_add_card_eq_card hsub
  have hc := late_cardinality N
  omega

theorem late_survivor_identity {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    (Late N).card = R N + (LateClass N true false).card +
      (LateClass N false true).card + (LateClass N false false).card := by
  rw [late_cardinality, late_prime_prime hN he, ← cardinality_identity hN he]

theorem late_remaining_decomposition {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    Late N \ (I N \ Removed N) =
      ((Finset.range (N+1)).filter (fun r => cubeRoot (N-3) < r)).biUnion (Class N) := by
  classical
  ext a
  constructor
  · intro ha
    have hal := (Finset.mem_sdiff.mp ha).1
    have hac := (mem_late N a).mp hal
    have hai := (mem_I N a).mpr hac.1
    have har : a ∈ Removed N := by
      have hnot := (Finset.mem_sdiff.mp ha).2
      simp only [Finset.mem_sdiff] at hnot
      tauto
    rw [removed_decomposition] at har
    obtain ⟨r, hrange, hclass⟩ := Finset.mem_biUnion.mp har
    refine Finset.mem_biUnion.mpr ⟨r, Finset.mem_filter.mpr ⟨hrange, ?_⟩, hclass⟩
    by_contra hle
    have hcub := (le_cubeRoot_iff (N-3) r).mp (by omega)
    have hel := (Finset.mem_filter.mp hclass).2.1
    exact hel.2.2.elim (hac.2.1 r hel.1 hcub) (hac.2.2 r hel.1 hcub)
  · intro ha
    obtain ⟨r, hrange, hclass⟩ := Finset.mem_biUnion.mp ha
    have hr := (Finset.mem_filter.mp hrange).2
    have hcl := Finset.mem_filter.mp hclass
    have hc : Candidate N a := (mem_I N a).mp hcl.1
    have hg := reflected_geometry hN he hc
    have haLate : LateCandidate N a := by
      refine ⟨hc, ?_, ?_⟩
      · intro t ht ht3 hf
        have htlt : t < r := lt_of_le_of_lt ((le_cubeRoot_iff _ _).mpr ht3) hr
        have ht2 := (forbidden_iff ht).mp hf
        exact hcl.2.2 t htlt ⟨ht, le_trans ht2.1 hg.2.2.2.2.2.1, Or.inl hf⟩
      · intro t ht ht3 hf
        have htlt : t < r := lt_of_le_of_lt ((le_cubeRoot_iff _ _).mpr ht3) hr
        have ht2 := (forbidden_iff ht).mp hf
        exact hcl.2.2 t htlt ⟨ht, le_trans ht2.1 hg.2.2.2.2.2.2, Or.inr hf⟩
    refine Finset.mem_sdiff.mpr ⟨(mem_late N a).mpr haLate, ?_⟩
    intro hsurv
    have hf := (mem_unremoved N a).mp hsurv
    have hel := hcl.2.1
    exact hel.2.2.elim (hf.2 r hel.1 hel.2.1).1 (hf.2 r hel.1 hel.2.1).2

theorem late_remaining_sum {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    (LateClass N true false).card + (LateClass N false true).card +
      (LateClass N false false).card =
    ∑ r ∈ (Finset.range (N+1)).filter (fun r => cubeRoot (N-3) < r), (Class N r).card := by
  classical
  rw [← remaining_elimination_count hN he, late_remaining_decomposition hN he]
  apply Finset.card_biUnion
  intro r _ t _ hne
  exact classes_disjoint N hne


-- Complete axiom audit: only standard Lean foundation axioms are permitted.
#print axioms candidate_interval
#print axioms progression_congruence
#print axioms direct_direct
#print axioms reflected_congruence
#print axioms reflected_reflected
#print axioms direct_reflected
#print axioms crt_congruences
#print axioms parameter_lt_count
#print axioms residue_interval_card
#print axioms crt_interval_count
#print axioms same_modulus_interval_count
#print axioms direct_direct_interval
#print axioms reflected_reflected_interval
#print axioms direct_reflected_interval
#print axioms reflected_empty
#print axioms distinct_prime_interval_count
#print axioms same_prime_compatibility
#print axioms same_prime_natural_compatibility
#print axioms same_prime_nonempty
#print axioms mixed_square_necessary
#print axioms classes_disjoint
#print axioms removed_decomposition
#print axioms removed_cardinality
#print axioms survivor_telescope
#print axioms cubeRoot_spec
#print axioms le_cubeRoot_iff
#print axioms cubeRoot_bounds
#print axioms late_endpoint_prime_or_semiprime
#print axioms prime_not_semiprime
#print axioms late_four_classes
#print axioms mem_late
#print axioms late_class_semantics
#print axioms late_classes_disjoint
#print axioms late_cardinality
#print axioms late_prime_prime
#print axioms remaining_elimination_count
#print axioms late_survivor_identity
#print axioms late_remaining_decomposition
#print axioms late_remaining_sum

end ThreeCaseIntersections
