import Mathlib

/- Elementary audit only. No universal existence claim. -/
namespace SanchezIntrinsicLattice

theorem anchored_factor (r k u : ℤ) (hu : 2 * u = r * r - 3) :
    3 + 2 * (u + k * r) = r * (r + 2 * k) := by
  calc
    3 + 2 * (u + k * r) = 3 + 2 * u + 2 * k * r := by ring
    _ = r * (r + 2 * k) := by rw [hu]; ring

theorem bilinear_factor (a b : ℤ) :
    3 + 2 * (2*a*b + 3*a + 3*b + 3) = (3+2*a)*(3+2*b) := by
  ring

theorem reflected_balance (N p q : ℤ) (h : N = p + q) :
    N - 2*p = q-p ∧ 2*q-N = q-p := by
  constructor <;> omega

theorem root_elimination {G : Type*} [CommGroup G] {a b z : G}
    (ha : a = z) (hb : b = z) : a / b = 1 := by
  simp [ha, hb]

theorem odd_annihilator {G : Type*} [CommGroup G]
    (z : G) (hz : z^2 = 1) (hne : z ≠ 1) (k : ℕ) :
    z^(2*k+1) ≠ 1 := by
  intro h
  have he : z^(2*k+1) = z := by
    rw [pow_add, pow_mul, hz]
    simp
  exact hne (he.symm.trans h)

theorem square_obstruction {G : Type*} [CommGroup G]
    (x z : G) (hz : z^2 = 1) (hne : z ≠ 1)
    (hx : x^2 = z) (k : ℕ) :
    x^(2*(2*k+1)) ≠ 1 := by
  intro h
  rw [pow_mul, hx] at h
  exact odd_annihilator z hz hne k h

theorem even_relation_cancellation {G : Type*} [CommGroup G]
    (z a b : G) (hz : z^2 = 1) (ha : a = z) (hb : b = z) :
    a * b = 1 := by
  rw [ha, hb]
  simpa [pow_two] using hz

#print axioms anchored_factor
#print axioms bilinear_factor
#print axioms reflected_balance
#print axioms root_elimination
#print axioms odd_annihilator
#print axioms square_obstruction
#print axioms even_relation_cancellation
end SanchezIntrinsicLattice


/- Audit of previously reported results, not a proof of universal coverage.
   Names ending in _core make the already isolated premises explicit. -/
namespace SanchezPendingAudit
open scoped BigOperators

theorem omitted_power_bound (r d e v n : ℕ) (hr : 0 < r)
    (he : 1 ≤ e) (hv : e + d + 1 ≤ v) (hn : r^v ≤ n) :
    r^(d+2) ≤ n := by
  have hh : d+2 ≤ v := by omega
  exact le_trans (Nat.pow_le_pow_right hr hh) hn

theorem factor_size (r c N : ℕ) (hc : 3 ≤ c) (h : r*c ≤ N-1) :
    3*r ≤ N-1 := by
  calc
    3*r = r*3 := by ring
    _ ≤ r*c := Nat.mul_le_mul_left r hc
    _ ≤ N-1 := h

theorem closed_factor_coprime_core (N p r : ℤ)
    (hN : r ∣ N) (hC : r ∣ N-p) : r ∣ p := by
  have h := dvd_sub hN hC
  convert h using 1 <;> ring

theorem shared_difference (N a b r : ℤ)
    (ha : r ∣ N-a) (hb : r ∣ N-b) : r ∣ b-a := by
  have h := dvd_sub ha hb
  convert h using 1 <;> ring

theorem odd_halving (r d t : ℤ) (hr : r = 2*t+1)
    (h : r ∣ 2*d) : r ∣ d := by
  obtain ⟨k,hk⟩ := h
  refine ⟨d-t*k, ?_⟩
  calc
    d = (2*t+1)*d-t*(2*d) := by ring
    _ = r*d-t*(r*k) := by rw [← hr, hk]
    _ = r*(d-t*k) := by ring

theorem shared_power_bound (r a b N d t D : ℤ)
    (hr : 0 < r) (ho : r = 2*t+1)
    (ha : r ∣ N-a) (hb : r ∣ N-b)
    (hd : b-a = 2*d) (hdpos : 0 < d) (hdmax : d ≤ D) :
    r ≤ D := by
  have h := shared_difference N a b r ha hb
  rw [hd] at h
  have hdvd := odd_halving r d t ho h
  obtain ⟨k,hk⟩ := hdvd
  have hkpos : 0 < k := by
    by_contra! hle
    have := mul_nonpos_of_nonneg_of_nonpos (le_of_lt hr) hle
    omega
  have hmul := mul_le_mul_of_nonneg_left (show 1 ≤ k by omega) (le_of_lt hr)
  calc
    r ≤ r*k := by simpa using hmul
    _ = d := hk.symm
    _ ≤ D := hdmax

