import ThreeCaseIntersections
import Mathlib.NumberTheory.ArithmeticFunction.Liouville

/-! Stage 88: signed balance on genuine prime/semiprime survivors. -/
namespace ThreeCaseSignedBalance
open ThreeCaseSieve ThreeCaseIntersections
open scoped BigOperators

noncomputable def PP (N : ℕ) : ℕ := (LateClass N true true).card
noncomputable def PS (N : ℕ) : ℕ := (LateClass N true false).card
noncomputable def SP (N : ℕ) : ℕ := (LateClass N false true).card
noncomputable def SS (N : ℕ) : ℕ := (LateClass N false false).card
noncomputable def V (N : ℕ) : ℕ := (Late N).card
noncomputable def U (N : ℕ) : ℕ := 2 * PP N + PS N + SP N
noncomputable def Delta (N : ℕ) : ℤ := (PP N : ℤ) - (SS N : ℤ)

theorem pp_eq_R {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) : PP N = R N := by
  rw [PP, late_prime_prime hN he, ← cardinality_identity hN he]

theorem total_classes (N : ℕ) : V N = PP N + PS N + SP N + SS N :=
  late_cardinality N

theorem signed_balance (N : ℕ) : Delta N = (U N : ℤ) - (V N : ℤ) := by
  have h := total_classes N
  unfold Delta U
  omega

theorem signed_recovery {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    (R N : ℤ) = Delta N + (SS N : ℤ) := by
  have h := pp_eq_R hN he
  unfold Delta
  omega

theorem liouville_prime {p : ℕ} (hp : Nat.Prime p) :
    ArithmeticFunction.liouville p = -1 := by
  rw [ArithmeticFunction.liouville_apply hp.ne_zero,
    ArithmeticFunction.cardFactors_apply_prime hp]
  norm_num

theorem liouville_semiprime {n : ℕ} (hn : Semiprime n) :
    ArithmeticFunction.liouville n = 1 := by
  rcases hn with ⟨p,q,hp,hq,rfl⟩
  rw [ArithmeticFunction.liouville_apply_mul, liouville_prime hp, liouville_prime hq]
  norm_num

theorem liouville_endpoints {N a : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0)
    (ha : a ∈ Late N) :
    (ArithmeticFunction.liouville (C a) =
      if Nat.Prime (C a) then -1 else 1) ∧
    (ArithmeticFunction.liouville (C (S N-a)) =
      if Nat.Prime (C (S N-a)) then -1 else 1) := by
  have h := late_class_semantics hN he ha
  constructor
  · by_cases hp : Nat.Prime (C a)
    · simp [hp, liouville_prime hp]
    · simp [hp, liouville_semiprime (h.1.mp hp)]
  · by_cases hq : Nat.Prime (C (S N-a))
    · simp [hq, liouville_prime hq]
    · simp [hq, liouville_semiprime (h.2.mp hq)]

def score (N a : ℕ) : ℤ :=
  -(ArithmeticFunction.liouville (C a) + ArithmeticFunction.liouville (C (S N-a)))

theorem score_class_sum {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) (l r : Bool) :
    (∑ a ∈ LateClass N l r, score N a) =
      ((LateClass N l r).card : ℤ) * ((if l then 1 else -1) + (if r then 1 else -1)) := by
  classical
  calc
    _ = ∑ a ∈ LateClass N l r, ((if l then (1 : ℤ) else -1) + (if r then 1 else -1)) := by
      apply Finset.sum_congr rfl
      intro a ha
      simp only [LateClass, Finset.mem_filter] at ha
      rcases ha with ⟨⟨ha,hp⟩,hq⟩
      obtain ⟨hl,hr⟩ := liouville_endpoints hN he ha
      unfold score
      rw [hl,hr]
      cases l <;> cases r <;> simp_all
    _ = _ := by simp [mul_comm]

theorem sum_classes (N : ℕ) (f : ℕ → ℤ) :
    (∑ a ∈ Late N, f a) =
      (∑ a ∈ LateClass N true true, f a) +
      (∑ a ∈ LateClass N true false, f a) +
      (∑ a ∈ LateClass N false true, f a) +
      (∑ a ∈ LateClass N false false, f a) := by
  classical
  have h1 := Finset.sum_filter_add_sum_filter_not (Late N) (fun a => Nat.Prime (C a)) f
  have h2 := Finset.sum_filter_add_sum_filter_not
    ((Late N).filter (fun a => Nat.Prime (C a))) (fun a => Nat.Prime (C (S N-a))) f
  have h3 := Finset.sum_filter_add_sum_filter_not
    ((Late N).filter (fun a => ¬ Nat.Prime (C a))) (fun a => Nat.Prime (C (S N-a))) f
  simp only [LateClass, Bool.false_eq_true, ite_false, ite_true]
  omega

theorem liouville_balance {N : ℕ} (hN : 8 ≤ N) (he : N % 2 = 0) :
    (∑ a ∈ Late N, score N a) = 2 * Delta N := by
  rw [sum_classes N, score_class_sum hN he true true,
    score_class_sum hN he true false, score_class_sum hN he false true,
    score_class_sum hN he false false]
  unfold Delta PP SS
  norm_num
  <;> ring

#print axioms pp_eq_R
#print axioms total_classes
#print axioms signed_balance
#print axioms signed_recovery
#print axioms liouville_prime
#print axioms liouville_semiprime
#print axioms liouville_endpoints
#print axioms score_class_sum
#print axioms sum_classes
#print axioms liouville_balance

end ThreeCaseSignedBalance
