import Std

/-! Integer components of the short-window spectral envelope. -/
namespace Primorial.WindowSpectrum

theorem flip_boundary (j c : Int) :
    (c-j)*(c-(c-j)) = j*(c-j) := by grind

theorem lift_count (f g u : Int) :
    (f*u)*g = u*(f*g) := by grind

theorem trimmed (l m r n : Int) (h : l = m*n-r) :
    l+r = m*n := by omega

theorem residual_example : 50*816 = (25 : Nat)*68*24 := by decide

theorem weighted_gap (t b g x y n : Int)
    (hx : x ≤ t*b) (hy : y ≤ (t-g)*(n-b)) :
    x+y ≤ n*t-g*(n-b) := by grind

theorem second_atom (a m n : Nat) (ha : 2 ≤ a) (hm : m*a ≤ n) :
    2*m ≤ n := by
  calc
    2*m = m*2 := Nat.mul_comm _ _
    _ ≤ m*a := Nat.mul_le_mul_left m ha
    _ ≤ n := hm

theorem ratio_swap (u v a b : Nat) (h : a*v ≤ b*u) (z : Nat) :
    (z*a)*v ≤ (z*b)*u := by
  rw [Nat.mul_assoc, Nat.mul_assoc]
  exact Nat.mul_le_mul_left _ h

theorem complement (x y r s : Nat) (h : r*s = x*y) :
    x*y*r = r*r*s := by rw [← h]; grind

theorem compensation (u v b c : Int) :
    (u*v)*(b*c) = (u*b)*(v*c) := by grind

theorem dyadic_deficit (s : Int) :
    4*s-4*s*(1-s) = 4*s^2 := by grind

theorem initial_gap : (64 : Nat) < 3*25 ∧
    (25 : Nat) < 8*4 := by decide

theorem triple_inversion (j : Int) :
    5*j - 2*j - j = 2*j := by omega

theorem euler_step (h q : Int) :
    h*q^2-h = h*(q-1)*(q+1) := by grind

theorem sixth_example : (8 : Nat)*6*48 = 2304 ∧ 8*8 = (64 : Nat) ∧ 6*8 = (48 : Nat) := by decide

end Primorial.WindowSpectrum
#print axioms Primorial.WindowSpectrum.flip_boundary
#print axioms Primorial.WindowSpectrum.lift_count
#print axioms Primorial.WindowSpectrum.trimmed
#print axioms Primorial.WindowSpectrum.residual_example
#print axioms Primorial.WindowSpectrum.weighted_gap
#print axioms Primorial.WindowSpectrum.second_atom
#print axioms Primorial.WindowSpectrum.ratio_swap
#print axioms Primorial.WindowSpectrum.complement
#print axioms Primorial.WindowSpectrum.compensation
#print axioms Primorial.WindowSpectrum.dyadic_deficit
#print axioms Primorial.WindowSpectrum.initial_gap
#print axioms Primorial.WindowSpectrum.triple_inversion
#print axioms Primorial.WindowSpectrum.euler_step
#print axioms Primorial.WindowSpectrum.sixth_example
