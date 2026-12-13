import Std

/-! Finite algebra of the square sieve, angular sectors and merged ticks. -/
namespace Primorial.LegendreSectors

theorem sieve_square (x y : Int) :
    (x+y)^2 = x^2 + 2*x*y + y^2 := by grind

theorem two_divisors (n a b : Int) :
    n*(a+b)^2 - n*(a^2+2*a*b) = n*b^2 := by grind

theorem progression (a d i j : Nat) :
    a + d*(i+j) = a+d*i+d*j := by grind

theorem spacing (r : Nat) (h : 3 ≤ r) : r ≤ 3*(r-2) := by omega

theorem short_arc (q p k a b : Nat) (h : q ≤ p) (h' : p*a < b)
    (hk : k*b ≤ q*a) : k = 0 := by
  have le := Nat.mul_le_mul_right a h
  by_cases zero : k = 0
  · exact zero
  · have hb := Nat.mul_le_mul_right b (show 1 ≤ k by omega)
    rw [Nat.one_mul] at hb
    omega

theorem margin (w u a z : Int) (hg : w-u ≤ z-a) :
    (w-u) + a ≤ z := by omega

theorem deletion (z a d : Int) (h : 2*d < z-a) :
    a+d < z-d := by omega

theorem combine (a b : Int) :
    a+b - (if b ≤ a then a-b else b-a) = 2 * min a b := by
  split <;> omega

theorem sum_charge (r l k c : Int) :
    r*l - (l*k-c) = c-(k-r)*l := by grind

theorem scaled_angle (f r x y : Int) :
    f*y-r*x = (f-r)*y+r*(y-x) := by grind

theorem example_comparison : (472 : Nat) + 308 = 780 ∧ 308 * 195 = 77 * 780 := by decide

end Primorial.LegendreSectors
#print axioms Primorial.LegendreSectors.sieve_square
#print axioms Primorial.LegendreSectors.two_divisors
#print axioms Primorial.LegendreSectors.progression
#print axioms Primorial.LegendreSectors.spacing
#print axioms Primorial.LegendreSectors.short_arc
#print axioms Primorial.LegendreSectors.margin
#print axioms Primorial.LegendreSectors.deletion
#print axioms Primorial.LegendreSectors.combine
#print axioms Primorial.LegendreSectors.sum_charge
#print axioms Primorial.LegendreSectors.scaled_angle
#print axioms Primorial.LegendreSectors.example_comparison
