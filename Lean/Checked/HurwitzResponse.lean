import Std

/-! CH11. Finite, rational algebra for an ACV wait cell.
The analytic limits and positive association are proved in the manuscript. -/
namespace Primorial.HurwitzResponse

theorem exponent_split (a b i j : Nat) :
    a*i + b*(i+j) = i*(a+b)+j*b := by grind

theorem coordinates (u w : Int) :
    4*((16*u-1)*2*4*w-3) = 512*u*w-32*w-12 := by grind

theorem base : 512 - 32 - 12 = 9*(3*17+1) := by decide

theorem upper_norm (q r : Rat) : (1-q*r)-(1-q) = q*(1-r) := by grind

def den (d a b u v : Rat) := d-a*u-b*u*v

theorem rectangle (d a b u v : Rat) :
    den d a b u 1 * den d a b 1 v - den d a b 1 1 * den d a b u v =
      d*b*(1-u)*(1-v) := by
  unfold den
  grind

theorem strict_rect (d a b u v : Rat)
    (hd : 0 < d) (hb : 0 < b) (hu : u < 1) (hv : v < 1) :
    den d a b 1 1 * den d a b u v < den d a b u 1 * den d a b 1 v := by
  have h := rectangle d a b u v
  have hp : 0 < d*b*(1-u)*(1-v) := by
    exact Rat.mul_pos (Rat.mul_pos (Rat.mul_pos hd hb) (by grind)) (by grind)
  grind

theorem two_draws (a b x y : Rat) :
    (a-b)*(x-y) = a*x+b*y-a*y-b*x := by grind

theorem tilted_diff (a b u v : Rat) :
    (a*u+b*v)*2 - (a+b)*(u+v) = (a-b)*(u-v) := by grind

theorem mixed_cov (f fi fj fij : Rat) (h : f ≠ 0) :
    (fij/f - fi/f*(fj/f))*f^2 = f*fij-fi*fj := by
  have a := Rat.div_mul_cancel (a := fij) h
  have b := Rat.div_mul_cancel (a := fi) h
  have c := Rat.div_mul_cancel (a := fj) h
  grind

theorem first_factor (a b x y : Rat) :
    (1+x*a+x*y*b)-1 = x*(a+y*b) := by grind

theorem second_factor (a b x y : Rat) :
    (1+x*a+x*y*b)-(1+x*a) = x*y*b := by grind

theorem derivative_product (a b ax bx b_y bxy x y : Rat) :
    (1+x*a+x*y*b)*(b+x*bx+y*b_y+x*y*bxy) -
    (a+x*ax+y*b+x*y*bx)*(x*b+x*y*b_y) =
    b+x*bx+y*b_y+x*y*bxy + x*x*(a*bx-ax*b +
     y*(a*bxy-ax*b_y)+y*y*(b*bxy-bx*b_y)) := by grind

theorem coeff_next (s n : Rat) :
    (s+n)-(n+1)=s-1 := by grind

theorem partial_tail (c r : Rat) (k : Nat) :
    c*r^k - c*r^(k+1) = c*r^k*(1-r) := by
  rw [Rat.pow_succ]
  grind

theorem error_numerator (m M n N : Rat) :
    (M+m)*N - M*(N+n) = m*N-M*n := by grind

theorem majorant (n : Nat) : 11*(9+8*n)*10 < 128*8*(n+1) := by omega

theorem tiny_tail :
    10 * 10^18 * 4^9 * 4^3 < (9 : Nat) * 10^19 * (4^9-1) * (4^3-1) := by
  decide

end Primorial.HurwitzResponse
#print axioms Primorial.HurwitzResponse.exponent_split
#print axioms Primorial.HurwitzResponse.coordinates
#print axioms Primorial.HurwitzResponse.base
#print axioms Primorial.HurwitzResponse.upper_norm
#print axioms Primorial.HurwitzResponse.rectangle
#print axioms Primorial.HurwitzResponse.strict_rect
#print axioms Primorial.HurwitzResponse.two_draws
#print axioms Primorial.HurwitzResponse.tilted_diff
#print axioms Primorial.HurwitzResponse.mixed_cov
#print axioms Primorial.HurwitzResponse.first_factor
#print axioms Primorial.HurwitzResponse.second_factor
#print axioms Primorial.HurwitzResponse.derivative_product
#print axioms Primorial.HurwitzResponse.coeff_next
#print axioms Primorial.HurwitzResponse.partial_tail
#print axioms Primorial.HurwitzResponse.error_numerator
#print axioms Primorial.HurwitzResponse.majorant
#print axioms Primorial.HurwitzResponse.tiny_tail
