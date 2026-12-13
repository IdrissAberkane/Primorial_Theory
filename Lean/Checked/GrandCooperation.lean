import Std

/-! Expenditure-preserving switches and signed interaction costs. -/
namespace Primorial.GrandCooperation

theorem change (a b h : Nat) :
    9*a + 3*h + 4*h + b = (9*a + 3*h + 2*h + b) + 2*h := by omega

theorem append (a b c d t : Nat) :
    (3*a+b)*d + c*t = 3*a*d + (b*d+c*t) := by grind

theorem crossing (x y d : Nat) (h : x ≤ y) (hd : y ≤ x+d) :
    2*y + 1 - 2*x ≤ 2*d+1 := by omega

theorem pair_tail (h : Nat) (hh : 4 ≤ h) :
    2*h ≤ 3*(h-1) := by omega

theorem coarsen (x y z : Int) : x - z = (x - y) + (y - z) := by omega

theorem double_price (a b p : Nat) (ha : a ≤ p) (hb : b ≤ a) :
    a+b ≤ 2*p := by omega

theorem missing (n t r q : Nat) (h : n = q*t+r) :
    n-q*t = r := by omega

theorem spin (a b c u v w z : Int) (h : a+b+c = 0) :
    a*u+b*v+c*w = a*(u-z)+b*(v-z)+c*(w-z) := by
  have hz : (a+b+c)*z = 0 := by rw [h, Int.zero_mul]
  grind

theorem fibre (a s t : Int) : a*s = a*t + a*(s-t) := by grind

theorem complement (x y : Int) : 2*x = (x+y)+(x-y) := by omega

theorem mixed (h d r v : Nat) :
    h*(2*d+r)+v = 2*h*d+h*r+v := by grind

theorem threshold (u t d : Nat) (h : d ≤ u) (h' : u ≤ t) :
    t-u ≤ t-d := by omega

end Primorial.GrandCooperation
#print axioms Primorial.GrandCooperation.change
#print axioms Primorial.GrandCooperation.append
#print axioms Primorial.GrandCooperation.crossing
#print axioms Primorial.GrandCooperation.pair_tail
#print axioms Primorial.GrandCooperation.coarsen
#print axioms Primorial.GrandCooperation.double_price
#print axioms Primorial.GrandCooperation.missing
#print axioms Primorial.GrandCooperation.spin
#print axioms Primorial.GrandCooperation.fibre
#print axioms Primorial.GrandCooperation.complement
#print axioms Primorial.GrandCooperation.mixed
#print axioms Primorial.GrandCooperation.threshold
