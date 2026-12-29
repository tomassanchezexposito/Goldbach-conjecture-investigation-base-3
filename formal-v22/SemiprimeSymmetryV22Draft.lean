import Mathlib

/- UNCOMPILED DRAFT — not certified. Requires pinned Lean 4.36.0 and Mathlib. -/

/-! Mathematical specification of the Sánchez symmetric semiprime factorization v2.
This is not a refinement proof of the JavaScript implementation. -/
namespace SanchezSemiprimeV22Draft

def T (k : ℕ) : ℕ := 2 * (k * k)

theorem additive_step (k : ℕ) : T (k + 1) = T k + 4*k + 2 := by
  unfold T
  ring

theorem odd_coordinates (p q : ℕ) (hp : 3 ≤ p) (hpodd : p % 2 = 1)
    (hqodd : q % 2 = 1) (hpq : p ≤ q) :
    ∃ a d : ℕ, p = 3 + 2*a ∧ q = p + 2*d := by
  refine ⟨(p-3)/2, (q-p)/2, ?_, ?_⟩ <;> omega

theorem coordinate_product (a b : ℕ) :
    (3+2*a)*(3+2*b) = 9 + 6*(a+b) + 4*a*b := by ring

theorem symmetry (p d : ℕ) :
    2*(p+d) - 2*p = 2*(p+2*d) - 2*(p+d) ∧
    2*(p+d) - 2*p = 2*d := by omega

theorem factor_identity (p d : ℕ) :
    p*(p+2*d) + d*d = (p+d)*(p+d) := by ring

theorem additive_root_equivalence (M m d : ℕ) (h : M ≤ m*m) :
    T m - 2*M = T d ↔ m*m-M = d*d := by
  unfold T
  omega

theorem recover_of_square (M m d : ℕ) (h : M+d*d = m*m) (hd : d ≤ m) :
    (m-d)*(m+d) = M := by
  have he : m-d+d = m := by omega
  have hq : m-d+2*d = m+d := by omega
  have hf := factor_identity (m-d) d
  rw [he, hq] at hf
  omega

theorem exact_root_recovers (p d : ℕ) :
    Nat.sqrt ((p+d)*(p+d) - p*(p+2*d)) = d := by
  have h := factor_identity p d
  have he : (p+d)*(p+d) - p*(p+2*d) = d*d := by omega
  rw [he, Nat.sqrt_eq]

theorem midpoint_bounds (p d : ℕ) (hp : 3 ≤ p) :
    p*(p+2*d) ≤ (p+d)*(p+d) ∧ 6*(p+d) ≤ p*(p+2*d)+9 := by
  constructor
  · have h := factor_identity p d
    omega
  · obtain ⟨a, ha⟩ : ∃ a : ℕ, p = 3+a := ⟨p-3, by omega⟩
    subst p
    nlinarith [Nat.zero_le (a*a), Nat.zero_le (a*d)]

theorem square_mod_four (x : ℕ) :
    (x*x)%4 = if x%2=0 then 0 else 1 := by
  have h2 : x%2 = (x%4)%2 := by omega
  rw [Nat.mul_mod x x 4, h2]
  have hh : x%4=0 ∨ x%4=1 ∨ x%4=2 ∨ x%4=3 := by omega
  rcases hh with h|h|h|h <;> norm_num [h]

theorem midpoint_parity (M m d : ℕ) (h : M+d*d = m*m)
    (ho : (m+d)%2=1) :
    (M%4=1 ↔ m%2=1) ∧ (M%4=3 ↔ m%2=0) := by
  have hmod := Nat.add_mod M (d*d) 4
  rw [h, square_mod_four m, square_mod_four d] at hmod
  have hop : (m%2=1 ∧ d%2=0) ∨ (m%2=0 ∧ d%2=1) := by omega
  rcases hop with ⟨hm, hd⟩ | ⟨hm, hd⟩ <;> simp [hm, hd] at hmod ⊢ <;> omega

-- The finite wheel test uses the parity of the residue and the square congruence.
def WheelAllowed (w M m : ℕ) : Prop :=
  (m%w)%2 = (if M%4=1 then 1 else 0) ∧
  ∃ r : ℕ, r<w ∧ r%2=(if M%4=1 then 0 else 1) ∧
    Nat.ModEq w ((m%w)*(m%w)) (M%w+r*r)

