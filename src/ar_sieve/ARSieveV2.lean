import Mathlib
namespace ARSieveV2
-- Arithmetic kernel only; not a proof of C++ or Miller–Rabin.
theorem reflection (a b s : ℤ) (h : a+b=s) :
    3+2*a+(3+2*b)=6+2*s := by omega
theorem forward_marker (a u k r : ℤ) (h : a=u+k*r)
    (hu : 3+2*u=r*r) : r ∣ (3+2*a) := by
  refine ⟨r+2*k, ?_⟩
  rw [h]
  nlinarith [mul_comm k r]
theorem reflected_marker (a s u k r : ℤ) (h : s-a=u+k*r)
    (hu : 3+2*u=r*r) : r ∣ (3+2*(s-a)) := by
  refine ⟨r+2*k, ?_⟩
  rw [h]
  nlinarith [mul_comm k r]
theorem square_family (k : ℤ) :
    5460 ∣ (4*(457+2730*k)^2-16) := by
  refine ⟨(1+6*k)*(153+910*k), ?_⟩
  ring
#print axioms reflection
#print axioms forward_marker
#print axioms reflected_marker
#print axioms square_family
end ARSieveV2
