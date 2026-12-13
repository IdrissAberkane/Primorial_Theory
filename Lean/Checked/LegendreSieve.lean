import Std

/-! Integer components of the zero tests on the Legendre window. -/
namespace Primorial.LegendreSieve

theorem lower_side (q r : Nat) (h : q ≤ r) : q*q ≤ q*r :=
  Nat.mul_le_mul_left q h

theorem strict_exception (q r : Nat) (hq : 0 < q)
    (h : q ≤ r) (ha : q*r ≤ q*q) : q = r := by
  apply Classical.byContradiction
  intro hn
  have hlt : q < r := by omega
  have := Nat.mul_lt_mul_of_pos_left hlt hq
  omega

theorem square_budget (p q : Nat) (h : q ≤ p) : q*q ≤ p*p :=
  Nat.mul_le_mul h h

theorem survival_example : 39-6 = 33 ∧ 33+(6-2) = 37 := by decide

theorem missing_cofactor (q m : Nat) (hq : 0 < q) :
    q*m < q*q ↔ m < q := by
  constructor
  · intro hm
    apply Classical.byContradiction
    intro hn
    have := Nat.mul_le_mul_left q (show q ≤ m by omega)
    omega
  · intro hm
    exact Nat.mul_lt_mul_of_pos_left hm hq

theorem second_impossible (q r n : Nat)
    (h : q ≤ r) (h1 : n < q*q) (h2 : q*r ≤ n) : False := by
  have := lower_side q r h
  omega

theorem omitted (q a : Nat) (h : a < q) : q-1-a+a+1 = q := by omega

theorem product_step (q a : Int) :
    q*a - (q-1)*a = a := by grind

theorem paired_hits (z o t : Nat) :
    2*(z+o+t) + 2*t = 2*z + 2*(o+2*t) := by omega

theorem cap (p a b c : Nat) (h1 : p*p < a*a*a) (h2 : a ≤ b) (h3 : a ≤ c) :
    p*p < a*b*c :=
  Nat.lt_of_lt_of_le h1 (Nat.mul_le_mul (Nat.mul_le_mul_left a h2) h3)

theorem hits_example : 41+2*4 = 49 ∧ 2*4 = 8 := by decide

theorem two_only (N m f z o t : Int)
    (mass : z+o+t=N) (mean : o+2*t=m) (pairs : 2*t=f) :
    2*z=2*N-2*m+f ∧ o=m-f := by omega

theorem remove_one (a b c d : Int) :
    (a-b)-(c-d)=a-b-c+d := by omega

theorem min_sum (a b : Nat) :
    2*min a b + (a-b)+(b-a) = a+b := by omega

theorem common_mass (n l a : Int) :
    2*n*n*n - (2*a*n*n + 2*n*(n-l)*l + a*l*l) =
      2*n*n*n - 2*l*n*n + 2*l*l*n - a*(2*n*n+l*l) := by grind

theorem exact_vector :
    (10+1+20+2)*1001 - 156*(60+6+120+12) = 2145 ∧
    2145*364 = 5*156*1001 := by decide

end Primorial.LegendreSieve

#print axioms Primorial.LegendreSieve.lower_side
#print axioms Primorial.LegendreSieve.strict_exception
#print axioms Primorial.LegendreSieve.square_budget
#print axioms Primorial.LegendreSieve.survival_example
#print axioms Primorial.LegendreSieve.missing_cofactor
#print axioms Primorial.LegendreSieve.second_impossible
#print axioms Primorial.LegendreSieve.omitted
#print axioms Primorial.LegendreSieve.product_step
#print axioms Primorial.LegendreSieve.paired_hits
#print axioms Primorial.LegendreSieve.cap
#print axioms Primorial.LegendreSieve.hits_example
#print axioms Primorial.LegendreSieve.two_only
#print axioms Primorial.LegendreSieve.remove_one
#print axioms Primorial.LegendreSieve.min_sum
#print axioms Primorial.LegendreSieve.common_mass
#print axioms Primorial.LegendreSieve.exact_vector