theorem wheel_preserves (w M m d : ℕ) (hw : w=4 ∨ w=60 ∨ w=420 ∨ w=4620 ∨ w=60060)
    (h : M+d*d = m*m) (ho : (m+d)%2=1) : WheelAllowed w M m := by
  have hwpos : 0<w := by omega
  have hmpar : (m%w)%2 = m%2 := by rcases hw with rfl|rfl|rfl|rfl|rfl <;> omega
  have hdpar : (d%w)%2 = d%2 := by rcases hw with rfl|rfl|rfl|rfl|rfl <;> omega
  have hp := midpoint_parity M m d h ho
  have hl := (Nat.mod_modEq m w).mul (Nat.mod_modEq m w)
  have hr := (Nat.mod_modEq M w).add ((Nat.mod_modEq d w).mul (Nat.mod_modEq d w))
  rw [h] at hr
  have hc : Nat.ModEq w ((m%w)*(m%w)) (M%w+(d%w)*(d%w)) := hl.trans hr.symm
  refine ⟨?_, d%w, Nat.mod_lt _ hwpos, ?_, hc⟩
  · rw [hmpar]
    by_cases he : M%4=1 <;> simp [he] <;> omega
  · rw [hdpar]
    by_cases he : M%4=1 <;> simp [he] <;> omega

-- A completeness witness for the mathematical search, before any resource limit.
theorem odd_pair_witness (p q : ℕ) (hp : 3 ≤ p) (hpodd : p%2=1)
    (hqodd : q%2=1) (hpq : p≤q) (w : ℕ) (hw : w=4 ∨ w=60 ∨ w=420 ∨ w=4620 ∨ w=60060) :
    ∃ m d : ℕ, p*q+d*d=m*m ∧ 6*m≤p*q+9 ∧
      m-d=p ∧ m+d=q ∧ T m-2*(p*q)=T d ∧
      Nat.sqrt (m*m-p*q)=d ∧ WheelAllowed w (p*q) m := by
  obtain ⟨a, d, _, hq⟩ := odd_coordinates p q hp hpodd hqodd hpq
  refine ⟨p+d, d, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · rw [hq]; exact factor_identity p d
  · rw [hq]; exact (midpoint_bounds p d hp).2
  · omega
  · omega
  · rw [hq]; apply (additive_root_equivalence _ _ _ (midpoint_bounds p d hp).1).2
    have h := factor_identity p d
    omega
  · rw [hq]; exact exact_root_recovers p d
  · apply wheel_preserves w (p*q) (p+d) d hw
    · rw [hq]; exact factor_identity p d
    · omega

-- Independent small concrete witnesses (kernel reduction, not a benchmark).
example : T 15 - 2*221 = T 2 := by decide
example : Nat.sqrt (15*15-221) = 2 := by
  exact exact_root_recovers 13 2
example : 13*17 = 221 := by decide
example : 101*1009 = 101909 := by decide
example : WheelAllowed 420 221 15 := by
  refine ⟨by decide, 2, by decide, by decide, by decide⟩

#print axioms additive_step
#print axioms odd_coordinates
#print axioms coordinate_product
#print axioms symmetry
#print axioms factor_identity
#print axioms additive_root_equivalence
#print axioms recover_of_square
#print axioms exact_root_recovers
#print axioms midpoint_bounds
#print axioms square_mod_four
#print axioms midpoint_parity
#print axioms wheel_preserves
#print axioms odd_pair_witness

/-! Additional refinement obligations for the mathematical model of the actual
v2 BigInt engine. These do not formalize ECMAScript evaluation or browser APIs. -/

def bitValueStep (v : ℕ) (bit : Bool) : ℕ :=
  if bit then v+v+1 else v+v

def bitTermStep (st : ℕ × ℕ) (bit : Bool) : ℕ × ℕ :=
  (bitValueStep st.1 bit, 4*st.2 + if bit then 8*st.1+2 else 0)

theorem bit_term_step (v : ℕ) (bit : Bool) :
    bitTermStep (v,T v) bit =
      (bitValueStep v bit, T (bitValueStep v bit)) := by
  cases bit <;> simp [bitTermStep, bitValueStep, T] <;> ring

theorem bit_term_fold (bits : List Bool) (v : ℕ) :
    bits.foldl bitTermStep (v,T v) =
      (bits.foldl bitValueStep v, T (bits.foldl bitValueStep v)) := by
  induction bits generalizing v with
  | nil => rfl
  | cons bit bits ih =>
    simp only [List.foldl_cons]
    rw [bit_term_step]
    exact ih _

theorem binary_mul_invariant (a b acc : ℕ) :
    acc+a*b =
      (acc + (if b%2=1 then a else 0))+(a+a)*(b/2) := by
  have he : b = 2*(b/2)+b%2 := by omega
  have hv : a*b = (a+a)*(b/2)+a*(b%2) := by
    calc
      a*b = a*(2*(b/2)+b%2) := congrArg (fun z : ℕ => a*z) he
      _ = (a+a)*(b/2)+a*(b%2) := by ring
  by_cases hb : b%2=1
  · simp [hb] at hv ⊢
    omega
  · have hz : b%2=0 := by omega
    simp [hb,hz] at hv ⊢
    omega

