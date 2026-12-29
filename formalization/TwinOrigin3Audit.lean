import TwinOrigin3
import ThreeCaseIntersections

/-! Stage 12: exact structural extensions only.
No infinitude or universal coverage premise. -/
namespace TwinOrigin3Audit
open ThreeCaseSieve
open ThreeCaseIntersections

def excluded (r k : ℕ) : Prop :=
  Forbidden r (3*k-2) ∨ Forbidden r (3*k-1)

theorem no_double_divisor (r k : ℕ) (hr : 5 ≤ r) (hk : 1 ≤ k) :
    ¬ (r ∣ 6*k-1 ∧ r ∣ 6*k+1) := by
  rintro ⟨hl,hu⟩
  have hd := Nat.dvd_sub hu hl
  have he : 6*k+1-(6*k-1)=2 := by omega
  rw [he] at hd
  have := Nat.le_of_dvd (by decide : 0 < 2) hd
  omega

theorem plus_anchor (r : ℕ) (hr : 5 ≤ r) (hm : r % 6 = 1 ∨ r % 6 = 5) :
    6*((r^2-1)/6)+1 = r^2 := by
  have hs : r^2 % 6 = 1 := by
    rcases hm with h | h <;> simp [pow_two, Nat.mul_mod, h]
  have hb : 1 ≤ r^2 := by nlinarith
  omega

theorem plus_progression (r k : ℕ) (hr : 5 ≤ r)
    (hm : r % 6 = 1 ∨ r % 6 = 5) :
    (∃ t : ℕ, k = (r^2-1)/6+r*t) ↔
      (∃ t : ℕ, 6*k+1 = r^2+6*r*t) := by
  have ha := plus_anchor r hr hm
  constructor
  · rintro ⟨t,ht⟩
    exact ⟨t, by rw [ht]; nlinarith⟩
  · rintro ⟨t,ht⟩
    exact ⟨t, by nlinarith⟩

theorem minus_anchor (r : ℕ) (hr : 5 ≤ r) (hm : r % 6 = 1 ∨ r % 6 = 5) :
    6*((r*(r+(if r%6=5 then 2 else 4))+1)/6) =
      r*(r+(if r%6=5 then 2 else 4))+1 := by
  have hz : (r*(r+(if r%6=5 then 2 else 4))+1)%6=0 := by
    rcases hm with h | h <;> simp [h, Nat.add_mod, Nat.mul_mod]
  omega

theorem clipped_intersection {L U r t a b : ℕ} (hc : r.Coprime t)
    (hr : 0 < r) (ht : 0 < t) :
    ((Finset.Ico L U).filter (fun k => Nat.ModEq r k a ∧ Nat.ModEq t k b)).card =
    progressionCount L U (Nat.chineseRemainder hc a b).val (r*t) :=
  crt_interval_count hc hr ht

theorem finite_survivor (k : ℕ) (hk : 1 ≤ k) :
    (Nat.Prime (6*k-1) ∧ Nat.Prime (6*k+1)) ↔
    ∀ r, OddPrime r → r^2 ≤ 6*k+1 → ¬ excluded r k := by
  rw [TwinOrigin3.twin_iff_survives k hk]
  constructor
  · rintro ⟨hp,hq⟩ r hr _ h
    exact h.elim (hp r hr) (hq r hr)
  · intro h
    refine ⟨?_,?_⟩
    · intro r hr hf
      have hh := (TwinOrigin3.exclusion_exact k r hk hr).mp (Or.inl hf)
      have hs : r^2 ≤ 6*k+1 := by rcases hh with hh | hh <;> omega
      exact h r hr hs (Or.inl hf)
    · intro r hr hf
      have hh := (TwinOrigin3.exclusion_exact k r hk hr).mp (Or.inr hf)
      have hs : r^2 ≤ 6*k+1 := by rcases hh with hh | hh <;> omega
      exact h r hr hs (Or.inr hf)

theorem residual_iff (k : ℕ) (hk : 1 ≤ k) :
    ThreeCaseCoverage.Residual (12*k) ↔ ¬ Nat.Prime (12*k-1) := by
  have hc : ¬ Nat.Prime (6*k) := by
    intro hp
    have hd : 2 ∣ 6*k := ⟨3*k, by omega⟩
    rcases hp.eq_one_or_self_of_dvd 2 hd with h | h <;> omega
  have he : 12*k/2=6*k := by omega
  unfold ThreeCaseCoverage.Residual ThreeCaseCoverage.InDomain
  rw [he]
  have h4 : 4 ≤ 12*k := by omega
  have h2 : (12*k)%2=0 := by omega
  simp [h4,h2,hc]

theorem twin_case_three (k : ℕ) (hk : 1 ≤ k)
    (hp : Nat.Prime (6*k-1)) (hq : Nat.Prime (6*k+1)) :
    ThreeCaseCoverage.CaseThree (12*k) :=
  ThreeCaseCoverage.reflected_pair_of_sum _ _ _ hp hq (by omega) (by omega)

def wheelOK (r k : ℕ) : Prop := ¬ r ∣ 6*k-1 ∧ ¬ r ∣ 6*k+1

theorem wheel_period (r k w : ℕ) (hk : 1 ≤ k) (hw : r ∣ w) :
    wheelOK r (k+w) ↔ wheelOK r k := by
  have h1 : 6*(k+w)-1=(6*k-1)+6*w := by omega
  have h2 : 6*(k+w)+1=(6*k+1)+6*w := by omega
  have hd : r ∣ 6*w := dvd_mul_of_dvd_right hw 6
  unfold wheelOK
  rw [h1,h2]
  constructor
  · rintro ⟨ha,hb⟩
    exact ⟨fun h => ha (dvd_add h hd),fun h => hb (dvd_add h hd)⟩
  · rintro ⟨ha,hb⟩
    refine ⟨?_,?_⟩
    · intro h
      have hh := Nat.dvd_sub h hd
      exact ha (by simpa using hh)
    · intro h
      have hh := Nat.dvd_sub h hd
      exact hb (by simpa using hh)

#print axioms no_double_divisor
#print axioms plus_anchor
#print axioms plus_progression
#print axioms minus_anchor
#print axioms clipped_intersection
#print axioms finite_survivor
#print axioms residual_iff
#print axioms twin_case_three
#print axioms wheel_period
end TwinOrigin3Audit
