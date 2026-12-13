import Std

/-! Discrete boundary algebra for the three regions of the Legendre array. -/
namespace Primorial.LegendreCurrent

theorem lengths (a b c : Nat) (hac : a ≤ c) (hcb : c ≤ b) :
    (b-c)+(c-a) = b-a := by omega

theorem strict_switch (a b : Nat) (h : a < b) :
    b - a = (b - (a+1)) + 1 := by omega

theorem mass_limits : 3 * 2 + 3 * 1 = 3 * 3 := by decide

theorem boundary (g : Nat → Int) (a b c : Nat) :
    (g b - g c) + (g c - g a) = g b - g a := by omega

theorem centred (n q w t b : Int) :
    q*(n*w-t)-n*b = n*(q*w-b)-q*t := by grind

theorem density (x z : Int) :
    1-2*x + 2*(1-z) = 3-2*x-2*z := by omega

theorem tent_left (r q : Nat) (h : 2*r < q) (hr : 0 < r) :
    min r (q-r) - 1 = r-1 := by omega

theorem tent_right (r q : Nat) (h : q < 2*r) :
    min r (q-r) = q-r := by omega

theorem signs (l s : Int) (h : 11*s < 16*l) (g : 16*l < 12*s) :
    0 < 16*l-11*s ∧ 16*l-12*s < 0 := by omega

theorem simple_peak (u v : Int) (h : 8*u ≤ v) (g : 0 ≤ u) :
    -v ≤ v-16*u ∧ v-16*u ≤ v := by omega

theorem mean_shift (m a z b : Int) (h : 2*a = m-z+2*b) :
    m-2*a-z = -2*b := by omega

theorem example_spin : (5 : Int)+(-3) = 2 ∧ (472 : Nat)+308 = 780 := by decide

end Primorial.LegendreCurrent
#print axioms Primorial.LegendreCurrent.lengths
#print axioms Primorial.LegendreCurrent.strict_switch
#print axioms Primorial.LegendreCurrent.mass_limits
#print axioms Primorial.LegendreCurrent.boundary
#print axioms Primorial.LegendreCurrent.centred
#print axioms Primorial.LegendreCurrent.density
#print axioms Primorial.LegendreCurrent.tent_left
#print axioms Primorial.LegendreCurrent.tent_right
#print axioms Primorial.LegendreCurrent.signs
#print axioms Primorial.LegendreCurrent.simple_peak
#print axioms Primorial.LegendreCurrent.mean_shift
#print axioms Primorial.LegendreCurrent.example_spin
