/-
The bridge from an integer certificate to the usual definition of a congruent number over ℚ.

`congruentNumber` below is copied verbatim from google-deepmind/formal-conjectures,
FormalConjectures/Wikipedia/CongruentNumber.lean (Copyright 2025 The Formal Conjectures Authors,
Apache License 2.0), so that a certificate of this package proves exactly the statement used there.
-/
import Mathlib

namespace CongruentCertified

/-- A natural number `n` is congruent if there is a right triangle with rational sides `a`, `b`,
hypotenuse `c`, and area `ab/2 = n` (formal-conjectures' definition). -/
def congruentNumber (n : ℕ) : Prop :=
  ∃ (a b c : ℚ), a ^ 2 + b ^ 2 = c ^ 2 ∧ n = (2⁻¹ : ℚ) * a * b

-- BEGIN DEFINITION
abbrev IsCongruentWitness (n a b c d : Nat) : Prop :=
  0 < a ∧ 0 < b ∧ 0 < d ∧ a * a + b * b = c * c ∧ a * b = 2 * n * (d * d)

def IsCongruent (n : Nat) : Prop := ∃ a b c d, IsCongruentWitness n a b c d
-- END DEFINITION

/-- An integer certificate `(a, b, c, d)` gives the rational right triangle `a/d, b/d, c/d` of area `n`. -/
theorem congruentNumber_of_witness {n a b c d : ℕ} (h : IsCongruentWitness n a b c d) :
    congruentNumber n := by
  obtain ⟨-, -, hd, hp, ha⟩ := h
  have hd' : (d : ℚ) ≠ 0 := by exact_mod_cast hd.ne'
  have hp' : (a : ℚ) * a + b * b = c * c := by exact_mod_cast hp
  have ha' : (a : ℚ) * b = 2 * n * (d * d) := by exact_mod_cast ha
  refine ⟨a / d, b / d, c / d, ?_, ?_⟩
  · field_simp
    linear_combination hp'
  · field_simp
    linear_combination -ha'

/-- Every `IsCongruent n` proved by a certificate file is `congruentNumber n` in the usual sense. -/
theorem congruentNumber_of_isCongruent {n : ℕ} (h : IsCongruent n) : congruentNumber n := by
  obtain ⟨a, b, c, d, hw⟩ := h
  exact congruentNumber_of_witness hw

/-- Example: Zagier's triangle for 157, checked by evaluation and carried over to ℚ. -/
theorem congruentNumber_157 : congruentNumber 157 :=
  congruentNumber_of_isCongruent
    ⟨169201022758527119195791148494627224037338539209,
     147404045587456872091678693228041076315402559400,
     224403517704336969924557513090674863160948472041,
     8912332268928859588025535178967163570016480830, by decide⟩

end CongruentCertified

#print axioms CongruentCertified.congruentNumber_of_isCongruent
#print axioms CongruentCertified.congruentNumber_157
