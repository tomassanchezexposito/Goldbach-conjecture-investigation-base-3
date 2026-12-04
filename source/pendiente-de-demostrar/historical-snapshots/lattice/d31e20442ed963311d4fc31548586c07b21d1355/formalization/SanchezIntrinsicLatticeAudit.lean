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
  convert h using 1; ring

theorem shared_difference (N a b r : ℤ)
    (ha : r ∣ N-a) (hb : r ∣ N-b) : r ∣ b-a := by
  have h := dvd_sub ha hb
  convert h using 1; ring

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

theorem ratio_interval (N M x y : ℤ) (_hN : 0 < N)
    (hM : 3*M ≤ N-1) (hx : N-M ≤ x) (hy : y ≤ N-1) :
    2*y < 3*x := by omega

theorem private_rows_count (k h t priv : ℕ)
    (hpriv : priv = k-h) (hh : h ≤ k) (ht : k+1 ≤ priv+t) :
    h+1 ≤ t := by omega

theorem incidence_count (k E m I : ℕ)
    (hi : I = k+E) (hm : k+1+m ≤ I) : m+1 ≤ E := by omega

theorem mixed_row_budget (k E m s : ℤ)
    (_hs : 0 ≤ s) (h : m+1+max (s-2) 0 ≤ E)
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
      exact Finset.prod_le_prod h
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
  ring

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
  convert ht using 1; linarith

theorem residue_distinct (N p r : ℤ) (hr : 3 ≤ r)
    (h1 : r ∣ N-1) (h2 : r ∣ p) (h3 : r ∣ N-p) : False := by
  have hN : r ∣ N := by
    have h := dvd_add h2 h3
    convert h using 1; ring
  have hone : r ∣ (1:ℤ) := by
    have h := dvd_sub hN h1
    convert h using 1; ring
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


namespace SanchezStructuralAudit
open scoped BigOperators
open SanchezPendingAudit

theorem small_multiple_zero (a x k : ℤ) (ha : 0 < a)
    (hx : 0 ≤ x) (hxa : x < a) (he : x = a*k) : x = 0 := by
  by_cases hk : k ≤ 0
  · have hh := mul_nonpos_of_nonneg_of_nonpos (le_of_lt ha) hk
    omega
  · have hk1 : 1 ≤ k := by omega
    have hh := mul_le_mul_of_nonneg_left hk1 (le_of_lt ha)
    simp only [mul_one] at hh
    omega

theorem middle_congruences_impossible (N a b u v : ℤ)
    (ha : 0 < a) (hab : a < b)
    (hN : N = 1+b*u) (hNa : N-a = 1+b*v) : False := by
  have he : a = b*(u-v) := by nlinarith only [hN,hNa]
  have hz := small_multiple_zero b a (u-v) (by omega) (by omega) hab he
  omega

theorem opposite_signs_impossible (a c u v : ℤ) (ha : 3 ≤ a)
    (h1 : c = 1+a*u) (h2 : c = -1+a*v) : False := by
  have he : (2 : ℤ) = a*(v-u) := by nlinarith only [h1,h2]
  have hz := small_multiple_zero a 2 (v-u) (by omega) (by omega) (by omega) he
  omega

theorem root_quotient (a b t w : ℤ) (ha : 3 ≤ a) (hab : a < b)
    (hw : 0 < w) (hb : b = 1+a*t)
    (hprod : a*a-a+1 = b*w) : w = 1 := by
  have hlt : w < a := by
    by_contra! h
    have h1 := mul_lt_mul_of_pos_left hab (show 0 < a by omega)
    have h2 := mul_le_mul_of_nonneg_right h (show 0 ≤ b by omega)
    nlinarith only [h1,h2,hprod,ha]
  have hm := congrArg (fun x : ℤ => x*w) hb
  have he : w-1 = a*(a-1-t*w) := by nlinarith only [hprod,hm]
  have hz := small_multiple_zero a (w-1) (a-1-t*w) (by omega)
    (by omega) (by omega) he
  omega

theorem two_power_product_bound (a c A B : ℤ) (ha : 1 ≤ a) (hc : 3 ≤ c)
    (_hA0 : 0 < A) (hB0 : 0 < B)
    (hA : 2*A ≤ c-1) (hB : 2*B ≤ c-a) : 4*A*B < c*c := by
  have h1 : (2*A)*(2*B) ≤ (c-1)*(c-a) :=
    mul_le_mul hA hB (by omega) (by omega)
  have h2 : (c-1)*(c-a) ≤ (c-1)*(c-1) :=
    mul_le_mul_of_nonneg_left (by omega) (by omega)
  have h3 : (c-1)*(c-1) < c*c := by nlinarith only [hc]
  nlinarith only [h1,h2,h3]

theorem product_excludes_square (a c A B N : ℤ)
    (ha : 1 ≤ a) (hc : 3 ≤ c) (hA0 : 0 < A) (hB0 : 0 < B)
    (hA : 2*A ≤ c-1) (hB : 2*B ≤ c-a)
    (hprod : N-c = A*B) (hN : c*c ≤ N-1) : False := by
  have h := two_power_product_bound a c A B ha hc hA0 hB0 hA hB
  nlinarith only [h,hprod,hN,hc,sq_nonneg (c-1)]

theorem no_two_pure_in_interval (N M r u v : ℕ)
    (hN : 4 ≤ N) (hr : 3 ≤ r) (huv : u < v) (hM : 3*M ≤ N-1)
    (hlo : N-M ≤ r^u) (hhi : r^v ≤ N-1) : False := by
  have hsep := pure_powers_separation r u v (r^u) (r^v) hr huv rfl rfl
  omega

theorem closed_walk {X : Type*} (edge : X → X → Prop)
    (root : X) (C : Set X) (hr : root ∈ C)
    (hc : ∀ a b, a ∈ C → edge a b → b ∈ C)
    {v : X} (hv : Walk edge root v) : v ∈ C := by
  induction hv with
  | start => exact hr
  | @step a b _ hab ih => exact hc a b ih hab

