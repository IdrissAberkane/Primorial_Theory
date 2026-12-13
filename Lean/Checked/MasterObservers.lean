import Std

/-! Order statistics of prime labels and the mixed-grid observation budget. -/
namespace Primorial.MasterObservers

theorem prefix_count (k m j : Nat) (h : j ≤ m) :
    (min j m)^k = j^k := by rw [show min j m = j by omega]

theorem ordered_test (x y b : Int) (h : y ≤ x) (g : b ≤ y) :
    0 ≤ y-b ∧ y-b ≤ x-b := by omega

theorem two_draws :
    4400 * ((3+6+15)*16+9*9) * 25 =
    4400 * 9 * 33 * 16 + 2291 * 33 * 16 * 25 := by decide

theorem threshold_value (x y a : Int) (h : a = 1) :
    x*x+y*a-y = x*x := by rw [h]; grind

theorem derivative_cancel (k z u : Int) :
    2*z + (k*u-2*z) - k = k*(u-1) := by grind

theorem common_limit (x y a δ : Int) (h : a ≤ x) (g : a ≤ y)
    (hx : x ≤ a+δ) (hy : y ≤ a+δ) : x-y ≤ δ ∧ y-x ≤ δ := by omega

theorem fail_union (a b k : Nat) (h : a ≤ k*b) :
    a+b ≤ (k+1)*b := by rw [Nat.add_mul, Nat.one_mul]; omega

theorem selection_square (a b x y : Int) :
    (a*a+b*b)*(x*x+y*y) - (a*x+b*y)^2 = (a*y-b*x)^2 := by grind

theorem overlap (m r d : Int) :
    ((d-r)*m^2+r*(m+1)^2)*d - (d*m+r)^2 = r*(d-r) := by grind

theorem centered_diff (a b c d : Int) :
    a*d-b*c = (a-b)*d+b*(d-c) := by grind

theorem determinant_separation (q r m e : Nat) (h : 1 ≤ e) (g : e*m < q*r) :
    m < q*r := by
  have t := Nat.mul_le_mul_right m h
  rw [Nat.one_mul] at t
  omega

theorem nonzero_grid (q : Nat) (h : 2 ≤ q) :
    2*q ≤ 4*(q-1) := by omega

end Primorial.MasterObservers
#print axioms Primorial.MasterObservers.prefix_count
#print axioms Primorial.MasterObservers.ordered_test
#print axioms Primorial.MasterObservers.two_draws
#print axioms Primorial.MasterObservers.threshold_value
#print axioms Primorial.MasterObservers.derivative_cancel
#print axioms Primorial.MasterObservers.common_limit
#print axioms Primorial.MasterObservers.fail_union
#print axioms Primorial.MasterObservers.selection_square
#print axioms Primorial.MasterObservers.overlap
#print axioms Primorial.MasterObservers.centered_diff
#print axioms Primorial.MasterObservers.determinant_separation
#print axioms Primorial.MasterObservers.nonzero_grid
