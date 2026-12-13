import Std

/-! Algebraic components of the distinct-prime tensor argument. -/
namespace Primorial.TupleVolume

theorem pair_delete (a b c d : Int) :
    (a+b)*(c+d)-(a*c+b*d) = a*d+b*c := by grind

theorem cycle_three (s p t : Int) :
    s*(s^2-p) - 2*(s*p-t) = s^3 - 3*s*p + 2*t := by grind

theorem triple_delete (a b c : Int) :
    (a+b+c)^3-3*(a+b+c)*(a^2+b^2+c^2)+2*(a^3+b^3+c^3) = 6*a*b*c := by
  grind

theorem decompose (q m r g h t : Int) :
    q*(m*g+h-(m*q+r)*t) = (m*q+r)*(g-q*t)+(q*h-r*g) := by grind

theorem residual (q r y z : Int) :
    q*(r*y)-r*(r*y+(q-r)*z) = r*(q-r)*(y-z) := by grind

theorem pair_expand (a b u v : Int) :
    (a+u)*(b+v)-a*b = a*v+b*u+u*v := by grind

theorem clock :
    ((2-1 : Int)*(3-2)) = 1 ∧ 3*5 = 15 := by decide

theorem recurrence (b d j s t : Int) :
    d*s + j*(s-d*t)+j*b*t = (d+j)*s+j*(b-d)*t := by grind

theorem majorant (b d j r : Int) (h : j*b ≤ r*r) (hd : 0 ≤ d) (hj : 0 ≤ j) (hr : 0 ≤ r) :
    (d+j)*(d+j+r)+j*(b-d) ≤ (d+j+r)^2 := by
  have ha := Int.mul_nonneg hj hd
  have hb := Int.mul_nonneg hj hr
  have hc := Int.mul_nonneg hd hr
  grind

theorem balanced (z : Int) :
    (1+z)*(1-z) = 1-z^2 := by grind

theorem even_four (b : Int) :
    b^4-6*b^3+11*b^2-6*b = b*(b-1)*(b-2)*(b-3) := by grind

theorem block_mass (m : Int) :
    (2*m)*(2*m-1) - 2*m*(m-1) = 2*m^2 := by grind

theorem change_sign (x y u : Int) (h : u*u = 1) :
    x*y-1 = (x-u)*y+u*(y-u) := by grind

theorem balanced_pair :
    (24 : Int) - 32 = -8 ∧ 7*(24-32 : Int) = -56 ∧ 8*3 = 24 := by decide

#print axioms pair_delete
#print axioms cycle_three
#print axioms triple_delete
#print axioms decompose
#print axioms residual
#print axioms pair_expand
#print axioms clock
#print axioms recurrence
#print axioms majorant
#print axioms balanced
#print axioms even_four
#print axioms block_mass
#print axioms change_sign
#print axioms balanced_pair

end Primorial.TupleVolume
