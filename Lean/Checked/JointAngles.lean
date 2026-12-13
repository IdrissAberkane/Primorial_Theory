import Std

/-! Integer components of the same-integer angular tests. -/
namespace Primorial.JointAngles

theorem absorb (d k e : Nat) (h : 3*d ≤ d + 4*(k+e)) :
    d ≤ 2*(k+e) := by omega



theorem spacing (h q r : Nat) (hqr : q < r) : h*q+h ≤ h*r := by
  simpa [Nat.mul_add] using Nat.mul_le_mul_left h (show q+1 ≤ r by omega)

theorem weighted (s c r k : Nat) (hs : s ≤ r*c) (hc : c ≤ k) :
    s ≤ r*k := Nat.le_trans hs (Nat.mul_le_mul_left r hc)

theorem remaining (p q : Nat) (h : q ≤ p) :
    (p-q)*(p+q)+q*q = p*p := by
  obtain ⟨a, rfl⟩ := Nat.exists_eq_add_of_le h
  rw [Nat.add_sub_cancel_left]
  grind

theorem denominator (r a : Nat) :
    (r+a)*(r+a) + 1 = r*r + (2*r*a + a*a + 1) := by grind

theorem pair_num (h k q r : Int) :
    h*r + k*q = (h+k)*q + h*(r-q) := by grind

theorem pair_limit (c j D : Int) :
    (c*(D+j)-c*D) = c*j := by grind

theorem boundary_example :
    106^2 - 103^2 + 1 = 628 ∧
    2*103^2 = 2*10403 + 412 ∧ 2*106^2 = 2*10403 + 1666 ∧
    4*1666 < (10403:Nat) := by decide

theorem linear_cut (h q w : Int) :
    h*(q+w) - h*q = h*w := by grind

theorem remainder (q w : Int) :
    q*q = (q-w)*(q+w)+w*w := by grind

theorem two_sums (a b c d : Int) (h : a+b=c+d) :
    a*a+b*b-c*c-d*d = 2*(c*d-a*b) := by
  have hh : (a+b)*(a+b) = (c+d)*(c+d) := by rw [h]
  grind

theorem quartet (q a b : Int) :
    (q+a)*(q+b)*(q+a+b) + q*(q+a)*(q+b) -
    q*(q+b)*(q+a+b) - q*(q+a)*(q+a+b) = a*b*(2*q+a+b) := by grind

theorem example_quartet :
    1019+1033 = 1021+1031 ∧
    10*1450^2*49248 < (1019*1021*1031*1033:Nat) := by decide

end Primorial.JointAngles
#print axioms Primorial.JointAngles.absorb
#print axioms Primorial.JointAngles.spacing
#print axioms Primorial.JointAngles.weighted
#print axioms Primorial.JointAngles.remaining
#print axioms Primorial.JointAngles.denominator
#print axioms Primorial.JointAngles.pair_num
#print axioms Primorial.JointAngles.pair_limit
#print axioms Primorial.JointAngles.boundary_example
#print axioms Primorial.JointAngles.linear_cut
#print axioms Primorial.JointAngles.remainder
#print axioms Primorial.JointAngles.two_sums
#print axioms Primorial.JointAngles.quartet
#print axioms Primorial.JointAngles.example_quartet
