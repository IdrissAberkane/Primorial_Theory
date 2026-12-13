import Std

/-! Local finite algebra for the rough-number decomposition and its delayed recursion. -/
namespace Primorial.TabooRough

theorem repeated (x q : Nat) (hq : 0 < q) :
    x / (q*q) ≤ x / q := by
  apply Nat.div_le_div_left
  · have := Nat.mul_le_mul_left q hq
    simpa using this
  · exact hq

theorem strict_cut (p q r x : Nat) (h : p < q) (j : p < r)
    (k : x ≤ p*p) : x < q*r := by
  have a := Nat.mul_le_mul h j
  grind

theorem powers (q x n j : Nat) (h : j ≤ n) :
    q^j*(q^(n-j)*x) = q^n*x := by
  rw [← Nat.mul_assoc, ← Nat.pow_add, Nat.add_sub_of_le h]

theorem layer_remainder (h b : Int) :
    (h-b) + b = h := by omega

theorem split (x p h b : Int) :
    x*h - p*b = x*(h-b) + (x-p)*b := by grind

def survives (n : Nat) : Bool :=
  [2,3,5,7,11,13].all fun q => n % q != 0

theorem legendre :
    (((List.range 156).map (fun n => n+14)).filter survives).length = 33 := by
  decide +kernel

theorem expectation :
    156 * (1*2*4*6*10*12) * 77 = 2304 * (2*3*5*7*11*13) := by decide

theorem quarter (q j : Int) :
    q*q - 4*j*(q-j) = (q-2*j)*(q-2*j) := by grind

theorem endpoint : 1+321+97 = 419 ∧ 3101+2260+118 = 5479 := by decide

theorem convex_gap (n d t z y a : Int) :
    (n+1)*(n*d*z+t*y-(n*d+t)*a) - n*(n*d+t)*(z-a)
      = n*(d-t)*(z-a)+(n+1)*t*(y-a) := by grind

theorem tail (x y p : Int) (h : x = y+p) (hp : 0 ≤ p) :
    y ≤ x := by omega

theorem fold (u v p : Int) (h : p = u+v) : 2*u = p+(u-v) := by omega

theorem two_sides (p n d : Int) (h : d = p-n) :
    2*p = p+n+d ∧ 2*n = p+n-d := by omega

theorem concentration (r b c a : Int) :
    (r*b+a) - (r+c)*b = a-c*b := by grind

theorem inside (x y z p : Int) (h : p = x+y+z)
    (hx : 4*x ≤ p) (hz : 4*z ≤ p) : p ≤ 2*y := by omega

end Primorial.TabooRough
#print axioms Primorial.TabooRough.repeated
#print axioms Primorial.TabooRough.strict_cut
#print axioms Primorial.TabooRough.powers
#print axioms Primorial.TabooRough.layer_remainder
#print axioms Primorial.TabooRough.split
#print axioms Primorial.TabooRough.legendre
#print axioms Primorial.TabooRough.expectation
#print axioms Primorial.TabooRough.quarter
#print axioms Primorial.TabooRough.endpoint
#print axioms Primorial.TabooRough.convex_gap
#print axioms Primorial.TabooRough.tail
#print axioms Primorial.TabooRough.fold
#print axioms Primorial.TabooRough.two_sides
#print axioms Primorial.TabooRough.concentration
#print axioms Primorial.TabooRough.inside
