import SanchezThreeCases.Defs

/-!
# Algebraic identities (fully proved)

The symmetry of the reflected doubles, `N - 2p = 2q - N = q - p`, is a rewriting of
`p + q = N`. These lemmas prove exactly that, with no primality hypothesis.
-/

namespace SanchezThreeCases

/-- `N - 2p = 2q - N` (in ℤ) is equivalent to `p + q = N`. -/
theorem reflected_double_symmetry (N p q : ℕ) :
    ((N : ℤ) - 2 * p = 2 * q - N) ↔ p + q = N := by
  constructor <;> intro h <;> omega

/-- Under `p + q = N`, both reflected distances equal `q - p`. -/
theorem reflected_distance (N p q : ℕ) (h : p + q = N) :
    ((N : ℤ) - 2 * p) = (q : ℤ) - p := by
  omega

/-- Under `p + q = N`, the second reflected distance is also `q - p`. -/
theorem reflected_distance' (N p q : ℕ) (h : p + q = N) :
    ((2 * q : ℤ) - N) = (q : ℤ) - p := by
  omega

end SanchezThreeCases
