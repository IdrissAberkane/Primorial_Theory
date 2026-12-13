import Std

/-! Arithmetic underlying complete-translation spin fluctuations.
    Moment numerators in this file are scaled by 3q and 15q. -/
namespace Primorial.SpinFluctuation

theorem correlation (q d : Int) :
    q - 2 - 2 * (d + (d - 1)) = q - 4*d := by omega

theorem overlap (a b k : Int) :
    (a+b)^2*k - a^2*k - b^2*k = 2*a*b*k := by grind

theorem pair_max (a b c d : Int) (h : a ≤ c) (k : b ≤ d) :
    a + b ≤ c + d := by omega

theorem population (m d : Int) :
    2*(m-d+1) + (2*d-1) = 2*m+1 := by omega

def squares (d : Int) := (d-1)*d*(2*d-1)
def fourths (d : Int) := squares d * (3*d^2 - 3*d - 1)

theorem power_sums (d : Int) :
    squares (d+1) - squares d = 6*d^2 ∧
    fourths (d+1) - fourths d = 30*d^4 := by
  unfold fourths squares
  grind

def second (q d : Int) := 3*q*d^2 - 4*d^3 + d
def fourth (q d : Int) := 15*q*d^4 - 24*d^5 + 10*d^3 - d

theorem moment_totals (m d : Int) :
    6*(m-d+1)*d^2 + squares d = second (2*m+1) d ∧
    30*(m-d+1)*d^4 + fourths d = fourth (2*m+1) d := by
  unfold fourths squares second fourth
  grind

theorem variance_margin (d r : Int) :
    second (2*d+1+r) d - (2*d+1+r)*d^2 = 2*d^2*(1+r)+d := by
  unfold second
  grind

theorem fourth_margin (q d : Int) :
    3 * (second q d)^2 - q * fourth q d =
    (2*d+1)^2 * d*(d+1) + (24*d^4 + 8*d^3 + d)*(q-(2*d+1)) +
    12*d^4*(q-(2*d+1))^2 := by
  unfold second fourth
  grind

theorem moment_step (k b v t : Nat) (hk : 2 ≤ k) (hb : b ≤ 3*v) :
    b*t ≤ (2*k-1)*v*t := by
  exact Nat.mul_le_mul_right t (Nat.le_trans hb (Nat.mul_le_mul_right v (by omega)))

theorem exponential_pair (k : Nat) :
    (2*(k+1))*(2*k+1) = 2*(k+1)*(2*(k+1)-1) := by
  rw [show 2*(k+1)-1 = 2*k+1 by omega]

theorem optimal_exponent (x v z : Int) :
    v*(z^2*v - 2*z*x) + x^2 = (z*v-x)^2 := by grind

theorem fourth_defect (u v w t : Int) :
    3*(u+v)^2 - (w+6*u*v+t) = (3*u^2-w) + (3*v^2-t) := by grind

theorem deficit_floor (v w : Int) (h : 5*w ≤ 9*v^2) :
    6*v^2 ≤ 5*(3*v^2-w) := by omega

theorem replacement (v w : Int) (h : 5*w ≤ 9*v^2) :
    5*(w+3*v^2) ≤ 24*v^2 := by omega

theorem cubic (t : Int) :
    2*(1-12*t+30*t^2-20*t^3) = 5*(1-2*t)^3 - 3*(1-2*t) := by grind

theorem smoothing_constant : 5*256 + 3*168 ≤ 7*256 := by decide

end Primorial.SpinFluctuation

#print axioms Primorial.SpinFluctuation.correlation
#print axioms Primorial.SpinFluctuation.overlap
#print axioms Primorial.SpinFluctuation.pair_max
#print axioms Primorial.SpinFluctuation.population
#print axioms Primorial.SpinFluctuation.power_sums
#print axioms Primorial.SpinFluctuation.moment_totals
#print axioms Primorial.SpinFluctuation.variance_margin
#print axioms Primorial.SpinFluctuation.fourth_margin
#print axioms Primorial.SpinFluctuation.moment_step
#print axioms Primorial.SpinFluctuation.exponential_pair
#print axioms Primorial.SpinFluctuation.optimal_exponent
#print axioms Primorial.SpinFluctuation.fourth_defect
#print axioms Primorial.SpinFluctuation.deficit_floor
#print axioms Primorial.SpinFluctuation.replacement
#print axioms Primorial.SpinFluctuation.cubic
#print axioms Primorial.SpinFluctuation.smoothing_constant