theorem no_terminal_in_closed_walk {X : Type*} (edge : X → X → Prop)
    (root : X) (C : Set X) (T : Set X) (hr : root ∈ C)
    (hc : ∀ a b, a ∈ C → edge a b → b ∈ C)
    (hdisj : ∀ a ∈ C, a ∉ T)
    {v : X} (hv : Walk edge root v) : v ∉ T :=
  hdisj v (closed_walk edge root C hr hc hv)

theorem one_positive_relation_impossible {ι : Type*} [Fintype ι] [DecidableEq ι]
    (B : ι → ι → ℤ) (y : ι → ℤ) (i : ι)
    (hdiag : B i i = -1) (hoff : ∀ j, j ≠ i → 0 ≤ B j i)
    (hyi : 0 < y i) (hy : ∀ j, j ≠ i → y j ≤ 0)
    (hdep : ∑ j, y j * B j i = 0) : False := by
  have hsum : ∑ j ∈ Finset.univ.erase i, y j * B j i ≤ 0 := by
    apply Finset.sum_nonpos
    intro j hj
    have hne := (Finset.mem_erase.mp hj).1
    exact mul_nonpos_of_nonpos_of_nonneg (hy j hne) (hoff j hne)
  have hsplit := Finset.sum_erase_add (s := Finset.univ)
    (f := fun j => y j * B j i) (Finset.mem_univ i)
  rw [hdiag, hdep] at hsplit
  nlinarith

theorem root_lattice_obstruction {A G : Type*} [CommGroup A] [CommGroup G]
    (f : A →* G) (a : A) (rows : Set A) (z : G)
    (ha : f a = z) (hz : z^2=1) (hne : z ≠ 1)
    (hb : ∀ b ∈ rows, f b = z) :
    a ∉ Subgroup.closure ((fun b => b/a) '' rows ∪ {a^2}) := by
  have hsub0 : ((fun b => b/a) '' rows ∪ {a^2}) ⊆ (f.ker : Set A) := by
    intro x hx
    change f x = 1
    rcases hx with hx | hx
    · obtain ⟨b,hbr,rfl⟩ := hx
      simp [hb b hbr,ha]
    · have he : x = a^2 := hx
      simp [he,ha,hz]
  have hsub : Subgroup.closure ((fun b => b/a) '' rows ∪ {a^2}) ≤ f.ker :=
    (Subgroup.closure_le f.ker).mpr hsub0
  intro hx
  have hm := hsub hx
  change f a = 1 at hm
  exact hne (ha.symm.trans hm)

