import ThreeCaseCoverage

/-! Stage 87: exact finite residual counts and local factors.
Analytic estimates are documented separately; no analytic axiom is added. -/

namespace ThreeCaseResidualCounting
open ThreeCaseCoverage

def Eset (X : ℕ) : Finset ℕ :=
  (Finset.range (X + 1)).filter (fun N => 4 ≤ N ∧ N % 2 = 0)
def Aset (X : ℕ) : Finset ℕ :=
  (Eset X).filter (fun N => Nat.Prime (N - 1))
def Bset (X : ℕ) : Finset ℕ :=
  (Eset X).filter (fun N => Nat.Prime (N / 2))
def Hset (X : ℕ) : Finset ℕ :=
  (Eset X).filter (fun N => ¬ Nat.Prime (N - 1) ∧ ¬ Nat.Prime (N / 2))
def Tset (Y : ℕ) : Finset ℕ :=
  (Nat.primesLE Y).filter (fun p => Nat.Prime (2 * p - 1))
def T (Y : ℕ) : ℕ := (Tset Y).card

theorem mem_E (X N : ℕ) :
    N ∈ Eset X ↔ N ≤ X ∧ InDomain N := by
  simp [Eset, InDomain]

theorem mem_A (X N : ℕ) :
    N ∈ Aset X ↔ (N ≤ X ∧ InDomain N) ∧ Nat.Prime (N - 1) := by
  rw [Aset, Finset.mem_filter, mem_E]

theorem mem_B (X N : ℕ) :
    N ∈ Bset X ↔ (N ≤ X ∧ InDomain N) ∧ Nat.Prime (N / 2) := by
  rw [Bset, Finset.mem_filter, mem_E]

theorem mem_H (X N : ℕ) :
    N ∈ Hset X ↔ N ≤ X ∧ Residual N := by
  rw [Hset, Finset.mem_filter, mem_E]
  unfold Residual
  tauto

theorem mem_T (Y p : ℕ) :
    p ∈ Tset Y ↔ (p ≤ Y ∧ Nat.Prime p) ∧ Nat.Prime (2 * p - 1) := by
  rw [Tset, Finset.mem_filter, Nat.mem_primesLE]

def evenEmb : ℕ ↪ ℕ :=
  ⟨fun k => 2 * (k + 2), by intro a b h; change 2 * (a + 2) = 2 * (b + 2) at h; omega⟩
def succEmb : ℕ ↪ ℕ :=
  ⟨fun p => p + 1, by intro a b h; change a + 1 = b + 1 at h; omega⟩
def doubleEmb : ℕ ↪ ℕ :=
  ⟨fun p => 2 * p, by intro a b h; change 2 * a = 2 * b at h; omega⟩

theorem map_E (X : ℕ) :
    (Finset.range (X / 2 - 1)).map evenEmb = Eset X := by
  ext N
  rw [Finset.mem_map, mem_E]
  constructor
  · rintro ⟨k, hk, h⟩
    rw [Finset.mem_range] at hk
    change 2 * (k + 2) = N at h
    exact ⟨by omega, ⟨by omega, by omega⟩⟩
  · rintro ⟨hX, h4, he⟩
    exact ⟨N / 2 - 2, Finset.mem_range.mpr (by omega), by
      change 2 * (N / 2 - 2 + 2) = N
      omega⟩

theorem map_A (X : ℕ) :
    ((Nat.primesLE (X - 1)).erase 2).map succEmb = Aset X := by
  ext N
  rw [Finset.mem_map, mem_A]
  constructor
  · rintro ⟨p, hp, h⟩
    rw [Finset.mem_erase, Nat.mem_primesLE] at hp
    rcases hp with ⟨hne, hpX, hprime⟩
    change p + 1 = N at h
    have htwo := hprime.two_le
    rcases hprime.eq_two_or_odd with ht | ho
    · exact (hne ht).elim
    · refine ⟨⟨by omega, ⟨by omega, by omega⟩⟩, ?_⟩
      have heq : N - 1 = p := by omega
      rw [heq]
      exact hprime
  · rintro ⟨⟨hX, h4, he⟩, hp⟩
    refine ⟨N - 1, ?_, ?_⟩
    · rw [Finset.mem_erase, Nat.mem_primesLE]
      exact ⟨by omega, by omega, hp⟩
    · change N - 1 + 1 = N
      omega