theorem pure_powers_separation (r u v x y : ℕ)
    (hr : 3 ≤ r) (huv : u < v)
    (hx : x = r^u) (hy : y = r^v) :
    3*x ≤ y := by
  have hpow : r^(u+1) ≤ r^v :=
    Nat.pow_le_pow_right (by omega) (by omega)
  rw [pow_succ, ← hx, ← hy] at hpow
  calc
    3*x = x*3 := by ring
    _ ≤ x*r := Nat.mul_le_mul_left x hr
    _ ≤ y := hpow

theorem ratio_interval (N M x y : ℤ) (hN : 0 < N)
    (hM : 3*M ≤ N-1) (hx : N-M ≤ x) (hy : y ≤ N-1) :
    2*y < 3*x := by omega

theorem private_rows_count (k h t priv : ℕ)
    (hpriv : priv = k-h) (hh : h ≤ k) (ht : k+1 ≤ priv+t) :
    h+1 ≤ t := by omega

theorem incidence_count (k E m I : ℕ)
    (hi : I = k+E) (hm : k+1+m ≤ I) : m+1 ≤ E := by omega

theorem mixed_row_budget (k E m s : ℤ)
    (hs : 0 ≤ s) (h : m+1+max (s-2) 0 ≤ E)
    (p : ℤ) (hk : k ≤ p+2*m-2) :
    k ≤ p+2*E-4-2*max (s-2) 0 := by omega

theorem two_shared_bound (N M : ℤ)
    (h : 4*(N-M) ≤ (M-1)^2) : 4*N ≤ (M+1)^2 := by nlinarith

theorem pigeonhole_unselected {A R : Type*} [DecidableEq A]
    (anchors : Finset A) (factors : Finset R) (pick : R → A)
    (hcard : factors.card < anchors.card) :
    ∃ a ∈ anchors, a ∉ factors.image pick := by
  classical
  by_contra! h
  have hsub : anchors ⊆ factors.image pick := fun a ha => h a ha
  have h1 := Finset.card_le_card hsub
  have h2 : (factors.image pick).card ≤ factors.card := Finset.card_image_le
  omega

theorem bounded_products {R : Type*} (s : Finset R) (x : R → ℕ)
    (D : ℕ) (h : ∀ r ∈ s, x r ≤ D) :
    (∏ r ∈ s, x r) ≤ D^s.card := by
  classical
  calc
    (∏ r ∈ s, x r) ≤ ∏ _r ∈ s, D := by
      exact Finset.prod_le_prod' h
    _ = D^s.card := by simp

theorem hall_deficit_one (t u v : ℕ)
    (hdef : u < t) (hproper : t-1 ≤ v) (hsub : v ≤ u) :
    u = t-1 ∧ v = u := by omega

inductive Walk {X : Type*} (edge : X → X → Prop) (root : X) : X → Prop
  | start : Walk edge root root
  | step {a b : X} : Walk edge root a → edge a b → Walk edge root b

theorem unreachable_incoming_closed {X : Type*} (edge : X → X → Prop)
    (root : X) (C : Set X) (hroot : root ∉ C)
    (hclosed : ∀ a b, edge a b → b ∈ C → a ∈ C)
    {v : X} (hv : Walk edge root v) : v ∉ C := by
  induction hv with
  | start => exact hroot
  | @step a b _ hab ih => exact fun hb => ih (hclosed a b hab hb)

theorem relation_ratio {F : Type*} [Field F] (N p : F)
    (hp : p ≠ 0) (hR : N-1 ≠ 0) :
    ((N-p)/p)/(N-1)-1 = N*(1-p)/(p*(N-1)) := by
  field_simp
  <;> ring

theorem square_zero_binomial {R : Type*} [CommRing R] (x : R)
    (hx : x*x = 0) (n : ℕ) :
    (1+x)^n = 1+(n:R)*x := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, ih, Nat.cast_succ]
    calc
      (1+(n:R)*x)*(1+x) = 1+((n:R)+1)*x+(n:R)*(x*x) := by ring
      _ = 1+((n:R)+1)*x := by simp [hx]

