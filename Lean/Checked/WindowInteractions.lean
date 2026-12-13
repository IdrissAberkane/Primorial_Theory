import Std

/-! Finite identities for labelled observations in a short arithmetic progression. -/
namespace Primorial.WindowInteractions

theorem anchored (f a b z : Int) :
    z + (a-z) + (b-z) + (f-a-b+z) = f := by omega

theorem paired_shift (f a b z x y : Int) :
    (1-x)*(1-y)*z + x*(1-y)*a + (1-x)*y*b + x*y*f =
    z + x*(a-z) + y*(b-z) + x*y*(f-a-b+z) := by grind

theorem xor_example :
    (2*15-8*5) + (1*15-8*3) - 2*(0*15-8*1) = (-3 : Int) := by decide

theorem truncation_step (x y r s : Int) :
    x*y - r*s = (x-r)*y + r*(y-s) := by grind

theorem cost_step (a b : Nat) :
    a + (1+a)*b + 1 = (1+a)*(1+b) := by grind

theorem cost_split (x y s t : Nat) :
    (1+x+s)*(1+y+t)+1 = (1+x)*(1+y)+(1+s)*(1+t)+x*t+y*s := by grind

theorem omitted_pair (u v w : Int) :
    (1+u)*(1+v)*(1+w) - (1+u+v+w) = u*v*(1+w) + u*w + v*w := by grind

theorem cost_example :
    (1+12+60)*(1+12+60+160) = 17009 ∧ 3^12 = 531441 := by decide

theorem block_tail (x y z t : Int) :
    (1-t)*(x+t*y+t^2*z) = x + t*(y-x) + t^2*(z-y) - t^3*z := by grind

theorem geometric_budget (m t : Int) :
    (1-t)*(m+(m+1)*t+(m+2)*t^2) = m+t+t^2-(m+2)*t^3 := by grind

theorem third_moment (a b c : Int) :
    (a+b+c)^3 = a^3+b^3+c^3 + 3*(a*b*(a+b)+b*c*(b+c)+c*a*(c+a)) + 6*a*b*c := by
  grind

theorem cutoff_product (q k n L : Nat) (hq : L < q) (hk : 0 < k)
    (h : n ≤ L) (hp : n = q*k) : False := by
  have hh := Nat.mul_le_mul_left q (show 1 ≤ k by omega)
  omega

theorem three_labels (q r s : Int) :
    (q-1)+(r-1)+(s-1)+1 = q+r+s-2 := by omega

theorem band_example :
    64 < 7*11 ∧ 7*11*13 = 1001 ∧ 6+10+12+1 = 29 := by decide

end Primorial.WindowInteractions

#print axioms Primorial.WindowInteractions.anchored
#print axioms Primorial.WindowInteractions.paired_shift
#print axioms Primorial.WindowInteractions.xor_example
#print axioms Primorial.WindowInteractions.truncation_step
#print axioms Primorial.WindowInteractions.cost_step
#print axioms Primorial.WindowInteractions.cost_split
#print axioms Primorial.WindowInteractions.omitted_pair
#print axioms Primorial.WindowInteractions.cost_example
#print axioms Primorial.WindowInteractions.block_tail
#print axioms Primorial.WindowInteractions.geometric_budget
#print axioms Primorial.WindowInteractions.third_moment
#print axioms Primorial.WindowInteractions.cutoff_product
#print axioms Primorial.WindowInteractions.three_labels
#print axioms Primorial.WindowInteractions.band_example
