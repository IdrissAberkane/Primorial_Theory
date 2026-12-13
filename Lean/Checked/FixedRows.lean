import Std

/-! Chapter 20 D. Finite identities for the two prime cutoffs. -/
namespace Primorial.FixedRows

theorem primitive (t x : Int) :
    t*(x+1)-t*(x+t) = t*(1-t) := by grind

theorem seam (a m g : Int) :
    a + m - (a-g) = m + g := by omega

theorem two_halves (a b k : Int) :
    (a-b) + (a-b) = 2*a-2*b ∧ 2*(k-b+a)-2*k = 2*(a-b) := by omega

theorem telescope (a b c d : Int) :
    (a-b)+(b-c)+(c-d)=a-d := by omega

theorem band_gain (c t : Int) :
    (c+t)-c = t ∧ (1-t)*((c+t)-c) = t*(1-t) := by grind

theorem extremum (c t r : Int) (h : r*r = c-2*c*r) :
    (1-2*r)*(c+t)-t*(1-t) = (t-r)*(t-r) := by grind

theorem band_value (a b : Int) (h : b*b=a*a+1) :
    (b-a)^2 = 1-2*(a*b-a*a) := by grind

theorem upper_charge (x w v t : Int) (h : x ≤ v)
    (ht : 0 ≤ t) (hw : t ≤ w) :
    x*w ≤ v*w := by
  exact Int.mul_le_mul_of_nonneg_right h (by omega)

theorem determinant (h l a b c d : Int) :
    h*(b-d) - l*(a-c) = (h*b-l*a)-(h*d-l*c) := by grind

theorem width (Y K M T p U : Nat) (h : T ≤ p) :
    T*(K*M*Y*U) ≤ p*(K*M*Y*U) := Nat.mul_le_mul_right _ h

theorem logarithms : 2*82+11=175 ∧ 3+2+2=7 := by decide

theorem exponents :
    82+9*7=145 ∧ 145 < 2*(82-7) ∧ 2*(82-7) = 150 := by decide

theorem mean_shift (f m z : Int) : f-m = (f-z)-(m-z) := by omega

theorem band_pigeonhole (a b k B : Nat) (ha : a ≤ k) (hb : b ≤ k)
    (h : B ≤ a+b) : B ≤ 2*k := by omega

theorem spin_allowance (a b h : Int) (ha : -h ≤ a ∧ a ≤ h)
    (hb : -h ≤ b ∧ b ≤ h) : -2*h ≤ a+b ∧ a+b ≤ 2*h := by omega

theorem denominator (N K n E : Int) (hn : 0 ≤ n) (h : K ≤ N)
    (hu : n*N ≤ E*K) : n*K ≤ E*K := by
  exact Int.le_trans (Int.mul_le_mul_of_nonneg_left h hn) hu

end Primorial.FixedRows
#print axioms Primorial.FixedRows.primitive
#print axioms Primorial.FixedRows.seam
#print axioms Primorial.FixedRows.two_halves
#print axioms Primorial.FixedRows.telescope
#print axioms Primorial.FixedRows.band_gain
#print axioms Primorial.FixedRows.extremum
#print axioms Primorial.FixedRows.band_value
#print axioms Primorial.FixedRows.upper_charge
#print axioms Primorial.FixedRows.determinant
#print axioms Primorial.FixedRows.width
#print axioms Primorial.FixedRows.logarithms
#print axioms Primorial.FixedRows.exponents
#print axioms Primorial.FixedRows.mean_shift
#print axioms Primorial.FixedRows.band_pigeonhole
#print axioms Primorial.FixedRows.spin_allowance
#print axioms Primorial.FixedRows.denominator