theorem stabilization_membership {G H : Type*} [Group G] [Group H]
    (f : G →* H) (K : Subgroup G) (L : Subgroup H)
    (hforward : ∀ x ∈ K, f x ∈ L)
    (hlift : ∀ y ∈ L, ∃ x ∈ K, f x = y)
    (hker : ∀ x, f x = 1 → x ∈ K)
    (x : G) : f x ∈ L ↔ x ∈ K := by
  constructor
  · intro hx
    obtain ⟨y,hy,heq⟩ := hlift (f x) hx
    have hxy : f (x*y⁻¹) = 1 := by simp [heq]
    have hm := K.mul_mem (hker (x*y⁻¹) hxy) hy
    simpa [mul_assoc] using hm
  · exact hforward x

theorem stabilization_coset_core {G H : Type*} [Group G] [Group H]
    (f : G →* H) (K : Subgroup G) (L : Subgroup H)
    (hforward : ∀ x ∈ K, f x ∈ L)
    (hlift : ∀ y ∈ L, ∃ x ∈ K, f x = y)
    (hker : ∀ x, f x = 1 → x ∈ K)
    (x y : G) : f x*(f y)⁻¹ ∈ L ↔ x*y⁻¹ ∈ K := by
  simpa only [map_mul, map_inv] using
    stabilization_membership f K L hforward hlift hker (x*y⁻¹)

theorem stabilization_threshold_core (a b m : ℤ)
    (ha : 0 < a) (hm : b ≤ (m-1)*a) :
    max 0 (m*a-b) = max 0 ((m-1)*a-b)+a := by
  have h0 : 0 ≤ (m-1)*a-b := by linarith
  have h1 : 0 ≤ m*a-b := by linarith
  rw [max_eq_right h1, max_eq_right h0]
  ring

theorem root_lifting_square (N : ℤ) :
    (N-1)^2-1 = N*(N-2) := by ring

theorem seed_residue (N s t : ℤ) (h : N = 2*s+6) (ht : t ∣ N-1) :
    t ∣ 2*s+5 := by
  convert ht using 1 <;> linarith

theorem residue_distinct (N p r : ℤ) (hr : 3 ≤ r)
    (h1 : r ∣ N-1) (h2 : r ∣ p) (h3 : r ∣ N-p) : False := by
  have hN : r ∣ N := by
    have h := dvd_add h2 h3
    convert h using 1 <;> ring
  have hone : r ∣ (1:ℤ) := by
    have h := dvd_sub hN h1
    convert h using 1 <;> ring
  obtain ⟨k,hk⟩ := hone
  have hkpos : 0 < k := by
    by_contra! hle
    have := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ r by omega) hle
    omega
  have hmul := mul_le_mul_of_nonneg_left (show 1 ≤ k by omega) (show 0 ≤ r by omega)
  omega

theorem exact_example_126 :
    126-1 = 5^3 ∧ 126-5 = 11^2 ∧ 126-11 = 5*23 ∧
    Nat.Prime 23 ∧ Nat.Prime 103 ∧ 23+103=126 := by norm_num

theorem exact_example_188 :
    188-1 = 11*17 ∧ 188-3 = 5*37 ∧ 188-5 = 3*61 ∧
    Nat.Prime 37 ∧ Nat.Prime 151 ∧ 37+151=188 ∧
    (3*63 : ℕ)%188=1 ∧ (5*113 : ℕ)%188=1 ∧ (63+113 : ℕ)%188≠0 := by
  norm_num

theorem exact_example_472 :
    (469:ℕ)*405*7*31 = 465*441*3*67 ∧
    Nat.Prime 5 ∧ Nat.Prime 467 ∧ 5+467=472 := by norm_num

#print axioms omitted_power_bound
#print axioms factor_size
#print axioms closed_factor_coprime_core
#print axioms shared_difference
#print axioms odd_halving
#print axioms shared_power_bound
#print axioms pure_powers_separation
#print axioms ratio_interval
#print axioms private_rows_count
#print axioms incidence_count
#print axioms mixed_row_budget
#print axioms two_shared_bound
#print axioms pigeonhole_unselected
#print axioms bounded_products
#print axioms hall_deficit_one
#print axioms unreachable_incoming_closed
#print axioms relation_ratio
#print axioms square_zero_binomial
#print axioms stabilization_membership
#print axioms stabilization_coset_core
#print axioms stabilization_threshold_core
#print axioms root_lifting_square
#print axioms seed_residue
#print axioms residue_distinct
#print axioms exact_example_126
#print axioms exact_example_188
#print axioms exact_example_472
end SanchezPendingAudit
