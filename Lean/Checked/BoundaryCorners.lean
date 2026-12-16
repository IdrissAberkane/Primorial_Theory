import Std

/-! CH17.LEM003 and CH17.LEM004. Cleared event bounds, signed rectangular
    corners, and the polynomial identity for one full ternary direction. -/
namespace Primorial.BoundaryCorners

theorem balanced_cut (w b a : Int) :
    20 * (3*w - 2*b) ≤ 21*(w-a) ↔ 39*w + 21*a ≤ 40*b := by omega

theorem corner (a b c d : Int) :
    (a-b-c+d) + (b-d) + (c-d) + d = a := by omega

theorem ternary_norm (a b : Int) :
    (b-a)^2 * (b^2+a*b+a^2) = (b-a)*(b^3-a^3) := by grind

theorem colour_test (x y : Nat) :
    20*x ≤ 7*(x+y) ↔ 13*x ≤ 7*y := by omega

theorem five_six (a b : Nat) :
    (13*(11*a) ≤ 7*(21*b) ↔ 143*a ≤ 147*b) ∧
    (13*(22*a) ≤ 7*(42*b) ↔ 143*a ≤ 147*b) := by omega

theorem single_cut :
    20*11 > 7*31 ∧ 20*22 < 7*63 ∧ 20*22 > 7*62 := by decide

end Primorial.BoundaryCorners

#print axioms Primorial.BoundaryCorners.balanced_cut
#print axioms Primorial.BoundaryCorners.corner
#print axioms Primorial.BoundaryCorners.ternary_norm
#print axioms Primorial.BoundaryCorners.colour_test
#print axioms Primorial.BoundaryCorners.five_six
#print axioms Primorial.BoundaryCorners.single_cut
