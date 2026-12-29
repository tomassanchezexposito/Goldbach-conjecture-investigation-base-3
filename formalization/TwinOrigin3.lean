import ThreeCaseSieve

/-! Exact restriction of the existing origin-3 sieve to twin candidates.
No infinitude or universal Goldbach assertion is made. -/
namespace TwinOrigin3
open ThreeCaseSieve

theorem coordinates (k : ℕ) (hk : 1 ≤ k) :
    C (3*k-2) = 6*k-1 ∧ C (3*k-1) = 6*k+1 := by
  unfold C
  omega

theorem geometry (k : ℕ) (hk : 1 ≤ k) :
    (6*k-1)+(6*k+1)=12*k ∧
    12*k-2*(6*k-1)=2 ∧ 2*(6*k+1)-12*k=2 ∧
    (3*k-1)-(3*k-2)=1 := by omega

theorem twin_iff_survives (k : ℕ) (hk : 1 ≤ k) :
    (Nat.Prime (6*k-1) ∧ Nat.Prime (6*k+1)) ↔
    (Survives (3*k-2) ∧ Survives (3*k-1)) := by
  obtain ⟨hp,hq⟩ := coordinates k hk
  rw [← hp, ← hq, prime_iff_survives, prime_iff_survives]

theorem exclusion_exact (k r : ℕ) (hk : 1 ≤ k) (hr : OddPrime r) :
    (Forbidden r (3*k-2) ∨ Forbidden r (3*k-1)) ↔
    ((r^2 ≤ 6*k-1 ∧ r ∣ 6*k-1) ∨
     (r^2 ≤ 6*k+1 ∧ r ∣ 6*k+1)) := by
  obtain ⟨hp,hq⟩ := coordinates k hk
  rw [forbidden_iff hr, forbidden_iff hr, hp, hq]

theorem product_identity (k : ℕ) (hk : 1 ≤ k) :
    (6*k-1)*(6*k+1)+1 = 36*k^2 := by
  have h : 6*k-1+1=6*k := by omega
  nlinarith [congrArg (fun x : ℕ => x*(6*k+1)) h]

theorem prime_three_never_divides (k : ℕ) (hk : 1 ≤ k) :
    (6*k-1)%3=2 ∧ (6*k+1)%3=1 := by omega

def twinAt (k : ℕ) : Bool :=
  decide (Nat.Prime (6*k-1) ∧ Nat.Prime (6*k+1))

set_option maxRecDepth 100000 in
set_option maxHeartbeats 20000000 in
theorem first_hundred :
    ((List.range 100).map (fun k => k+1)).filter twinAt =
    [1,2,3,5,7,10,12,17,18,23,25,30,32,33,38,40,45,47,52,58,70,72,77,87,95,100] := by
  decide

#print axioms coordinates
#print axioms geometry
#print axioms twin_iff_survives
#print axioms exclusion_exact
#print axioms product_identity
#print axioms prime_three_never_divides
#print axioms first_hundred
end TwinOrigin3
