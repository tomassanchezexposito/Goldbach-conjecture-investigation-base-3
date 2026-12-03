import SanchezThreeCases.Open

set_option autoImplicit false

namespace SanchezThreeCases

/-- Subtractions are in Int, not truncated natural subtraction. -/
theorem reflected_double_symmetry (N p q : Nat) :
    ((N : Int) - 2 * (p : Int) = 2 * (q : Int) - (N : Int)) ↔ p + q = N := by
  constructor <;> intro h <;> omega

theorem reflected_distance (N p q : Nat) (h : p + q = N) :
    (N : Int) - 2 * (p : Int) = (q : Int) - (p : Int) := by
  omega

theorem reflected_distance' (N p q : Nat) (h : p + q = N) :
    2 * (q : Int) - (N : Int) = (q : Int) - (p : Int) := by
  omega

theorem case_one_iff (N : Nat) (hn : 4 ≤ N) :
    CaseOne N ↔ IsPrime (N - 1) := by
  constructor
  · rintro ⟨p, hp, he⟩
    have e : N - 1 = p := by omega
    rw [e]
    exact hp
  · intro hp
    exact ⟨N - 1, hp, by omega⟩

theorem case_two_iff (N : Nat) (he : N % 2 = 0) :
    CaseTwo N ↔ IsPrime (N / 2) := by
  constructor
  · rintro ⟨p, hp, h⟩
    have e : N / 2 = p := by omega
    rw [e]
    exact hp
  · intro hp
    exact ⟨N / 2, hp, by omega⟩

theorem three_cases_on_H (N : Nat) (hH : H N) :
    ThreeCases N ↔ CaseThree N := by
  rcases hH with ⟨⟨hn, he⟩, hc1, hc2⟩
  constructor
  · intro h
    rcases h with h1 | h2 | h3
    · exact False.elim (hc1.2 ((case_one_iff N hn).mp h1))
    · exact False.elim (hc2.2 ((case_two_iff N he).mp h2))
    · exact h3
  · intro h
    exact Or.inr (Or.inr h)

/-- Logical reduction only; neither proposition is established by this theorem. -/
theorem conjecture_iff_residual :
    sanchez_three_cases_conjecture ↔ residual_conjecture := by
  classical
  constructor
  · intro h N hH
    exact (three_cases_on_H N hH).mp (h N hH.1.1 hH.1.2)
  · intro h N hn he
    by_cases h1 : IsPrime (N - 1)
    · exact Or.inl ((case_one_iff N hn).mpr h1)
    · by_cases h2 : IsPrime (N / 2)
      · exact Or.inr (Or.inl ((case_two_iff N he).mpr h2))
      · have hh : H N := ⟨⟨hn, he⟩, ⟨by omega, h1⟩, ⟨by omega, h2⟩⟩
        exact Or.inr (Or.inr (h N hh))

/-- Strong Goldbach implies the inclusive three-case conjecture. -/
theorem strong_implies_three_cases :
    strong_goldbach_conjecture → sanchez_three_cases_conjecture := by
  intro h N hn he
  rcases h N ⟨hn, he⟩ with ⟨p, q, hp, hq, hs⟩
  rcases Nat.lt_trichotomy p q with hlt | heq | hgt
  · exact Or.inr (Or.inr ⟨p, q, hp, hq, hlt, hs⟩)
  · exact Or.inr (Or.inl ⟨p, hp, by omega⟩)
  · exact Or.inr (Or.inr ⟨q, p, hq, hp, hgt, by omega⟩)

end SanchezThreeCases
