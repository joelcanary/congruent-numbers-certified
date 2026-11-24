/-! # Congruent numbers by integer witness (Lean 4 core, no Mathlib)

A positive integer `n` is *congruent* when it is the area of a right triangle whose three sides are
rational. Put the sides over a common denominator `d`: legs `a/d`, `b/d`, hypotenuse `c/d`. The triangle
is right-angled exactly when `a^2 + b^2 = c^2`, and its area `(a/d)(b/d)/2` equals `n` exactly when
`a * b = 2 * n * d^2`. So a certificate is five natural numbers and two equalities, and the kernel
checks it by evaluation (`decide`), with no axiom at all.

Every certificate file starts with this same definition (byte for byte; the checker compares
it) so that each file can be checked on its own with `lean FILE`. `lean-mathlib/Bridge.lean` proves that
`IsCongruent n` gives the usual definition over the rationals. -/

-- BEGIN DEFINITION
abbrev IsCongruentWitness (n a b c d : Nat) : Prop :=
  0 < a ∧ 0 < b ∧ 0 < d ∧ a * a + b * b = c * c ∧ a * b = 2 * n * (d * d)

def IsCongruent (n : Nat) : Prop := ∃ a b c d, IsCongruentWitness n a b c d
-- END DEFINITION

/-- The 3-4-5 triangle. -/
theorem congruent_6 : IsCongruent 6 := ⟨3, 4, 5, 1, by decide⟩

/-- Fibonacci's triangle 3/2, 20/3, 41/6. -/
theorem congruent_5 : IsCongruent 5 := ⟨9, 40, 41, 6, by decide⟩

/-- Zagier's triangle for 157, over the common denominator of its three sides. -/
theorem congruent_157 : IsCongruent 157 :=
  ⟨169201022758527119195791148494627224037338539209,
   147404045587456872091678693228041076315402559400,
   224403517704336969924557513090674863160948472041,
   8912332268928859588025535178967163570016480830, by decide⟩

#print axioms congruent_6
#print axioms congruent_5
#print axioms congruent_157