theorem map_B (X : ℕ) :
    (Nat.primesLE (X / 2)).map doubleEmb = Bset X := by
  ext N
  rw [Finset.mem_map, mem_B]
  constructor
  · rintro ⟨p, hp, h⟩
    rw [Nat.mem_primesLE] at hp
    change 2 * p = N at h
    have htwo := hp.2.two_le
    refine ⟨⟨by omega, ⟨by omega, by omega⟩⟩, ?_⟩
    have heq : N / 2 = p := by omega
    rw [heq]
    exact hp.2
  · rintro ⟨⟨hX, h4, he⟩, hp⟩
    exact ⟨N / 2, Nat.mem_primesLE.mpr ⟨by omega, hp⟩, by
      change 2 * (N / 2) = N
      omega⟩

theorem map_inter (X : ℕ) :
    (Tset (X / 2)).map doubleEmb = Aset X ∩ Bset X := by
  ext N
  rw [Finset.mem_map, Finset.mem_inter, mem_A, mem_B]
  constructor
  · rintro ⟨p, hp, h⟩
    rw [mem_T] at hp
    change 2 * p = N at h
    have htwo := hp.1.2.two_le
    have hd : N ≤ X ∧ InDomain N := ⟨by omega, ⟨by omega, by omega⟩⟩
    have hmid : N / 2 = p := by omega
    have hpred : N - 1 = 2 * p - 1 := by omega
    exact ⟨⟨hd, hpred.symm ▸ hp.2⟩, ⟨hd, hmid.symm ▸ hp.1.2⟩⟩
  · rintro ⟨⟨⟨hX, h4, he⟩, ha⟩, ⟨_, hb⟩⟩
    have hp : 2 * (N / 2) = N := by omega
    exact ⟨N / 2, (mem_T _ _).mpr ⟨⟨by omega, hb⟩, by rw [hp]; exact ha⟩, hp⟩

theorem card_E (X : ℕ) :
    (Eset X).card = X / 2 - 1 := by
  rw [← map_E, Finset.card_map, Finset.card_range]

theorem card_A (X : ℕ) (hX : 4 ≤ X) :
    (Aset X).card = Nat.primeCounting (X - 1) - 1 := by
  have hm : 2 ∈ Nat.primesLE (X - 1) :=
    Nat.mem_primesLE.mpr ⟨by omega, Nat.prime_two⟩
  rw [← map_A, Finset.card_map, Finset.card_erase_of_mem hm,
    Nat.primesLE_card_eq_primeCounting]

theorem card_B (X : ℕ) :
    (Bset X).card = Nat.primeCounting (X / 2) := by
  rw [← map_B, Finset.card_map, Nat.primesLE_card_eq_primeCounting]

theorem card_inter (X : ℕ) :
    (Aset X ∩ Bset X).card = T (X / 2) := by
  rw [← map_inter, Finset.card_map, T]

theorem residual_eq_sdiff (X : ℕ) :
    Hset X = Eset X \ (Aset X ∪ Bset X) := by
  ext N
  simp only [Finset.mem_sdiff, Finset.mem_union, mem_H, mem_E, mem_A, mem_B]
  unfold Residual
  tauto

theorem union_subset_E (X : ℕ) : Aset X ∪ Bset X ⊆ Eset X := by
  intro N h
  rw [Finset.mem_union, mem_A, mem_B] at h
  rw [mem_E]
  tauto

theorem partition_E (X : ℕ) :
    Eset X = Aset X ∪ (Bset X \ Aset X) ∪ Hset X := by
  ext N
  simp only [Finset.mem_union, Finset.mem_sdiff, mem_E, mem_A, mem_B, mem_H]
  unfold Residual
  tauto


theorem partition_disjoint (X : ℕ) :
    Disjoint (Aset X) (Bset X \ Aset X) ∧
    Disjoint (Aset X) (Hset X) ∧
    Disjoint (Bset X \ Aset X) (Hset X) := by
  refine ⟨?_, ?_, ?_⟩
  · rw [Finset.disjoint_left]
    intro N ha hb
    exact (Finset.mem_sdiff.mp hb).2 ha
  · rw [Finset.disjoint_left]
    intro N ha hh
    exact ((mem_H X N).mp hh).2.2.1 ((mem_A X N).mp ha).2
  · rw [Finset.disjoint_left]
    intro N hb hh
    exact ((mem_H X N).mp hh).2.2.2 ((mem_B X N).mp (Finset.mem_sdiff.mp hb).1).2

theorem residual_card_balance (X : ℕ) (hX : 4 ≤ X) :
    (Hset X).card + Nat.primeCounting (X - 1) + Nat.primeCounting (X / 2) =
      X / 2 + T (X / 2) := by
  have hA := card_A X hX
  have hB := card_B X
  have hI := card_inter X
  have hE := card_E X
  have hU := Finset.card_union_add_card_inter (Aset X) (Bset X)
  have hle := Finset.card_le_card (union_subset_E X)
  have hH := Finset.card_sdiff_of_subset (union_subset_E X)
  rw [← residual_eq_sdiff] at hH
  have hm : 2 ∈ Nat.primesLE (X - 1) :=
    Nat.mem_primesLE.mpr ⟨by omega, Nat.prime_two⟩
  have hpos := Finset.card_pos.mpr ⟨2, hm⟩
  rw [Nat.primesLE_card_eq_primeCounting] at hpos
  omega

