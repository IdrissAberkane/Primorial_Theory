import Std

namespace Primorial.ChineseOvershoot

theorem clip (a r d : Int) (h : 0 ≤ r) (s : r < d) :
    a + r - d < a ∧ a ≤ a + r := by omega

theorem refine (a d k : Int) (hd : 0 < d) (hk : 0 ≤ k) :
    a ≤ a + d*k := by have := Int.mul_nonneg (show 0 ≤ d by omega) hk; omega

theorem entry (q : Int) : (q*q-q*q) = 0 := by omega

theorem boundary (q r : Int) :
    (r+1)*(r+1-q)-r*(r-q) = 2*r-(q-1) := by grind

theorem thirty : (2^29-1)%651=325 ∧ (2^25-1)%651=589 ∧
    (2^28-1)%651=162 ∧ (2^24-1)%651=294 := by decide

theorem successor (x : Nat) : 2^(x+1)-1=2*(2^x-1)+1 := by
  rw [Nat.pow_succ]
  have := Nat.pow_pos (by decide : 0 < 2) (n:=x)
  omega

theorem mirror (w z t d : Int) (h : d*(z+1) = 1+t*w) :
    d*z = t*w-(d-1) := by grind

theorem flip (t d w : Int) (s : d ≤ w) (a : d+2 ≤ 2*t) (u : 0 < d) :
    d*w < 2*(t*w-(d-1)) := by
  have := Int.mul_nonneg (show 0 ≤ 2*t-d-2 by omega) (show 0 ≤ w by omega)
  grind

theorem offset (a b : Int) : (a-1)+1 = a ∧ b-(b-a)=a := by omega

theorem reverse_weight (q r : Nat) (h : r ≤ q) :
    2^r * 2^(q-r) = (2:Nat)^q := by rw [← Nat.pow_add,Nat.add_sub_of_le h]

theorem primitive (m q r a : Int) :
    q*((a-1)-r) - r*(m-q) = q*(a-1)-r*m := by grind

theorem telescoping (u v r q : Int) :
    (q*u-r)+(q*(v-u)-1)=q*v-(r+1) := by grind

theorem area (x h : Int) : max (x-h) 0-max (h-x) 0=x-h := by omega

theorem retention (n r m d : Int) (a : r ≤ m) (b : m ≤ n) (c : n-m ≤ d) :
    r ≤ n ∧ n-r ≤ d+(m-r) := by omega

theorem moments (a b : Int) :
    (2*a-b)^2+a*b-b^2 = a*(4*a-3*b) := by grind

theorem doubling (j k p : Int) : (2*j+k*p)-j = j+k*p := by omega

theorem hybrid_gap (a b : Int) (s : 0 < a) (h : (2*a-b)^2+a*b ≤ b^2) :
    4*a ≤ 3*b := by
  have w := moments a b
  by_cases v : 4*a ≤ 3*b
  · exact v
  have := Int.mul_pos s (show 0 < 4*a-3*b by omega)
  omega

theorem expansion (l d q : Int) :
    l*q+(d-l) = l*(q-1)+d := by grind

theorem fibre_difference (u v s : Int) :
    (1+s*u)*(1+s*v)-(1+s*u) = s*(v*(1+s*u)) := by grind

theorem resonance (h k a c d : Int) : h*d+k*(a*c*d) = (h+a*c*k)*d := by grind

theorem information (d a b i r j : Int) (h : a+b+i+r=d+j)
    (hi : 0 ≤ i) (hr : 0 ≤ r) (e : Int) (ha : d-e ≤ a) :
    b ≤ e+j := by omega

theorem excess (a b u v e : Int) (h : a*b ≤ u*v+e) :
    a*b-u*v ≤ e := by omega

end Primorial.ChineseOvershoot

#print axioms Primorial.ChineseOvershoot.clip
#print axioms Primorial.ChineseOvershoot.refine
#print axioms Primorial.ChineseOvershoot.entry
#print axioms Primorial.ChineseOvershoot.boundary
#print axioms Primorial.ChineseOvershoot.thirty
#print axioms Primorial.ChineseOvershoot.successor
#print axioms Primorial.ChineseOvershoot.mirror
#print axioms Primorial.ChineseOvershoot.flip
#print axioms Primorial.ChineseOvershoot.offset
#print axioms Primorial.ChineseOvershoot.reverse_weight
#print axioms Primorial.ChineseOvershoot.primitive
#print axioms Primorial.ChineseOvershoot.telescoping
#print axioms Primorial.ChineseOvershoot.area
#print axioms Primorial.ChineseOvershoot.retention
#print axioms Primorial.ChineseOvershoot.moments
#print axioms Primorial.ChineseOvershoot.doubling
#print axioms Primorial.ChineseOvershoot.hybrid_gap
#print axioms Primorial.ChineseOvershoot.expansion
#print axioms Primorial.ChineseOvershoot.fibre_difference
#print axioms Primorial.ChineseOvershoot.resonance
#print axioms Primorial.ChineseOvershoot.information
#print axioms Primorial.ChineseOvershoot.excess
