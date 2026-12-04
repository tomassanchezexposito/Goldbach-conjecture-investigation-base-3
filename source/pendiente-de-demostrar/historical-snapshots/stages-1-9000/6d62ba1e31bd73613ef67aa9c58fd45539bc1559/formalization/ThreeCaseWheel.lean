import ThreeCaseFactorCounting
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.ZMod.Basic

/-! Stage 104: exact finite wheel lift and safety. -/
namespace ThreeCaseWheel
open scoped BigOperators

noncomputable def Allowed (m a b : ℕ) : Finset ℕ :=
  (Finset.range m).filter (fun k => k ≠ a ∧ k ≠ b)

theorem local_count {m a b : ℕ} (ha : a < m) (hb : b < m) :
    (Allowed m a b).card = m - (if a=b then 1 else 2) := by
  classical
  have he : Allowed m a b = Finset.range m \ {a,b} := by
    ext x
    simp [Allowed, not_or]
  rw [he, Finset.card_sdiff_of_subset]
  · rw [Finset.card_range]
    by_cases h : a=b
    · simp [h]
    · simp [h]
  · intro x hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl
    · exact Finset.mem_range.mpr ha
    · exact Finset.mem_range.mpr hb

noncomputable def Lift (m n : ℕ) (A B : Finset ℕ) : Finset ℕ :=
  (Finset.range (m*n)).filter (fun k => k%m ∈ A ∧ k%n ∈ B)