theorem newton_lower_bound (n s x : ℕ) (hx : 0 < x)
    (hs : s*s ≤ n) (h : s ≤ x) :
    s ≤ (x+n/x)/2 := by
  by_cases hbig : 2*s ≤ x
  · apply (Nat.le_div_iff_mul_le (by decide : 0 < 2)).2
    rw [Nat.mul_comm s 2]
    exact le_trans hbig (Nat.le_add_right x (n/x))
  · let a := 2*s-x
    let d := x-s
    have h1 : x=a+2*d := by dsimp [a,d]; omega
    have h2 : s=a+d := by dsimp [a,d]; omega
    have ha : a*x ≤ s*s := by
      calc
        a*x = a*(a+2*d) := congrArg (fun z : ℕ => a*z) h1
        _ ≤ (a+d)*(a+d) := by nlinarith [Nat.zero_le (d*d)]
        _ = s*s := by rw [← h2]
    have hd : a ≤ n/x := (Nat.le_div_iff_mul_le hx).2 (le_trans ha hs)
    dsimp [a] at hd
    omega

theorem newton_stop_exact (n s x : ℕ) (hx : 0 < x)
    (hs : n < (s+1)*(s+1)) (h : s ≤ x)
    (hstop : x ≤ (x+n/x)/2) : x=s := by
  have hdiv : x ≤ n/x := by omega
  have hmul : x*x ≤ n := (Nat.le_div_iff_mul_le hx).1 hdiv
  by_contra hne
  have hle : s+1 ≤ x := by omega
  have hsq : (s+1)*(s+1) ≤ x*x := Nat.mul_le_mul hle hle
  omega

theorem list_midpoint_residue (w p q : ℕ) (hw : w=4 ∨ w=60 ∨ w=420 ∨ w=4620 ∨ w=60060) :
    ((p+q)/2)%w = (((p%(2*w))+(q%(2*w)))/2)%w := by
  rcases hw with rfl|rfl|rfl|rfl|rfl <;> omega

theorem list_product_residue (w p q M : ℕ) (h : p*q=M) :
    Nat.ModEq (2*w) ((p%(2*w))*(q%(2*w))) M := by
  rw [← h]
  exact (Nat.mod_modEq p (2*w)).mul (Nat.mod_modEq q (2*w))

theorem next_same_block (w m n s : ℕ) (hw : w=4 ∨ w=60 ∨ w=420 ∨ w=4620 ∨ w=60060)
    (hs : s < w) (hr : m%w ≤ s) (hn : m ≤ n)
    (hlt : n < m+(s-m%w)) : m%w ≤ n%w ∧ n%w < s := by
  rcases hw with rfl|rfl|rfl|rfl|rfl <;> omega

theorem next_wrapped_block (w m n s : ℕ) (hw : w=4 ∨ w=60 ∨ w=420 ∨ w=4620 ∨ w=60060)
    (hs : s < w) (hn : m ≤ n) (hlt : n < m+(w-m%w)+s) :
    m%w ≤ n%w ∨ n%w < s := by
  rcases hw with rfl|rfl|rfl|rfl|rfl <;> omega

#print axioms bit_term_step
#print axioms bit_term_fold
#print axioms binary_mul_invariant
#print axioms newton_lower_bound
#print axioms newton_stop_exact
#print axioms list_midpoint_residue
#print axioms list_product_residue
#print axioms next_same_block
#print axioms next_wrapped_block


-- Mathematical admissibility of every additional square-residue filter.
theorem extra_filter_preserves (w M m d : ℕ) (hw : 0 < w)
    (h : M + d*d = m*m) :
    ∃ r : ℕ, r < w ∧ Nat.ModEq w ((m%w)*(m%w)) (M%w+r*r) := by
  have hl := (Nat.mod_modEq m w).mul (Nat.mod_modEq m w)
  have hr := (Nat.mod_modEq M w).add ((Nat.mod_modEq d w).mul (Nat.mod_modEq d w))
  rw [h] at hr
  exact ⟨d%w, Nat.mod_lt _ hw, hl.trans hr.symm⟩

-- Fixed periods w/gcd(w,2) of the extra filters on m = s + 2*k.
-- Kept as specification evidence only; segmentation is not being reintroduced.
theorem segment_period_9_16_13 (s k : ℕ) :
    (s+2*(k+9))%9 = (s+2*k)%9 ∧
    (s+2*(k+8))%16 = (s+2*k)%16 ∧
    (s+2*(k+13))%13 = (s+2*k)%13 := by
  omega

-- The exact bracket, not the floating-point seed, establishes the floor root.
theorem float_seed_bracket_exact (n a : ℕ)
    (hl : a*a ≤ n) (hu : n < (a+1)*(a+1)) : a = Nat.sqrt n := by
  exact Nat.eq_sqrt.mpr ⟨hl,hu⟩

