import Std

/-! Chapter 5, ARC.S07.06. Algebra for a semicircle on the fixed prime list.
The probability law and the infinite limit are handled in the chapter. -/

namespace Primorial.HalfTurn
open Lean.Grind

variable {A : Type} [CommRing A]

theorem half_excess (z : A) :
    2*(2*z+1)*(z+1) - 4*z*(z+1) - (2*z+1) = 1 := by
  grind

theorem square_drop (z : A) :
    (z+1)^2 - z^2 = 2*z+1 := by
  grind

def total : Nat → (Nat → A) → A
  | 0, _ => 0
  | n+1, f => total n f + f n

theorem telescope (n : Nat) (f : Nat → A) :
    total n (fun j => f j - f (j+1)) = f 0 - f n := by
  induction n with
  | zero => rw [total]; grind
  | succ n ih => rw [total, ih]; grind

variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedRing A]

theorem half_multiplier (z : A) (hz : 1 ≤ z) :
    8*(2*z+1)^2 ≤ 9*(4*z*(z+1)) ∧ 4*z*(z+1) < (2*z+1)^2 := by
  have h := OrderedRing.mul_nonneg (show 0 ≤ z-1 by grind) (show 0 ≤ z+2 by grind)
  have he : 9*(4*z*(z+1)) - 8*(2*z+1)^2 = 4*((z-1)*(z+2)) := by grind
  have hu : (2*z+1)^2 - 4*z*(z+1) = 1 := by grind
  grind

theorem sum_bounds (n : Nat) (f g : Nat → A) (L U : A)
    (bounds : ∀ j, L*(f j - f (j+1)) ≤ g j ∧ g j ≤ U*(f j - f (j+1))) :
    L*(f 0 - f n) ≤ total n g ∧ total n g ≤ U*(f 0 - f n) := by
  induction n with
  | zero => rw [total]; grind
  | succ n ih =>
    rw [total]
    have h := bounds n
    grind

end Primorial.HalfTurn

#print axioms Primorial.HalfTurn.half_excess
#print axioms Primorial.HalfTurn.square_drop
#print axioms Primorial.HalfTurn.half_multiplier
#print axioms Primorial.HalfTurn.telescope
#print axioms Primorial.HalfTurn.sum_bounds