theorem lift_card {m n : ℕ} (hm : 0 < m) (hn : 0 < n) (hc : m.Coprime n)
    (A B : Finset ℕ) (ha : A ⊆ Finset.range m) (hb : B ⊆ Finset.range n) :
    (Lift m n A B).card = A.card * B.card := by
  classical
  rw [← Finset.card_product]
  apply Finset.card_nbij (fun k => (k%m,k%n))
  · intro k hk
    have h := Finset.mem_filter.mp hk
    exact Finset.mem_product.mpr h.2
  · intro x hx y hy h
    have h1 : x % m = y % m := congrArg (fun v : ℕ × ℕ => v.1) h
    have h2 : x % n = y % n := congrArg (fun v : ℕ × ℕ => v.2) h
    have hxy : x ≡ y [MOD m*n] := by
      simpa only [hc.lcm_eq_mul] using Nat.mod_lcm (show x ≡ y [MOD m] from h1)
        (show x ≡ y [MOD n] from h2)
    have hx' := Finset.mem_range.mp (Finset.mem_filter.mp hx).1
    have hy' := Finset.mem_range.mp (Finset.mem_filter.mp hy).1
    change x % (m*n) = y % (m*n) at hxy
    rwa [Nat.mod_eq_of_lt hx', Nat.mod_eq_of_lt hy'] at hxy
  · rintro ⟨a,b⟩ hab
    obtain ⟨ha',hb'⟩ := Finset.mem_product.mp hab
    let k := Nat.chineseRemainder hc a b
    have hk : (k : ℕ) < m*n := Nat.chineseRemainder_lt_mul hc a b (by omega) (by omega)
    have h1 : (k : ℕ)%m=a := (show (k : ℕ)%m=a%m from k.property.1).trans (Nat.mod_eq_of_lt (Finset.mem_range.mp (ha ha')))
    have h2 : (k : ℕ)%n=b := (show (k : ℕ)%n=b%n from k.property.2).trans (Nat.mod_eq_of_lt (Finset.mem_range.mp (hb hb')))
    refine ⟨k,Finset.mem_filter.mpr ⟨Finset.mem_range.mpr hk,?_⟩,Prod.ext h1 h2⟩
    rw [h1,h2]
    exact ⟨ha',hb'⟩

theorem lift_subset (m n : ℕ) (A B : Finset ℕ) : Lift m n A B ⊆ Finset.range (m*n) := by
  intro k hk
  exact (Finset.mem_filter.mp hk).1

theorem lift_step_count {m n a b : ℕ} (hm : 0 < m) (hn : 0 < n)
    (hc : m.Coprime n) (A : Finset ℕ) (ha : A ⊆ Finset.range m)
    (h1 : a < n) (h2 : b < n) :
    (Lift m n A (Allowed n a b)).card = A.card * (n - (if a=b then 1 else 2)) := by
  have hb : Allowed n a b ⊆ Finset.range n := by
    intro k hk
    exact (Finset.mem_filter.mp hk).1
  rw [lift_card hm hn hc A (Allowed n a b) ha hb, local_count h1 h2]

theorem wheel_index_complete {W k : ℕ} (hW : 0 < W) :
    ∃ a j : ℕ, a < W ∧ k=a+W*j := by
  exact ⟨k%W,k/W,Nat.mod_lt _ hW,(Nat.mod_add_div k W).symm⟩

theorem wheel_index_unique {W a b i j : ℕ} (ha : a < W) (hb : b < W)
    (h : a+W*i=b+W*j) : a=b ∧ i=j := by
  have hm := congrArg (fun n : ℕ => n%W) h
  have he : a=b := by simpa [Nat.add_mod, Nat.mod_eq_of_lt ha, Nat.mod_eq_of_lt hb] using hm
  subst b
  have hh : W*i=W*j := by omega
  exact ⟨rfl,Nat.eq_of_mul_eq_mul_left (by omega) hh⟩

theorem wheel_filter_safe {p ell : ℕ} (hp : Nat.Prime p) (hl : Nat.Prime ell)
    (h : ell < p) : p%ell ≠ 0 := by
  intro hz
  have hd : ell ∣ p := Nat.dvd_of_mod_eq_zero hz
  have he := (Nat.dvd_prime_two_le hp hl.two_le).mp hd
  omega

theorem wheel_index_membership {W k : ℕ} (_hW : 0 < W) (A : Finset ℕ)
    (ha : A ⊆ Finset.range W) :
    k%W ∈ A ↔ ∃ a ∈ A, ∃ j : ℕ, k=a+W*j := by
  constructor
  · intro h
    exact ⟨k%W,h,k/W,(Nat.mod_add_div k W).symm⟩
  · rintro ⟨a,hm,j,rfl⟩
    have hlt := Finset.mem_range.mp (ha hm)
    simpa [Nat.add_mod, Nat.mod_eq_of_lt hlt] using hm

theorem wheel_index_clipped {W K a j : ℕ} (hW : 0 < W) (ha : a < K) :
    a+W*j < K ↔ j ≤ (K-1-a)/W := by
  rw [Nat.le_div_iff_mul_le hW]
  rw [Nat.mul_comm j W]
  omega

/-- Two forbidden residues for nonzero slopes in an arbitrary field. -/
theorem affine_root {F : Type*} [Field F] {a b k : F} (ha : a ≠ 0) :
    b+a*k=0 ↔ k=(-b)/a := by
  constructor
  · intro h
    apply (eq_div_iff ha).mpr
    linear_combination h
  · intro h
    have hh := (eq_div_iff ha).mp h
    linear_combination hh

/-- The two roots coincide exactly at a local divisor of the target. -/
theorem roots_coincide {F : Type*} [Field F] {r t s u : F}
    (hr : r ≠ 0) (ht : t ≠ 0) (h2 : (2 : F) ≠ 0) :
    (-s)/(2*t)=u/(2*r) ↔ r*s+t*u=0 := by
  have hrt : 2*r ≠ 0 := mul_ne_zero h2 hr
  have htt : 2*t ≠ 0 := mul_ne_zero h2 ht
  rw [div_eq_div_iff htt hrt]
  constructor
  · intro h
    have hh : (2:F)*(r*s+t*u)=0 := by linear_combination -h
    exact (mul_eq_zero.mp hh).resolve_left h2
  · intro h
    linear_combination -2*h

#print axioms local_count
#print axioms lift_card
#print axioms lift_subset
#print axioms lift_step_count
#print axioms wheel_index_complete
#print axioms wheel_index_unique
#print axioms wheel_filter_safe
#print axioms wheel_index_membership
#print axioms wheel_index_clipped
#print axioms affine_root
#print axioms roots_coincide
end ThreeCaseWheel
