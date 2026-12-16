import Std

namespace Primorial.FrontierBounds

theorem cube_edge (a b e k : Int)
    (lo : -e ≤ a+b) (hi : a+b ≤ e) (l : -k ≤ b) (h : b ≤ k) :
    -(k+e) ≤ a ∧ a ≤ k+e := by omega

theorem one_colour (u v a : Int) (hu : 0 < u)
    (gate : a ≤ 50*u) (lower : 56*u - 8070*(u-v) ≤ a) :
    100000*v < 99926*u := by omega

theorem transfer (f g a b : Nat)
    (hl : a ≤ f) (hr : g ≤ 2603*b) (step : 17*f ≤ 20*g) :
    17*a ≤ 20*2603*b := by omega

theorem lower_grid :
    (210224:Nat)^8 * 4^9 ≤ (10^6)^8 ∧
    (723508:Nat)^8 * 4^9 ≤ 3^9*(10^6)^8 ∧
    (1577984:Nat)^8 * 2^9 ≤ 3^9*(10^6)^8 := by decide

theorem next_term (z p t : Int) (h : p-1 = (z-1)*t) :
    z*p-1 = (z-1)*(t+p) := by grind

end Primorial.FrontierBounds

#print axioms Primorial.FrontierBounds.cube_edge
#print axioms Primorial.FrontierBounds.one_colour
#print axioms Primorial.FrontierBounds.transfer
#print axioms Primorial.FrontierBounds.lower_grid
#print axioms Primorial.FrontierBounds.next_term
