import Std

/-! Integer components of the transport, optimization and three-lift calculations. -/
namespace Primorial.BoundaryTransport

theorem row_split (b k f h : Int) :
    k*(1+f+h) = b + b*f + k*h + (k-b)*(1+f) := by grind

theorem residual (a b f g : Int) :
    2*(a*f+b*g) - (a+b)*(f+g) = (a-b)*(f-g) := by grind

theorem hidden_zero (k l : Int) (h : ∀ t : Int, k*t+l*(-t) = 0) : k=l := by
  have ht := h 1
  omega

theorem event_bound (a b c d : Int) :
    (a*c+b*d)^2 + (a*d-b*c)^2 = (a^2+b^2)*(c^2+d^2) := by grind

theorem chain (a b f g h u v : Int) :
    b*(a*f+g+h)+u+v = (b*a)*f + b*g+b*h+u+v := by grind

theorem cross (x y z : Int) :
    (x+y+z)^2 = x^2+y^2+z^2 + 2*(x*y+y*z+z*x) := by grind

theorem collision (a b : Int) :
    2*(a^2+b^2) - (a+b)^2 = (a-b)^2 := by grind

theorem equality_cost (a b : Int) :
    2*(a^2+b^2) = (a+b)^2 ↔ a=b := by
  have h := collision a b
  constructor
  · intro hn
    have e : (a-b)*(a-b) = 0 := by grind
    rcases Int.mul_eq_zero.mp e with k|k <;> omega
  · intro hn
    rw [hn]
    grind

theorem cut_sign (v x : Int) (hx : 0 ≤ x) :
    0 ≤ (x-max v 0)*(max v 0-v) := by
  by_cases hv : 0 ≤ v
  · rw [show max v 0 = v by omega]; simp
  · rw [show max v 0 = 0 by omega]
    exact Int.mul_nonneg (by omega) (by omega)

theorem clipping (a b c : Int) :
    (a-c)^2 - (b-c)^2 = (a-b)^2 + 2*(a-b)*(b-c) := by grind

theorem simplex (a b : Int) :
    2*(a^2+b^2) = (a+b)^2 + (a-b)^2 := by grind

theorem c_lifts (x q : Nat) :
    (4*(3*x+1+3*q)-1)/3 = 4*x+1+4*q := by omega

theorem a_lifts (x q : Nat) :
    (2*(3*x+2+3*q)-1)/3 = 2*x+1+2*q := by omega

theorem one_surplus (a b c n : Nat)
    (ht : a+b+c = 2*n) (ha : n < a) : b < n ∧ c < n := by omega

theorem three_cost (a b c : Int) (hs : a+b+c=0) :
    2*(a^2+b^2+c^2) = 3*a^2+(b-c)^2 := by
  rw [show a = -(b+c) by omega]
  grind

theorem six_cost (a b c d e f : Int) (hs : a+b+c=0) (ht : d+e+f=0) :
    4*(a^2+b^2+c^2+d^2+e^2+f^2) =
    3*(a+d)^2+3*(a-d)^2+2*(b-c)^2+2*(e-f)^2 := by
  have h := three_cost a b c hs
  have k := three_cost d e f ht
  grind

#print axioms row_split
#print axioms residual
#print axioms hidden_zero
#print axioms event_bound
#print axioms chain
#print axioms cross
#print axioms collision
#print axioms equality_cost
#print axioms cut_sign
#print axioms clipping
#print axioms simplex
#print axioms c_lifts
#print axioms a_lifts
#print axioms one_surplus
#print axioms three_cost
#print axioms six_cost

end Primorial.BoundaryTransport
