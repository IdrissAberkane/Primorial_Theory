import Std

/-! Chapter 23. Finite arithmetic used in the entropy and stirring arguments. -/
namespace Primorial.EntropyStirring

-- CH23.THM012
theorem leaf_error (L Q b j : Nat) (h : L = Q*b+j) (hj : j < Q) :
    L-Q*b < Q ∧ Q*(b+1)-L ≤ Q := by
  rw [Nat.mul_add, Nat.mul_one]
  omega

theorem squared_loss (r : Rat) : r^2 - r = (r-1)^2 + (r-1) := by grind

theorem tree_balance (x y u v : Rat) :
    (x-u)^2+(y-v)^2+2*(x-u)*(y-v) = ((x+y)-(u+v))^2 := by grind

-- CH23.COR012
theorem pair_capacity (p q r : Nat) (hq : q ≤ p) (hr : r ≤ p) (hne : q ≠ r) :
    q*r ≤ p*(p-1) := by
  by_cases h : r < p
  · exact Nat.mul_le_mul hq (by omega)
  · rw [Nat.mul_comm q r]
    exact Nat.mul_le_mul hr (by omega)

theorem half_bound (u : Rat) : 1-4*u*(1-u) = (2*u-1)^2 := by grind

-- CH23.LEM011
theorem trap_weights (h m : Int) :
    m*(h+m-1)-m*h = m*h-m*(h-m+1) := by grind

theorem gap_identity (a b q r : Int) :
    (a*r-b*q)^2 = a^2*r^2-2*a*b*q*r+b^2*q^2 := by grind

theorem kernel_pair (x y : Int) : 2*x*y ≤ x^2+y^2 := by
  have hp : 0 ≤ (x-y)*(x-y) := by
    by_cases h : 0 ≤ x-y
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have he : (x-y)*(x-y) = x^2+y^2-2*x*y := by grind
  omega

-- CH23.PROP011
theorem split_logs (m : Rat) (lcond lmarg lref : Rat) :
    m*(lcond-lref) = m*(lcond-lmarg)+m*(lmarg-lref) := by grind

theorem binary_pair (a b : Int) :
    a*a+b*b-a*b-b*a = (a-b)^2 := by grind

theorem pair_moment (k s : Rat) :
    k+k*(k-1)*s = k*(1+(k-1)*s) := by grind

theorem tilt_parameter (a : Rat) (ha : 1+a ≠ 0) :
    (a/(2*(1+a)))*(1+a) = a/2 := by
  have hn : 2*(1+a) ≠ 0 := by grind
  have hw := Rat.div_mul_cancel (a := a) hn
  grind

-- CH23.THM013
theorem small_bias (x K e : Int) (h : x^2 ≤ e*K^2) :
    x^4 ≤ (e*K^2)*x^2 := by
  have hn : 0 ≤ x*x := by
    by_cases hx : 0 ≤ x
    · exact Int.mul_nonneg hx hx
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have h2 := Int.mul_le_mul_of_nonneg_right h hn
  grind

theorem total_leakage (k K b : Rat) :
    k*b - (k-1)*b = b ∧ k*(K*b)=K*(k*b) := by grind

-- CH23.THM014
theorem tilt_gap (d a m : Rat) : d - (a-m)/2 = (d-a/2)+m/2 := by grind

theorem gaussian_square (w t z : Rat) :
    (1+w^2)*(t^2+z^2-2*w*t*z+w^2*z^2) =
    ((1+w^2)*z-w*t)^2+t^2 := by grind

theorem visible_and_hidden (c l : Rat) :
    (c-l)/2+l/2=c/2 := by grind

end Primorial.EntropyStirring

#print axioms Primorial.EntropyStirring.leaf_error
#print axioms Primorial.EntropyStirring.squared_loss
#print axioms Primorial.EntropyStirring.tree_balance
#print axioms Primorial.EntropyStirring.pair_capacity
#print axioms Primorial.EntropyStirring.half_bound
#print axioms Primorial.EntropyStirring.trap_weights
#print axioms Primorial.EntropyStirring.gap_identity
#print axioms Primorial.EntropyStirring.kernel_pair
#print axioms Primorial.EntropyStirring.split_logs
#print axioms Primorial.EntropyStirring.binary_pair
#print axioms Primorial.EntropyStirring.pair_moment
#print axioms Primorial.EntropyStirring.tilt_parameter
#print axioms Primorial.EntropyStirring.small_bias
#print axioms Primorial.EntropyStirring.total_leakage
#print axioms Primorial.EntropyStirring.tilt_gap
#print axioms Primorial.EntropyStirring.gaussian_square
#print axioms Primorial.EntropyStirring.visible_and_hidden
