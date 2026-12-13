import Std

/-! Chapter 20 A. Integer components of the projection and entropy laws. -/
namespace Primorial.LegendrePairs

theorem lap (b j q : Nat) :
    (q-j)*b + j*(b+1) = q*b+j ∨ q < j := by
  by_cases h : j ≤ q
  · left
    rw [Nat.sub_mul, Nat.mul_add, Nat.mul_one]
    have := Nat.mul_le_mul_right b h
    omega
  · right; omega

theorem pair_size (q r p : Nat) (hq : q < r) (hr : r ≤ p) :
    q*r ≤ p*(p-1) := by
  rw [Nat.mul_comm q r]
  apply Nat.mul_le_mul hr
  omega

theorem mass_gap (q b j : Int) :
    q*(b+1) - (b*q+j) = q-j ∧ (b*q+j)-q*b = j := by grind

theorem first_lap (a d : Int) :
    (a-d)*(2*d-a) = 3*a*d - a*a - 2*d*d := by grind

theorem peak_square (x y : Int) :
    (x+y)*(x+y)-4*x*y = (x-y)*(x-y) := by grind

theorem pair_example : 156 % 91 = 65 ∧ 42 * 65 * (91-65) = 5 * 156 * 91 := by decide

theorem interval_width (a b c x y : Int) (h : x+y = b) (k : x*y = a*c) :
    (x-y)*(x-y) = b*b-4*a*c := by grind

theorem lobe (a d b : Int) :
    (a-b*d)*((b+1)*d-a) = (2*b+1)*a*d - a*a - b*(b+1)*d*d := by grind

theorem crossing (a b q n : Nat) (ha : q < a) (hb : q < b) (hn : a*b ≤ n) :
    (q+1)*(q+1) ≤ n := Nat.le_trans (Nat.mul_le_mul ha hb) hn

theorem support (a n : Nat) (ha : n ≤ a) : n+(a-n) = a := by omega

theorem order_swap (x y z : Int) :
    x + (y-x) + (z-y) = z := by omega

theorem remainder (u v w t : Int) :
    (v-u) + (w-v) + (t-w) = t-u := by omega

theorem saturation : 13*11 ≤ 156 ∧ 156 ≤ 13*11*7 := by decide

end Primorial.LegendrePairs
#print axioms Primorial.LegendrePairs.lap
#print axioms Primorial.LegendrePairs.pair_size
#print axioms Primorial.LegendrePairs.mass_gap
#print axioms Primorial.LegendrePairs.first_lap
#print axioms Primorial.LegendrePairs.peak_square
#print axioms Primorial.LegendrePairs.pair_example
#print axioms Primorial.LegendrePairs.interval_width
#print axioms Primorial.LegendrePairs.lobe
#print axioms Primorial.LegendrePairs.crossing
#print axioms Primorial.LegendrePairs.support
#print axioms Primorial.LegendrePairs.order_swap
#print axioms Primorial.LegendrePairs.remainder
#print axioms Primorial.LegendrePairs.saturation
