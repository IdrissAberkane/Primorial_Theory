import Std

namespace Primorial.TransportReadings

theorem two_draws (a b : Int) :
    (4*a)^2 + 2*(a+3*b)^2 = (4*b)^2 + 2*(3*a+b)^2 := by grind

theorem third_draw (a b : Int) :
    (4*a)^3 + 2*(a+3*b)^3 - ((4*b)^3 + 2*(3*a+b)^3) = 12*(a-b)^3 := by grind

theorem two_gaps (g M m x y : Int) (h : M-m < 2*g)
    (hx : g ≤ x) (hy : g ≤ y) : M-m < x+y := by omega

theorem lift_threshold (u v t : Nat) :
    u - min u v ≤ t ↔ u ≤ v + t := by omega

theorem three_frequency_cut :
    (11:Nat)*81 < 4*225 ∧ 7*2025 + 15*121 > 13*1215 ∧
    13*13*15 > 4*25*25 := by decide

end Primorial.TransportReadings

#print axioms Primorial.TransportReadings.two_draws
#print axioms Primorial.TransportReadings.third_draw
#print axioms Primorial.TransportReadings.two_gaps
#print axioms Primorial.TransportReadings.lift_threshold
#print axioms Primorial.TransportReadings.three_frequency_cut
