import Std

/-! CH08.THM008. Evaluate the polynomial recursion for the low digits.
The decoder and realization by legal words are proved in the manuscript. -/
namespace Primorial.LowDigits
open Lean.Grind
variable {R : Type} [CommRing R]

def row (y : R) : Nat → R
  | 0 => 1
  | 1 => 1+y
  | n+2 => y * row y (n+1) + (1+y) * row y n

theorem row_pair (y : R) (n : Nat) :
    row y n = (1+y)^n ∧ row y (n+1) = (1+y)^(n+1) := by
  induction n with
  | zero => simp only [row, Semiring.pow_succ, Semiring.pow_zero]; grind
  | succ n ih =>
    refine ⟨ih.2, ?_⟩
    rw [row, ih.2, ih.1, Semiring.pow_succ, Semiring.pow_succ]
    grind

theorem gap_limit (D S N first last : Nat)
    (bound : D*S < N) (span : last ≤ first+D*S) : last < first+N := by
  omega

end Primorial.LowDigits
#print axioms Primorial.LowDigits.row_pair
#print axioms Primorial.LowDigits.gap_limit