noncomputable def stabilized_quotient_equiv {G H : Type*} [CommGroup G] [CommGroup H]
    (f : G →* H) (K : Subgroup G) (L : Subgroup H)
    (hs : Function.Surjective f)
    (hforward : ∀ x ∈ K, f x ∈ L)
    (hlift : ∀ y ∈ L, ∃ x ∈ K, f x = y)
    (hker : ∀ x, f x = 1 → x ∈ K) : G ⧸ K ≃* H ⧸ L := by
  let g := (QuotientGroup.mk' L).comp f
  have hEq : K = g.ker := by
    ext x
    change x ∈ K ↔ (QuotientGroup.mk' L) (f x) = 1
    rw [QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
    exact (stabilization_membership f K L hforward hlift hker x).symm
  have hs' : Function.Surjective g := (QuotientGroup.mk'_surjective L).comp hs
  exact (QuotientGroup.quotientMulEquivOfEq hEq).trans
    (QuotientGroup.quotientKerEquivOfSurjective g hs')

theorem quotient_relation_surjection {A G : Type*} [CommGroup A] [CommGroup G]
    (f : A →* G) (L : Subgroup A) (K : Subgroup G)
    (hf : Function.Surjective f) (h : ∀ x ∈ L, f x ∈ K) :
    ∃ q : A ⧸ L →* G ⧸ K, Function.Surjective q := by
  let g := (QuotientGroup.mk' K).comp f
  have hker : L ≤ g.ker := by
    intro x hx
    change (QuotientGroup.mk' K) (f x) = 1
    rw [QuotientGroup.mk'_apply, QuotientGroup.eq_one_iff]
    exact h x hx
  refine ⟨QuotientGroup.lift L g hker, ?_⟩
  intro y
  obtain ⟨z,hz⟩ := QuotientGroup.mk'_surjective K y
  obtain ⟨x,rfl⟩ := hf z
  refine ⟨(QuotientGroup.mk' L) x, ?_⟩
  simpa [g] using hz

theorem exact_local_hall_example :
    Nat.Prime 7 ∧ Nat.Prime 733 ∧ Nat.Prime 1327 ∧
    (4000:ℕ)-7 = 3*11^3 ∧ 4000-733=3^3*11^2 ∧
    4000-1327=3^5*11 := by norm_num

theorem exact_two_shared_example :
    (492076:ℕ)-1=3^9*5^2 ∧ 492076-36451=3^6*5^4 ∧
    492076-70201=3^3*5^6 ∧ 492076-3=263*1871 ∧
    492076-263=7^2*10037 ∧ Nat.Prime 10037 ∧ Nat.Prime 482039 ∧
    10037+482039=492076 := by norm_num

#print axioms small_multiple_zero
#print axioms middle_congruences_impossible
#print axioms opposite_signs_impossible
#print axioms root_quotient
#print axioms two_power_product_bound
#print axioms product_excludes_square
#print axioms no_two_pure_in_interval
#print axioms closed_walk
#print axioms no_terminal_in_closed_walk
#print axioms one_positive_relation_impossible
#print axioms root_lattice_obstruction
#print axioms stabilized_quotient_equiv
#print axioms quotient_relation_surjection
#print axioms exact_local_hall_example
#print axioms exact_two_shared_example
end SanchezStructuralAudit


namespace SanchezSmallClosureAudit
open SanchezStructuralAudit

def SupportedOn (n : ℕ) (S : Finset ℕ) : Prop :=
  ∀ r : ℕ, Nat.Prime r → r ∣ n → r ∈ S

theorem single_support_power (n p : ℕ) (hn : n ≠ 0)
    (h : SupportedOn n {p}) : n = p ^ n.factorization p := by
  apply Nat.eq_pow_of_factorization_eq_single hn
  ext r
  by_cases hr : r = p
  · subst r
    simp
  · have hz : n.factorization r = 0 := by
      by_contra hne
      have hp : Nat.Prime r := by
        by_contra hnp
        exact hne (Nat.factorization_eq_zero_of_not_prime n hnp)
      have hdvd := Nat.dvd_of_factorization_pos hne
      have hmem := h r hp hdvd
      exact hr (Finset.mem_singleton.mp hmem)
    simp [hr, hz]

theorem self_not_factor (N p : ℕ) (hle : p ≤ N) (hn : ¬ p ∣ N) :
    ¬ p ∣ N-p := by
  intro hd
  have hh := Nat.dvd_add hd (dvd_refl p)
  rw [Nat.sub_add_cancel hle] at hh
  exact hn hh

theorem singleton_closed_impossible (N p : ℕ)
    (hlarge : p+1 < N) (hn : ¬ p ∣ N)
    (h : SupportedOn (N-p) {p}) : False := by
  have hprime := Nat.minFac_prime (by omega : N-p ≠ 1)
  have hdvd := Nat.minFac_dvd (N-p)
  have he := Finset.mem_singleton.mp (h _ hprime hdvd)
  rw [he] at hdvd
  exact self_not_factor N p (by omega) hn hdvd

theorem two_closed_impossible (N a b : ℕ)
    (ha : 3 ≤ a) (hab : a < b) (hM : 3*b ≤ N-1)
    (hna : ¬ a ∣ N) (hnb : ¬ b ∣ N)
    (hroot : SupportedOn (N-1) {a,b})
    (hleft : SupportedOn (N-a) {a,b})
    (hright : SupportedOn (N-b) {a,b}) : False := by
  have hN : 4 ≤ N := by
    by_contra! h
    omega
  have hna' := self_not_factor N a (by omega) hna
  have hnb' := self_not_factor N b (by omega) hnb
  have hbdiv : b ∣ N-a := by
    have hprime := Nat.minFac_prime (by omega : N-a ≠ 1)
    have hdvd := Nat.minFac_dvd (N-a)
    have hmem := hleft _ hprime hdvd
    simp only [Finset.mem_insert, Finset.mem_singleton] at hmem
    rcases hmem with he | he
    · rw [he] at hdvd
      exact False.elim (hna' hdvd)
    · rwa [he] at hdvd
  have hbroot : ¬ b ∣ N-1 := by
    intro hd
    have hdiff := Nat.dvd_sub hd hbdiv
    have he : N-1-(N-a) = a-1 := by omega
    rw [he] at hdiff
    have hh := Nat.le_of_dvd (by omega : 0 < a-1) hdiff
    omega
  have hroot' : SupportedOn (N-1) {a} := by
    intro r hp hd
    have hmem := hroot r hp hd
    simp only [Finset.mem_insert,Finset.mem_singleton] at hmem
    rcases hmem with he | he
    · simp [he]
    · rw [he] at hd
      exact False.elim (hbroot hd)
  have hright' : SupportedOn (N-b) {a} := by
    intro r hp hd
    have hmem := hright r hp hd
    simp only [Finset.mem_insert,Finset.mem_singleton] at hmem
    rcases hmem with he | he
    · simp [he]
    · rw [he] at hd
      exact False.elim (hnb' hd)
  have hu := single_support_power (N-b) a (by omega) hright'
  have hv := single_support_power (N-1) a (by omega) hroot'
  have huv : (N-b).factorization a < (N-1).factorization a := by
    by_contra! hh
    have hle := Nat.pow_le_pow_right (show 0<a by omega) hh
    rw [← hu, ← hv] at hle
    omega
  apply no_two_pure_in_interval N b a _ _ hN ha huv hM
  · omega
  · omega

#print axioms single_support_power
#print axioms self_not_factor
#print axioms singleton_closed_impossible
#print axioms two_closed_impossible
end SanchezSmallClosureAudit


namespace SanchezLiftingAudit

theorem root_square_identity_nat (N : ℕ) (hN : 4 ≤ N) :
    (N-1)^2-1 = N*(N-2) := by
  obtain ⟨w, hw⟩ : ∃ w : ℕ, N=w+2 := ⟨N-2, by omega⟩
  rw [hw]
  have hsub1 : w+2-1=w+1 := by omega
  have hsub2 : w+2-2=w := by omega
  rw [hsub1,hsub2]
  have hpoly : (w+1)^2 = (w+2)*w+1 := by ring
  omega

theorem root_even_lte_two (N t : ℕ) (hN : 4 ≤ N)
    (he : Even N) (ht : t ≠ 0) :
    ((N-1)^(2*t)-1).factorization 2 =
      N.factorization 2+(N-2).factorization 2+t.factorization 2 := by
  have h1x : 1 < N-1 := by omega
  have hnot : ¬ 2 ∣ N-1 := by
    obtain ⟨k,hk⟩ := he
    omega
  have hne : 2*t ≠ 0 := by omega
  have hEven : Even (2*t) := ⟨t, by omega⟩
  have h := Nat.multiplicity_pow_two_sub_one h1x hnot hne hEven
  simp only [Nat.multiplicity_eq_factorization Nat.prime_two] at h
  have hplus : N-1+1=N := by omega
  have hminus : N-1-1=N-2 := by omega
  rw [hplus,hminus,Nat.factorization_mul (by decide : (2:ℕ)≠0) ht,
    Finsupp.add_apply,Nat.Prime.factorization_self Nat.prime_two] at h
  omega

theorem root_even_lte_odd (N p t : ℕ)
    (hp : Nat.Prime p) (hN : 4 ≤ N) (hpodd : Odd p)
    (hdiv : p ∣ N) (ht : t ≠ 0) :
    ((N-1)^(2*t)-1).factorization p =
      N.factorization p+t.factorization p := by
  let _ : Fact (Nat.Prime p) := ⟨hp⟩
  let R := (N-1)^2
  have hR : R-1=N*(N-2) := root_square_identity_nat N hN
  have hRpos : 1<R := by
    dsimp [R]
    have h : 3≤N-1 := by omega
    nlinarith
  have hRdiv : p ∣ R-1 := by
    rw [hR]
    exact dvd_mul_of_dvd_left hdiv (N-2)
  have hnR : ¬ p ∣ R := by
    intro hd
    have hh := Nat.dvd_sub hd hRdiv
    have heq : R-(R-1)=1 := by omega
    rw [heq] at hh
    exact hp.ne_one (Nat.dvd_one.mp hh)
  have hnot : ¬ p ∣ N-2 := by
    intro hd
    have hh := Nat.dvd_sub hdiv hd
    have heq : N-(N-2)=2 := by omega
    rw [heq] at hh
    have hp2 := Nat.le_of_dvd (by decide : 0 < (2:ℕ)) hh
    have hpge := hp.two_le
    obtain ⟨k,hk⟩ := hpodd
    omega
  have h := Nat.multiplicity_pow_sub_pow (x := R) (y := 1)
    hpodd hRpos hRdiv hnR ht
  simp only [one_pow,Nat.multiplicity_eq_factorization hp] at h
  rw [hR,Nat.factorization_mul (by omega : N≠0) (by omega : N-2≠0),
    Finsupp.add_apply,Nat.factorization_eq_zero_of_not_dvd hnot,add_zero] at h
  simpa only [R, ← pow_mul] using h

theorem all_powers_divide_zero (N a : ℕ) (hN : 2 ≤ N)
    (h : ∀ m : ℕ, N^m ∣ a) : a = 0 := by
  have hg (k : ℕ) : k+1 ≤ N^k := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [pow_succ]
      calc
        k+1+1 ≤ (k+1)*2 := by omega
        _ ≤ N^k*N := Nat.mul_le_mul ih hN
  by_contra hn
  have hh := Nat.le_of_dvd (Nat.pos_of_ne_zero hn) (h a)
  have hlarge := hg a
  omega

#print axioms root_square_identity_nat
#print axioms root_even_lte_two
#print axioms root_even_lte_odd
#print axioms all_powers_divide_zero
end SanchezLiftingAudit


namespace SanchezSeparationAudit
open scoped BigOperators
open SanchezPendingAudit

/- Half-index coordinates: anchor a denotes the odd integer 2*a+1.
   The premises record exact row products, odd factors, and a maximizer
   for each column. No assertion of existence of a genuine closed support. -/
theorem shared_gap_bound (N a b P D : ℕ)
    (hP : 0 < P) (hodd : Odd P) (hab : a ≠ b)
    (ha : a ≤ D) (hb : b ≤ D)
    (hNa : 2*a+1 ≤ N) (hNb : 2*b+1 ≤ N)
    (hda : P ∣ N-(2*a+1)) (hdb : P ∣ N-(2*b+1)) :
    P ≤ D := by
  obtain ⟨t,ht⟩ := hodd
  have ht' : (P:ℤ) = 2*(t:ℤ)+1 := by exact_mod_cast ht
  have hd1 : (P:ℤ) ∣ (N:ℤ)-(2*(a:ℤ)+1) := by
    have hh : (P:ℤ) ∣ ((N-(2*a+1):ℕ):ℤ) := by exact_mod_cast hda
    push_cast [Nat.cast_sub hNa] at hh
    exact hh
  have hd2 : (P:ℤ) ∣ (N:ℤ)-(2*(b:ℤ)+1) := by
    have hh : (P:ℤ) ∣ ((N-(2*b+1):ℕ):ℤ) := by exact_mod_cast hdb
    push_cast [Nat.cast_sub hNb] at hh
    exact hh
  have hpos : (0:ℤ) < P := by exact_mod_cast hP
  have hbound : (P:ℤ) ≤ D := by
    rcases lt_or_gt_of_ne hab with hlt | hgt
    · have hlt' : (a:ℤ) < b := by exact_mod_cast hlt
      have hb' : (b:ℤ) ≤ D := by exact_mod_cast hb
      exact shared_power_bound P (2*(a:ℤ)+1) (2*(b:ℤ)+1) N
        ((b:ℤ)-a) t D hpos ht' hd1 hd2 (by ring) (by linarith) (by linarith)
    · have hgt' : (b:ℤ) < a := by exact_mod_cast hgt
      have ha' : (a:ℤ) ≤ D := by exact_mod_cast ha
      exact shared_power_bound P (2*(b:ℤ)+1) (2*(a:ℤ)+1) N
        ((a:ℤ)-b) t D hpos ht' hd2 hd1 (by ring) (by linarith) (by linarith)
  exact_mod_cast hbound

theorem unselected_row_bound (A R : Finset ℕ) (N D : ℕ)
    (w : ℕ → ℕ → ℕ) (pick : ℕ → ℕ)
    (hcard : R.card < A.card)
    (hA : ∀ a ∈ A, a ≤ D ∧ 2*a+1 ≤ N)
    (hpick : ∀ r ∈ R, pick r ∈ A)
    (hpos : ∀ a ∈ A, ∀ r ∈ R, 0 < w a r)
    (hodd : ∀ a ∈ A, ∀ r ∈ R, Odd (w a r))
    (hdvd : ∀ a ∈ A, ∀ r ∈ R, w a r ∣ N-(2*a+1))
    (hmax : ∀ a ∈ A, ∀ r ∈ R, w a r ∣ w (pick r) r)
    (hprod : ∀ a ∈ A, ∏ r ∈ R, w a r = N-(2*a+1)) :
    ∃ a ∈ A, a ∉ R.image pick ∧
      (∀ r ∈ R, w a r ≤ D) ∧ N-(2*a+1) ≤ D^R.card := by
  obtain ⟨a,ha,hnot⟩ := pigeonhole_unselected A R pick hcard
  have hw : ∀ r ∈ R, w a r ≤ D := by
    intro r hr
    have hne : a ≠ pick r := by
      intro he
      apply hnot
      exact Finset.mem_image.mpr ⟨r,hr,he.symm⟩
    exact shared_gap_bound N a (pick r) (w a r) D
      (hpos a ha r hr) (hodd a ha r hr) hne
      (hA a ha).1 (hA (pick r) (hpick r hr)).1
      (hA a ha).2 (hA (pick r) (hpick r hr)).2
      (hdvd a ha r hr) (dvd_trans (hmax a ha r hr)
        (hdvd (pick r) (hpick r hr) r hr))
  refine ⟨a,ha,hnot,hw,?_⟩
  rw [← hprod a ha]
  exact bounded_products R (w a) D hw

theorem separation_excludes_large_power_cover (A R : Finset ℕ) (N D : ℕ)
    (w : ℕ → ℕ → ℕ) (pick : ℕ → ℕ)
    (hcard : R.card < A.card)
    (hA : ∀ a ∈ A, a ≤ D ∧ 2*a+1 ≤ N)
    (hpick : ∀ r ∈ R, pick r ∈ A)
    (hpos : ∀ a ∈ A, ∀ r ∈ R, 0 < w a r)
    (hodd : ∀ a ∈ A, ∀ r ∈ R, Odd (w a r))
    (hdvd : ∀ a ∈ A, ∀ r ∈ R, w a r ∣ N-(2*a+1))
    (hmax : ∀ a ∈ A, ∀ r ∈ R, w a r ∣ w (pick r) r)
    (hprod : ∀ a ∈ A, ∏ r ∈ R, w a r = N-(2*a+1))
    (hlarge : ∀ a ∈ A, ∃ r ∈ R, D < w a r) : False := by
  obtain ⟨a,ha,_,hw,_⟩ :=
    unselected_row_bound A R N D w pick hcard hA hpick hpos hodd hdvd hmax hprod
  obtain ⟨r,hr,hlt⟩ := hlarge a ha
  exact (not_lt_of_ge (hw r hr)) hlt

/- Exact two-row separation: no two distinct nearby odd products can
   divide one another. This requires neither primality nor a graph model. -/
theorem nearby_odd_products_antichain (x y : ℕ)
    (_hx : 0 < x) (hxy : x < y) (hyodd : Odd y)
    (hnear : y < 3*x) : ¬ x ∣ y := by
  intro hd
  obtain ⟨k,hk⟩ := hd
  have hk1 : 1 < k := by
    by_contra! h
    have hh := Nat.mul_le_mul_left x h
    omega
  have hk3 : 3 ≤ k := by
    by_contra! h
    have he : k = 2 := by omega
    obtain ⟨z,hz⟩ := hyodd
    rw [he] at hk
    omega
  have hh := Nat.mul_le_mul_left x hk3
  omega

#print axioms shared_gap_bound
#print axioms unselected_row_bound
#print axioms separation_excludes_large_power_cover
#print axioms nearby_odd_products_antichain
end SanchezSeparationAudit


namespace SanchezExactSeparation
open scoped BigOperators
open SanchezSeparationAudit SanchezSmallClosureAudit

theorem exact_supported_product (n : ℕ) (R : Finset ℕ)
    (hn : n ≠ 0) (hs : SupportedOn n R) :
    (∏ r ∈ R, r^n.factorization r) = n := by
  have hsub : n.primeFactors ⊆ R := by
    intro r hr
    exact hs r (Nat.prime_of_mem_primeFactors hr) (Nat.dvd_of_mem_primeFactors hr)
  calc
    (∏ r ∈ R, r^n.factorization r) =
        ∏ r ∈ n.primeFactors, r^n.factorization r := by
      symm
      apply Finset.prod_subset hsub
      intro r _ hr
      have hz : n.factorization r = 0 := by
        exact Finsupp.notMem_support_iff.mp hr
      simp [hz]
    _ = n := (Nat.prod_primeFactors_pow_factorization hn).symm

theorem exact_support_separation (A R : Finset ℕ) (N D : ℕ)
    (hcard : R.card < A.card)
    (hA : ∀ a ∈ A, a ≤ D ∧ 2*a+1 < N)
    (hR : ∀ r ∈ R, Nat.Prime r ∧ Odd r)
    (hs : ∀ a ∈ A, SupportedOn (N-(2*a+1)) R) :
    ∃ a ∈ A, (∀ r ∈ R, r^(N-(2*a+1)).factorization r ≤ D) ∧
      N-(2*a+1) ≤ D^R.card := by
  classical
  have hne : A.Nonempty := Finset.card_pos.mp (by omega)
  let w (a r : ℕ) := r^(N-(2*a+1)).factorization r
  have hchoose : ∀ r : ℕ, ∃ b ∈ A, ∀ a ∈ A,
      (N-(2*a+1)).factorization r ≤ (N-(2*b+1)).factorization r :=
    fun r => Finset.exists_max_image A (fun a => (N-(2*a+1)).factorization r) hne
  choose pick hmem hmax using hchoose
  have hpick : ∀ r ∈ R, pick r ∈ A := fun r _ => hmem r
  have hA' : ∀ a ∈ A, a ≤ D ∧ 2*a+1 ≤ N :=
    fun a ha => ⟨(hA a ha).1, le_of_lt (hA a ha).2⟩
  have hpos : ∀ a ∈ A, ∀ r ∈ R, 0 < w a r := by
    intro a _ r hr
    exact pow_pos (hR r hr).1.pos _
  have hodd : ∀ a ∈ A, ∀ r ∈ R, Odd (w a r) := by
    intro a _ r hr
    exact (hR r hr).2.pow
  have hdvd : ∀ a ∈ A, ∀ r ∈ R, w a r ∣ N-(2*a+1) := by
    intro a ha r hr
    exact ((hR r hr).1.pow_dvd_iff_le_factorization (by have := (hA a ha).2; omega)).mpr le_rfl
  have hdiv : ∀ a ∈ A, ∀ r ∈ R, w a r ∣ w (pick r) r := by
    intro a ha r _
    exact pow_dvd_pow r (hmax r a ha)
  have hprod : ∀ a ∈ A, ∏ r ∈ R, w a r = N-(2*a+1) := by
    intro a ha
    exact exact_supported_product _ R (by have := (hA a ha).2; omega) (hs a ha)
  obtain ⟨a,ha,_,hw,hbound⟩ :=
    unselected_row_bound A R N D w pick hcard hA' hpick hpos hodd hdvd hdiv hprod
  exact ⟨a,ha,hw,hbound⟩

theorem exact_support_exclusion (A R : Finset ℕ) (N D : ℕ)
    (hcard : R.card < A.card)
    (hA : ∀ a ∈ A, a ≤ D ∧ 2*a+1 < N)
    (hR : ∀ r ∈ R, Nat.Prime r ∧ Odd r)
    (hs : ∀ a ∈ A, SupportedOn (N-(2*a+1)) R)
    (hsize : D^R.card < N-(2*D+1)) : False := by
  obtain ⟨a,ha,_,hw⟩ := exact_support_separation A R N D hcard hA hR hs
  have h := (hA a ha).1
  omega

#print axioms exact_supported_product
#print axioms exact_support_separation
#print axioms exact_support_exclusion
end SanchezExactSeparation


namespace SanchezClosureSeparation
open SanchezSmallClosureAudit SanchezExactSeparation

theorem closed_support_separation (S : Finset ℕ) (N D : ℕ)
    (hN : 2*D+1 < N)
    (hS : ∀ p ∈ S, Nat.Prime p ∧ Odd p ∧ 3 ≤ p ∧ p ≤ 2*D+1)
    (hroot : SupportedOn (N-1) S)
    (hclosed : ∀ p ∈ S, SupportedOn (N-p) S) :
    ∃ a ∈ insert 1 S, (∀ r ∈ S, r^(N-a).factorization r ≤ D) ∧
      N-a ≤ D^S.card := by
  let f (p : ℕ) := (p-1)/2
  have hf : ∀ p ∈ S, 2*f p+1=p := by
    intro p hp
    obtain ⟨k,hk⟩ := (hS p hp).2.1
    dsimp [f]
    omega
  have hi : Set.InjOn f (↑S : Set ℕ) := by
    intro p hp q hq h
    have h1 := hf p hp
    have h2 := hf q hq
    omega
  let A := insert 0 (S.image f)
  have hnot : 0 ∉ S.image f := by
    intro h
    obtain ⟨p,hp,he⟩ := Finset.mem_image.mp h
    have h1 := hf p hp
    have h2 := (hS p hp).2.2.1
    omega
  have hc : S.card < A.card := by
    dsimp [A]
    rw [Finset.card_insert_of_notMem hnot, Finset.card_image_of_injOn hi]
    omega
  have hA0 : ∀ a ∈ A, 2*a+1 ∈ insert 1 S := by
    intro a ha
    change a ∈ insert 0 (S.image f) at ha
    rcases Finset.mem_insert.mp ha with h | h
    · simp [h]
    · obtain ⟨p,hp,he⟩ := Finset.mem_image.mp h
      have hh := hf p hp
      rw [← he, hh]
      exact Finset.mem_insert_of_mem hp
  have hA : ∀ a ∈ A, a ≤ D ∧ 2*a+1 < N := by
    intro a ha
    have hm := Finset.mem_insert.mp (hA0 a ha)
    rcases hm with he | hp
    · omega
    · have h := (hS (2*a+1) hp).2.2.2
      omega
  have hs : ∀ a ∈ A, SupportedOn (N-(2*a+1)) S := by
    intro a ha
    rcases Finset.mem_insert.mp (hA0 a ha) with he | hp
    · rw [he]
      exact hroot
    · exact hclosed _ hp
  obtain ⟨a,ha,hw,hb⟩ := exact_support_separation A S N D hc hA
    (fun p hp => ⟨(hS p hp).1,(hS p hp).2.1⟩) hs
  exact ⟨2*a+1,hA0 a ha,hw,hb⟩

theorem closed_support_size_exclusion (S : Finset ℕ) (N D : ℕ)
    (hN : 2*D+1 < N)
    (hS : ∀ p ∈ S, Nat.Prime p ∧ Odd p ∧ 3 ≤ p ∧ p ≤ 2*D+1)
    (hroot : SupportedOn (N-1) S)
    (hclosed : ∀ p ∈ S, SupportedOn (N-p) S)
    (hsize : D^S.card < N-(2*D+1)) : False := by
  obtain ⟨a,ha,_,hb⟩ := closed_support_separation S N D hN hS hroot hclosed
  rcases Finset.mem_insert.mp ha with he | hp
  · omega
  · have h := (hS a hp).2.2.2
    omega

#print axioms closed_support_separation
#print axioms closed_support_size_exclusion
end SanchezClosureSeparation


namespace SanchezAnchoredBoundaryAudit

/- Boundary correction: congruence coincidence does not imply equality of
the finite quadratic filters. These are exact local lemmas, not coverage. -/
theorem divisor_reflection (p q r : ℕ) (hN : r ∣ p+q) :
    r ∣ p ↔ r ∣ q := by
  constructor
  · intro hp
    have hh := Nat.dvd_sub hN hp
    simpa using hh
  · intro hq
    have hh := Nat.dvd_sub hN hq
    simpa using hh

theorem divisor_direct_subset_reflected (p q r : ℕ)
    (hpq : p ≤ q) (hN : r ∣ p+q)
    (hp : r ∣ p ∧ r*r ≤ p) : r ∣ q ∧ r*r ≤ q :=
  ⟨(divisor_reflection p q r hN).mp hp.1, le_trans hp.2 hpq⟩

theorem distinct_prime_pair_coprime (p q : ℕ) (hp : Nat.Prime p)
    (hq : Nat.Prime q) (hne : p ≠ q) :
    Nat.Coprime p (p+q) ∧ Nat.Coprime q (p+q) := by
  constructor
  · apply hp.coprime_iff_not_dvd.mpr
    intro hd
    have hqdiv : p ∣ q := (divisor_reflection p q p hd).mp (dvd_refl p)
    exact hne ((Nat.prime_dvd_prime_iff_eq hp hq).mp hqdiv)
  · apply hq.coprime_iff_not_dvd.mpr
    intro hd
    have hpdiv : q ∣ p := (divisor_reflection p q q hd).mpr (dvd_refl q)
    exact hne ((Nat.prime_dvd_prime_iff_eq hq hp).mp hpdiv).symm

theorem boundary_fixture_50 :
    (49:ℕ)=7^2 ∧ (25:ℕ)=5^2 ∧
    (∀ a : ℕ, a ≤ 10 → ¬ (5 ∣ 3+2*a ∧ 25 ≤ 3+2*a)) ∧
    (∀ a : ℕ, a ≤ 10 →
      (5 ∣ 47-2*a ∧ 25 ≤ 47-2*a ↔ a=1 ∨ a=6)) := by
  refine ⟨by decide,by decide,?_,?_⟩
  · intro a ha h
    omega
  · intro a ha
    interval_cases a <;> decide

theorem unique_large_factor (n p q : ℕ) (hn : 0 < n)
    (hp : Nat.Prime p) (hq : Nat.Prime q)
    (hps : n < p*p) (hqs : n < q*q)
    (hpd : p ∣ n) (hqd : q ∣ n) : p=q := by
  by_contra hne
  have hd := Nat.Prime.dvd_mul_of_dvd_ne hne hp hq hpd hqd
  have hle := Nat.le_of_dvd hn hd
  rcases le_total p q with h | h
  · have hm := Nat.mul_le_mul_left p h
    omega
  · have hm := Nat.mul_le_mul_right q h
    omega

theorem large_factor_small_cofactor (n r c : ℕ)
    (h : n=r*c) (hr : n < r*r) : c<r ∧ c*c≤n := by
  have hc : c<r := by
    by_contra! hle
    have hm := Nat.mul_le_mul_left r hle
    omega
  have hm := Nat.mul_le_mul_right c (le_of_lt hc)
  exact ⟨hc, by omega⟩

theorem two_cycle_product_bound (N p q u v : ℕ)
    (hp : Nat.Prime p) (hq : Nat.Prime q) (hne : p ≠ q)
    (hv : 0 < v)
    (h1 : N = p+(2*u+1)*q) (h2 : N = q+(2*v+1)*p) :
    2*p*q+p+q ≤ N := by
  have he : u*q = v*p := by nlinarith only [h1,h2]
  have hdiv : q ∣ v*p := by
    rw [← he]
    exact ⟨u, by ring⟩
  have hvd : q ∣ v := by
    rcases hq.dvd_mul.mp hdiv with hd | hd
    · exact hd
    · exact False.elim (hne ((Nat.prime_dvd_prime_iff_eq hq hp).mp hd).symm)
  have hqv := Nat.le_of_dvd hv hvd
  have hm := Nat.mul_le_mul_right p (show 2*q+1 ≤ 2*v+1 by omega)
  nlinarith only [h2,hm]

theorem large_three_cycle_fixture :
    (136:ℕ)-1=3^3*5 ∧ 136/2=4*17 ∧
    Nat.Prime 13 ∧ Nat.Prime 41 ∧ Nat.Prime 19 ∧
    135<13^2 ∧ 135<41^2 ∧ 135<19^2 ∧
    136-13=3*41 ∧ 136-41=5*19 ∧ 136-19=9*13 ∧
    136-3=7*19 ∧ Nat.Prime 5 ∧ Nat.Prime 131 ∧ 5+131=136 := by
  norm_num

#print axioms divisor_reflection
#print axioms divisor_direct_subset_reflected
#print axioms distinct_prime_pair_coprime
#print axioms boundary_fixture_50
#print axioms unique_large_factor
#print axioms large_factor_small_cofactor
#print axioms two_cycle_product_bound
#print axioms large_three_cycle_fixture
end SanchezAnchoredBoundaryAudit


namespace SanchezSmallCoreAudit
open SanchezPendingAudit SanchezAnchoredBoundaryAudit

def LargeStep {X : Type*} (E : X → X → Prop) (C : Set X) (a b : X) : Prop :=
  E a b ∧ b ∉ C

def Transfer {X : Type*} (E : X → X → Prop) (C : Set X) (a b : X) : Prop :=
  ∃ x : X, Walk (LargeStep E C) a x ∧ E x b ∧ b ∈ C

theorem large_path_expansion {X : Type*} (E : X → X → Prop) (C : Set X)
    (root a b : X) (ha : Walk E root a) (hb : Walk (LargeStep E C) a b) :
    Walk E root b := by
  induction hb with
  | start => exact ha
  | @step x y _ hxy ih => exact Walk.step ih hxy.1

theorem transfer_walk_expansion {X : Type*} (E : X → X → Prop) (C : Set X)
    (root a : X) (ha : Walk (Transfer E C) root a) : Walk E root a := by
  induction ha with
  | start => exact Walk.start
  | @step x y _ hxy ih =>
    obtain ⟨z,hz,he,_⟩ := hxy
    exact Walk.step (large_path_expansion E C root x z ih hz) he

theorem small_core_decomposition {X : Type*} (E : X → X → Prop) (C : Set X)
    (root v : X) (hr : root ∈ C) (hv : Walk E root v) :
    ∃ a ∈ C, Walk (Transfer E C) root a ∧ Walk (LargeStep E C) a v := by
  induction hv with
  | start => exact ⟨root,hr,Walk.start,Walk.start⟩
  | @step x y _ hxy ih =>
    obtain ⟨a,ha,hw,hl⟩ := ih
    by_cases hy : y ∈ C
    · exact ⟨y,hy,Walk.step hw ⟨x,hl,hxy,hy⟩,Walk.start⟩
    · exact ⟨a,ha,hw,Walk.step hl ⟨hxy,hy⟩⟩

theorem exact_core_terminal_equivalence {X : Type*} (E : X → X → Prop)
    (C T : Set X) (root : X) (hr : root ∈ C) :
    (∃ v ∈ T, Walk E root v) ↔
      ∃ a ∈ C, Walk (Transfer E C) root a ∧
        ∃ v ∈ T, Walk (LargeStep E C) a v := by
  constructor
  · intro h
    obtain ⟨v,hv,hw⟩ := h
    obtain ⟨a,ha,hc,hl⟩ := small_core_decomposition E C root v hr hw
    exact ⟨a,ha,hc,v,hv,hl⟩
  · intro h
    obtain ⟨a,_,hc,v,hv,hl⟩ := h
    exact ⟨v,hv,large_path_expansion E C root a v
      (transfer_walk_expansion E C root a hc) hl⟩

theorem unique_large_successor (N a p q : ℕ) (ha : 1 ≤ a) (haN : a < N)
    (hp : Nat.Prime p) (hq : Nat.Prime q)
    (hps : N-1 < p*p) (hqs : N-1 < q*q)
    (hpd : p ∣ N-a) (hqd : q ∣ N-a) : p=q :=
  unique_large_factor (N-a) p q (by omega) hp hq (by omega) (by omega) hpd hqd

#print axioms large_path_expansion
#print axioms transfer_walk_expansion
#print axioms small_core_decomposition
#print axioms exact_core_terminal_equivalence
#print axioms unique_large_successor
end SanchezSmallCoreAudit


namespace SanchezAffinePathAudit
open scoped BigOperators

/- A large-factor chain has N = x_i + c_i*x_(i+1), with odd c_i>=3.
   Equal cofactor words force exact separation of different starting labels. -/
theorem cofactor_word_difference {R : Type*} [CommRing R] (N : R)
    (x y c : ℕ → R) (k : ℕ)
    (hx : ∀ i < k, x i + c i * x (i+1) = N)
    (hy : ∀ i < k, y i + c i * y (i+1) = N) :
    x 0 - y 0 = (-1:R)^k * (∏ i ∈ Finset.range k, c i) * (x k-y k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have he := ih (fun i hi => hx i (by omega)) (fun i hi => hy i (by omega))
    have hstep : x k-y k = -c k * (x (k+1)-y (k+1)) := by
      calc
        x k-y k = (x k+c k*x (k+1))-(y k+c k*y (k+1))-
            c k*(x (k+1)-y (k+1)) := by ring
        _ = -c k*(x (k+1)-y (k+1)) := by rw [hx k (by omega),hy k (by omega)]; ring
    rw [he,Finset.prod_range_succ,pow_succ,hstep]
    ring

theorem cycle_cofactor_congruence {R : Type*} [CommRing R]
    (x c : ℕ → R) (k : ℕ)
    (hx : ∀ i < k, x i + c i * x (i+1) = 0)
    (hcycle : x k=x 0) (t : R) (ht : x 0*t=1) :
    (-1:R)^k * (∏ i ∈ Finset.range k, c i)=1 := by
  have he := cofactor_word_difference (0:R) x (fun _ => 0) c k hx (by simp)
  simp only [sub_zero] at he
  rw [hcycle] at he
  calc
    (-1:R)^k * (∏ i ∈ Finset.range k, c i) =
        ((-1:R)^k * (∏ i ∈ Finset.range k, c i))*(x 0*t) := by rw [ht,mul_one]
    _ = x 0*t := by rw [← mul_assoc,← he]
    _ = 1 := ht

theorem word_product_divides_start_difference (N : ℤ)
    (x y c : ℕ → ℤ) (k : ℕ)
    (hx : ∀ i < k, x i + c i*x (i+1)=N)
    (hy : ∀ i < k, y i + c i*y (i+1)=N) :
    (∏ i ∈ Finset.range k,c i) ∣ x 0-y 0 := by
  refine ⟨(-1:ℤ)^k*(x k-y k),?_⟩
  rw [cofactor_word_difference N x y c k hx hy]
  ring

#print axioms cofactor_word_difference
#print axioms cycle_cofactor_congruence
#print axioms word_product_divides_start_difference
end SanchezAffinePathAudit


namespace SanchezCoreEscapeAudit
open SanchezSmallClosureAudit

theorem small_factor_of_composite (N n : ℕ) (S K : Finset ℕ)
    (hn : 2 ≤ n) (hnN : n ≤ N-1) (hnprime : ¬ Nat.Prime n)
    (hs : SupportedOn n S)
    (hK : ∀ p ∈ S, p*p ≤ N-1 → p ∈ K) :
    ∃ p ∈ K, p ∣ n := by
  let p := n.minFac
  have hp : Nat.Prime p := Nat.minFac_prime (by omega : n ≠ 1)
  have hd : p ∣ n := Nat.minFac_dvd n
  have hsq : p*p ≤ n := by
    simpa [p,pow_two] using Nat.minFac_sq_le_self (by omega : 0<n) hnprime
  exact ⟨p,hK p (hs p hp hd) (le_trans hsq hnN),hd⟩

theorem two_step_core_escape (N a w : ℕ) (S K : Finset ℕ)
    (hclosed : ∀ p ∈ S, ¬ Nat.Prime (N-p) ∧ SupportedOn (N-p) S)
    (hK : ∀ p ∈ S, p*p ≤ N-1 → p ∈ K)
    (ha : a ∈ S) (hw : 2 ≤ w) (hwN : w+1 < N)
    (hd : w ∣ N-a)
    (havoid : ∀ p ∈ K, ¬ p ∣ w)
    (havoid2 : ∀ p ∈ K, ¬ p ∣ N-w) : False := by
  have hs : SupportedOn w S :=
    fun p hp hpdiv => (hclosed a ha).2 p hp (dvd_trans hpdiv hd)
  have hpw : Nat.Prime w := by
    by_contra hnp
    obtain ⟨p,hp,hdp⟩ := small_factor_of_composite N w S K hw (by omega) hnp hs hK
    exact havoid p hp hdp
  have hmem : w ∈ S := hs w hpw (dvd_refl w)
  obtain ⟨p,hp,hdp⟩ := small_factor_of_composite N (N-w) S K
    (by omega) (by omega) (hclosed w hmem).1 (hclosed w hmem).2 hK
  exact havoid2 p hp hdp

#print axioms small_factor_of_composite
#print axioms two_step_core_escape
end SanchezCoreEscapeAudit