/-- Integer casts avoid truncated subtraction, including at X = 4. -/
theorem residual_card_signed (X : ℕ) (hX : 4 ≤ X) :
    ((Hset X).card : ℤ) =
      ((X / 2 : ℕ) : ℤ) - (Nat.primeCounting (X - 1) : ℤ) -
      (Nat.primeCounting (X / 2) : ℤ) + (T (X / 2) : ℤ) := by
  have h := residual_card_balance X hX
  omega

def badResidues (r : ℕ) [NeZero r] : Finset (ZMod r) :=
  Finset.univ.filter (fun x => x = 0 ∨ 2 * x - 1 = 0)

theorem bad_residues_odd_eq (r : ℕ) [Fact r.Prime] [NeZero r] (hr : 2 < r) :
    badResidues r = {0, (2 : ZMod r)⁻¹} := by
  have h2 : (2 : ZMod r) ≠ 0 := by
    intro h
    have hd : r ∣ 2 := (ZMod.natCast_eq_zero_iff 2 r).mp (by simpa using h)
    have hle := Nat.le_of_dvd (by decide : 0 < 2) hd
    omega
  ext x
  simp only [badResidues, Finset.mem_filter, Finset.mem_univ, true_and,
    Finset.mem_insert, Finset.mem_singleton]
  constructor
  · rintro (hx | hx)
    · exact Or.inl hx
    · right
      have hm : (2 : ZMod r) * x = 1 := sub_eq_zero.mp hx
      apply mul_left_cancel₀ h2
      rw [hm, mul_inv_cancel₀ h2]
  · rintro (hx | hx)
    · exact Or.inl hx
    · right
      rw [hx, mul_inv_cancel₀ h2, sub_self]

theorem bad_card_odd (r : ℕ) [Fact r.Prime] [NeZero r] (hr : 2 < r) :
    (badResidues r).card = 2 := by
  have h2 : (2 : ZMod r) ≠ 0 := by
    intro h
    have hd : r ∣ 2 := (ZMod.natCast_eq_zero_iff 2 r).mp (by simpa using h)
    have hle := Nat.le_of_dvd (by decide : 0 < 2) hd
    omega
  rw [bad_residues_odd_eq r hr]
  exact Finset.card_pair (Ne.symm (inv_ne_zero h2))

theorem good_card_odd (r : ℕ) [Fact r.Prime] [NeZero r] (hr : 2 < r) :
    (Finset.univ \ badResidues r).card = r - 2 := by
  rw [Finset.card_sdiff_of_subset (Finset.subset_univ _), bad_card_odd r hr,
    Finset.card_univ, ZMod.card]

theorem bad_card_two : (badResidues 2).card = 1 := by decide

theorem good_card_two : (Finset.univ \ badResidues 2).card = 1 := by decide

theorem local_factor_two :
    (1 - 1 / (2 : ℚ)) / (1 - 1 / (2 : ℚ))^2 = 2 := by norm_num

theorem local_factor_odd (r : ℚ) (hr : 2 < r) :
    (1 - 2/r) / (1 - 1/r)^2 = 1 - 1/(r-1)^2 := by
  have h0 : r ≠ 0 := by linarith
  have h1 : r - 1 ≠ 0 := by linarith
  have h3 : 1 - 1/r ≠ 0 := by
    intro h
    have hh : 1 / r = 1 := by linarith
    have h' := (div_eq_iff h0).mp hh
    linarith
  field_simp
  ring

#print axioms mem_E
#print axioms mem_A
#print axioms mem_B
#print axioms mem_H
#print axioms mem_T
#print axioms map_E
#print axioms map_A
#print axioms map_B
#print axioms map_inter
#print axioms card_E
#print axioms card_A
#print axioms card_B
#print axioms card_inter
#print axioms residual_eq_sdiff
#print axioms union_subset_E
#print axioms partition_E
#print axioms partition_disjoint
#print axioms residual_card_balance
#print axioms residual_card_signed
#print axioms bad_residues_odd_eq
#print axioms bad_card_odd
#print axioms good_card_odd
#print axioms bad_card_two
#print axioms good_card_two
#print axioms local_factor_two
#print axioms local_factor_odd

end ThreeCaseResidualCounting