def SupportedWheel (w : ℕ) : Prop :=
  w=4 ∨ w=60 ∨ w=420 ∨ w=4620 ∨ w=60060

-- On supported requested wheels, this is the same narrowing decision as the
-- JS descending loop. A negative signed span maps to 0 here, with the same result.
def effectiveWheel (requested span : ℕ) : ℕ :=
  if 60060 ≤ requested ∧ 60060 ≤ span then 60060
  else if 4620 ≤ requested ∧ 4620 ≤ span then 4620
  else if 420 ≤ requested ∧ 420 ≤ span then 420
  else if 60 ≤ requested ∧ 60 ≤ span then 60
  else 4

theorem effective_wheel_supported (requested span : ℕ) :
    SupportedWheel (effectiveWheel requested span) := by
  unfold effectiveWheel
  split_ifs <;> simp [SupportedWheel]

theorem adaptive_guard_preserves (requested span M m d : ℕ)
    (h : M+d*d=m*m) (ho : (m+d)%2=1) :
    WheelAllowed (effectiveWheel requested span) M m := by
  exact wheel_preserves _ M m d (effective_wheel_supported requested span) h ho

#print axioms extra_filter_preserves
#print axioms segment_period_9_16_13
#print axioms float_seed_bracket_exact
#print axioms effective_wheel_supported
#print axioms adaptive_guard_preserves

end SanchezSemiprimeV22Draft


/-! Independent exact result checker. This is a specification and certificate
checker, not a proof of ECMAScript semantics or of the Miller-Rabin routine. -/

namespace SanchezResultCertificateV22Draft

def ValidResult (M : ℕ) (pq : ℕ × ℕ) : Prop :=
  Nat.Prime pq.1 ∧ Nat.Prime pq.2 ∧ pq.1 ≤ pq.2 ∧ pq.1 * pq.2 = M

instance (M : ℕ) (pq : ℕ × ℕ) : Decidable (ValidResult M pq) := by
  unfold ValidResult
  infer_instance

def checkResult (M : ℕ) (pq : ℕ × ℕ) : Bool :=
  decide (ValidResult M pq)

theorem check_result_iff (M : ℕ) (pq : ℕ × ℕ) :
    checkResult M pq = true ↔ ValidResult M pq := by
  simp [checkResult]

def checkedSearch (M : ℕ) : List (ℕ × ℕ) → Option (ℕ × ℕ)
  | [] => none
  | x :: xs => if ValidResult M x then some x else checkedSearch M xs

theorem checked_search_sound (M : ℕ) (xs : List (ℕ × ℕ)) (y : ℕ × ℕ)
    (h : checkedSearch M xs = some y) : ValidResult M y := by
  induction xs with
  | nil => simp [checkedSearch] at h
  | cons x xs ih =>
    by_cases hx : ValidResult M x
    · simp [checkedSearch, hx] at h
      subst y
      exact hx
    · exact ih (by simpa [checkedSearch, hx] using h)

theorem checked_search_complete (M : ℕ) (xs : List (ℕ × ℕ)) (x : ℕ × ℕ)
    (hm : x ∈ xs) (hv : ValidResult M x) :
    ∃ y, checkedSearch M xs = some y := by
  induction xs with
  | nil => simp at hm
  | cons z zs ih =>
    by_cases hz : ValidResult M z
    · exact ⟨z, by simp [checkedSearch, hz]⟩
    · have hmem : x ∈ zs := by
        rcases List.mem_cons.mp hm with he | ht
        · subst x
          exact (hz hv).elim
        · exact ht
      obtain ⟨y, hy⟩ := ih hmem
      exact ⟨y, by simpa [checkedSearch, hz] using hy⟩

-- Pure state model of the proposed asynchronous-list epoch guard.
def commitList (selected completed : ℕ) (current incoming : List ℕ) : List ℕ :=
  if selected = completed then incoming else current

theorem stale_list_ignored (selected completed : ℕ) (current incoming : List ℕ)
    (h : selected ≠ completed) :
    commitList selected completed current incoming = current := by
  simp [commitList, h]

theorem latest_list_accepted (epoch : ℕ) (current incoming : List ℕ) :
    commitList epoch epoch current incoming = incoming := by
  simp [commitList]

example : ValidResult 221 (13, 17) := by norm_num [ValidResult]
example : ValidResult 101909 (101, 1009) := by norm_num [ValidResult]
example : ValidResult 49 (7, 7) := by norm_num [ValidResult]
example : ValidResult 4 (2, 2) := by norm_num [ValidResult]
example : commitList 2 1 [13,17] [3,5] = [13,17] := by decide

#print axioms check_result_iff
#print axioms checked_search_sound
#print axioms checked_search_complete
#print axioms stale_list_ignored
#print axioms latest_list_accepted
end SanchezResultCertificateV22Draft