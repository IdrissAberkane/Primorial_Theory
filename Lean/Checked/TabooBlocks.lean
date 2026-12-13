import Std

/-! Integer steps in the alternating sieve, the stopping argument and the slice law. -/
namespace Primorial.TabooBlocks

theorem alternate_three (h : Int) :
    6 - 6*h + 3*h*(h-1) - h*(h-1)*(h-2) =
    -(h-1)*(h-2)*(h-3) := by grind

theorem product_gap (a b x y : Int) :
    a*b-x*y = (a-x)*b + x*(b-y) := by grind

theorem two_blocks (a b x y r s : Int)
    (hx : x ≤ a) (hx0 : 0 ≤ x) (hb : 0 ≤ b)
    (hy : y ≤ b) (hr : a-x ≤ r) (hs : b-y ≤ s) :
    a*b - r*b - a*s ≤ x*y := by
  have h1 := Int.mul_le_mul_of_nonneg_right hr hb
  have h2 := Int.mul_le_mul_of_nonneg_right hx (show 0 ≤ b-y by omega)
  have h3 := Int.mul_le_mul_of_nonneg_left hs (show 0 ≤ a by omega)
  grind

theorem boundary_count : (1+19+171+969)*(1+6+15+20+15+6) = 73080 := by decide

theorem widths (x y : Int) : x*(1+y)+y*(1+x) = x+y+2*x*y := by grind

theorem residual_budget (r q a : Int) (h : a*q ≤ r) :
    (a-1)*r ≤ a*(r-q) := by grind

theorem stop_margin (r q a : Int) (h : a*q ≤ r) :
    (a-1)*q ≤ r-q := by grind

theorem residual_example : 140 < 7^3 ∧ 5^3 ≤ 140 ∧ 38-6 = 32 := by decide

theorem recursion (n m a b c d : Int) :
    (n-a-b)-(m-c-d) = (n-m)-(a-c)-(b-d) := by omega

theorem quotient_error (a b h k : Int) :
    (a+h)*b-(b+k)*a = h*b-k*a := by grind

theorem shifts_example : 9*1001*128 = 182*192*33 ∧
    4*128*429 = 13*33*512 := by decide

theorem slice_length (l q m j : Nat) (h : l = m*q+j) (hj : j < q) :
    m*q ≤ l ∧ l < (m+1)*q := by
  rw [h, Nat.add_mul, Nat.one_mul]
  omega

theorem slice_product (a b c : Int) :
    (1+a)*(1+b)-(1+c) = a+b+a*b-c := by grind

theorem slice_example : 4+3+3+3 = 13 ∧ 4*4 = 13+3 ∧ 4*3+1 = 13 := by decide

end Primorial.TabooBlocks

#print axioms Primorial.TabooBlocks.alternate_three
#print axioms Primorial.TabooBlocks.product_gap
#print axioms Primorial.TabooBlocks.two_blocks
#print axioms Primorial.TabooBlocks.boundary_count
#print axioms Primorial.TabooBlocks.widths
#print axioms Primorial.TabooBlocks.residual_budget
#print axioms Primorial.TabooBlocks.stop_margin
#print axioms Primorial.TabooBlocks.residual_example
#print axioms Primorial.TabooBlocks.recursion
#print axioms Primorial.TabooBlocks.quotient_error
#print axioms Primorial.TabooBlocks.shifts_example
#print axioms Primorial.TabooBlocks.slice_length
#print axioms Primorial.TabooBlocks.slice_product
#print axioms Primorial.TabooBlocks.slice_example
