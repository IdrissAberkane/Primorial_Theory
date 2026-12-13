import Std

/-! Integer steps in the Legendre window conductor calculation. -/
namespace Primorial.ConductorLaw

theorem boundary (m d r : Int) :
    (m*d+r)^2 + r*(d-r) - d*(m*d+r) = d*m*((m-1)*d+2*r) := by
  grind

theorem no_pairs (l d : Int) : l^2 + l*(d-l) = l*d := by grind

theorem two_axes (a b c d : Int) :
    (a+b+c+d) - (a+b) - (a+c) + a = d := by omega

theorem small_sieve (l : Int) :
    (30-l) - (15-l) - (10-l) - (6-l)
    + (5-l) + (3-l) + (2-l) - (1-l) = 8 := by omega

def geom (q : Int) : Nat → Int
  | 0 => 1
  | n+1 => geom q n + q^(n+1)

theorem compensation (q : Int) (n : Nat) :
    (q-1)*geom q n + 1 = q^(n+1) := by
  induction n with
  | zero => simp [geom, Int.pow_succ]
  | succ n ih =>
    rw [geom, Int.pow_succ q (n+1)]
    grind

theorem ratio_example : 28660*3744 = (7165 : Nat)*156*96 := by decide

theorem mixed (u v w z : Int) :
    (u-v-w+z) - (u-v) - (u-w) + u = z := by omega

theorem lower (a b c d A B C D : Int) (ha : a ≤ A)
    (hb : -b ≤ B) (hc : -c ≤ C) (hd : d ≤ D) :
    a-b-c+d ≤ A+B+C+D := by omega

theorem conditioning (p l a : Int) :
    p*a-(p-l)*a = l*a := by grind

theorem omission (q m : Int) : (q-1)*m + m = q*m := by grind

theorem local_factor (q : Int) :
    (q-1) + 1 = q ∧ (q-1)+1-q = 0 := by omega

theorem euler_cancel (q x : Int) :
    q*(q-1) + x - x^2 = (q-x)*(q-1+x) := by grind

theorem variance_term (q : Int) : q^2 - q = q*(q-1) := by grind

#print axioms boundary
#print axioms no_pairs
#print axioms two_axes
#print axioms small_sieve
#print axioms compensation
#print axioms ratio_example
#print axioms mixed
#print axioms lower
#print axioms conditioning
#print axioms omission
#print axioms local_factor
#print axioms euler_cancel
#print axioms variance_term

end Primorial.ConductorLaw
