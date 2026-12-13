import Std

/-! Finite algebra for the pullback of a test and the precision of a ratio. -/
namespace Primorial.MasterPrecision

theorem centre (a b c d : Int) (h : c+d = 1) :
    (a-c*(a+b))+(b-d*(a+b))=0 := by grind

theorem centred_pair (a b c d f g : Int) :
    f*(a-c*(a+b))+g*(b-d*(a+b)) =
    a*(f-(c*f+d*g))+b*(g-(c*f+d*g)) := by grind

theorem two_stage (a b d u v f : Int) :
    f*(b*(a*d+u)+v)=(a*(b*f))*d+(b*f)*u+f*v := by grind

theorem signed_price (a b hi lo w : Int) (ha : a ≤ hi) (hb : lo ≤ b) (hw : 0 ≤ w) :
    w*a-w*b ≤ w*(hi-lo) := by
  rw [← Int.mul_sub]
  exact Int.mul_le_mul_of_nonneg_left (by omega) hw

theorem yield_fixed (u v t r : Int) (h : u = r*v) :
    t*u=r*(t*v) := by grind

theorem combine (x y a b r : Int) (hx : x ≤ r*a) (hy : y ≤ r*b) :
    x+y ≤ r*(a+b) := by rw [Int.mul_add]; omega

theorem zero_branch (a b : Nat) (h : a+b=0) :
    a = 0 ∧ b = 0 := by omega

theorem match_bound (c m w W : Nat) (hw : w ≤ W) :
    c*w+m*W = (c+m)*w + m*(W-w) := by
  rw [Nat.add_mul, Nat.add_assoc, ← Nat.mul_add, Nat.add_sub_of_le hw]

theorem intercept (a b c d : Int) :
    (a+c)*(b+d)-(a+d)*(b+c)=(a-b)*(d-c) := by grind

theorem separate (x y p q r s : Int)
    (h : x*q = y*p) (k : x*s = y*r) (d : p*s ≠ r*q) :
    y = 0 := by
  have z : y*(p*s-r*q)=0 := by
    rw [Int.mul_sub, ← Int.mul_assoc, ← Int.mul_assoc, ← h, ← k]
    grind
  rcases Int.mul_eq_zero.mp z with e|e
  · exact e
  · omega

theorem trit_price (x : Nat) :
    x%9=2 ↔ x%3=2 ∧ ((2*x-1)/3)%3=1 := by omega

theorem odds_numerator (k r : Int) :
    k*r*(1+r)-r*(1+k*r)=(k-1)*r := by grind

theorem odds_gap (s r : Int) :
    (1+r)*(1+s*s*r) - r*(1+s)*(1+s) = (1-s*r)*(1-s*r) := by grind

theorem parity : 9*5 - 1*5 = 4*10 ∧ 9*9 = 81 := by decide

end Primorial.MasterPrecision
#print axioms Primorial.MasterPrecision.centre
#print axioms Primorial.MasterPrecision.centred_pair
#print axioms Primorial.MasterPrecision.two_stage
#print axioms Primorial.MasterPrecision.signed_price
#print axioms Primorial.MasterPrecision.yield_fixed
#print axioms Primorial.MasterPrecision.combine
#print axioms Primorial.MasterPrecision.zero_branch
#print axioms Primorial.MasterPrecision.match_bound
#print axioms Primorial.MasterPrecision.intercept
#print axioms Primorial.MasterPrecision.separate
#print axioms Primorial.MasterPrecision.trit_price
#print axioms Primorial.MasterPrecision.odds_numerator
#print axioms Primorial.MasterPrecision.odds_gap
#print axioms Primorial.MasterPrecision.parity
