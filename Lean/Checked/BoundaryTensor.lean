import Std

/-! Two-child energy and TV, order inversion, cut bounds and integer balancing. -/
namespace Primorial.BoundaryTensor

theorem pair_square (d z : Int) :
    (d+z)^2+(d-z)^2 = 2*d^2+2*z^2 := by grind

theorem same_sign (s t : Int) (hs : 0 ≤ s) (ht : 0 ≤ t) :
    (s+t).natAbs = s.natAbs + t.natAbs := by omega

theorem opposing (s t : Nat) :
    s+t = 2*min s t + (s-t) + (t-s) := by omega

theorem six_inverse (a b c : Int) :
    a + b + (c - a - b) = c := by omega

theorem interaction (a b c : Int) (h : a+b ≤ c) :
    (0 ≤ c-a-b) ∧ (c-a-b = 0 ↔ a+b = c) := by omega

theorem negate_tv : (5 : Int)-3-4 = -2 := by decide

theorem cut (q k e : Int) :
    (q-k)*e^2 + k*e^2 = q*e^2 := by grind

theorem envelope (q k : Int) :
    q^2 - 4*k*(q-k) = (q-2*k)^2 := by grind

theorem same_energy :
    3^2+3^2 = 4^2+1^2+1^2 ∧ 2*(5*3-6) = 18 ∧ 5*4-6 = 14 := by decide

theorem balance (a b : Int) (h : b+1 < a) :
    (a-1)^2+(b+1)^2 < a^2+b^2 := by grind

theorem cost (m h r : Int) :
    (h-r)*m^2+r*(m+1)^2 = h*m^2+r*(2*m+1) := by grind

theorem cut_example (k s : Nat) (hk : k < 5) (hp : 0 < k) (hs : s ≤ 6)
    (h : 5*s-6*k > 8) :
    (k = 1 ∧ 3 ≤ s) ∨ (k = 2 ∧ 5 ≤ s) ∨ (k = 3 ∧ s = 6) := by omega

#print axioms pair_square
#print axioms same_sign
#print axioms opposing
#print axioms six_inverse
#print axioms interaction
#print axioms negate_tv
#print axioms cut
#print axioms envelope
#print axioms same_energy
#print axioms balance
#print axioms cost
#print axioms cut_example

end Primorial.BoundaryTensor
