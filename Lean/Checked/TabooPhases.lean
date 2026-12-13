import Std

/-! Integer parts of the reconstruction by second differences. -/
namespace Primorial.TabooPhases

def geometric (x : Int) : Nat → Int
  | 0 => 0
  | n+1 => geometric x n + x^n

theorem unit_sum (n : Nat) : geometric 1 n = n := by
  induction n with
  | zero => rfl
  | succ n ih => simp [geometric, ih, Int.one_pow]

theorem conjugate_bound (u m r : Nat) (h : r*r ≤ u*u*(m*m)) :
    r ≤ u*m := by
  have he : u*u*(m*m)=(u*m)*(u*m) := by grind
  rw [he] at h
  by_cases h0 : r ≤ u*m
  · exact h0
  · have hh : u*m < r := by omega
    exact False.elim (Nat.not_lt_of_ge h (Nat.mul_lt_mul_of_lt_of_lt hh hh))

theorem coordinate_shift (x y z a : Int) :
    (x+a)+(y+a)-2*(z+a) = x+y-2*z := by omega

theorem phase_square (x y z w : Int) :
    x*x*z = y*y*w → x^2*z-y^2*w = 0 := by grind

theorem derivative_obstruction (q n f g u v : Int)
    (h : q*u + q*n*v = q*f-g) : g = q*(f-u-n*v) := by grind

theorem triple_normalization (p b : Int) :
    (p*b)^3 = p^3*b^3 := by grind

def left : List Nat := [0,1,2,3,6,10]
def right : List Nat := [0,1,2,4,5,8]
def hits (s : List Nat) (h : Nat) : Nat :=
  (s.filter fun i => s.contains ((i+h)%13)).length

theorem same_pairs :
    (List.range 13).map (hits left) = (List.range 13).map (hits right) := by
  decide

def triples (s : List Nat) : Nat :=
  (s.filter fun i => s.contains ((i+1)%13) && s.contains ((i+2)%13)).length

theorem distinct_triples : triples left = 2 ∧ triples right = 1 := by decide

theorem third_moment (a b : Int) :
    a + 6*2 - (b + 6*1) = a-b + 6 := by omega

theorem strict_rounding (x n m d : Int) (hd : 0 < d)
    (a : -d < x-2*d*n) (b : x-2*d*n < d)
    (c : -d < x-2*d*m) (e : x-2*d*m < d) : n=m := by
  have h₁ : n < m → d*(n+1) ≤ d*m :=
    fun h => Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  have h₂ : m < n → d*(m+1) ≤ d*n :=
    fun h => Int.mul_le_mul_of_nonneg_left (by omega) (by omega)
  grind

theorem sample_exponent (b q : Nat) (h : b ≤ q) :
    b^5 ≤ q^5 := Nat.pow_le_pow_left h 5

theorem median_bound (k : Nat) : 2^(2*k) * 2^(2*k) = 16^k := by
  rw [Nat.pow_mul]
  rw [← Nat.mul_pow]

theorem omitted_triples (q s : Int) :
    q*(q^2-9*q+27-s)-(q-3)^3 = 27-q*s := by grind

theorem centred_values : (-4 : Int)^2+(-1)^2+5^2=42 ∧
    (-4 : Int)*(-1)*5=20 := by decide

theorem stabilizer (a q t u : Int) (h2 : a^2=1+q*t) (h3 : a^3=1+q*u) :
    a-1=q*(u-a*t) := by grind

theorem energy_constant : 71*(13 : Nat)^6 < 343*10^6 ∧
    13*(71 : Nat)-27^2=194 := by decide

end Primorial.TabooPhases
#print axioms Primorial.TabooPhases.unit_sum
#print axioms Primorial.TabooPhases.conjugate_bound
#print axioms Primorial.TabooPhases.coordinate_shift
#print axioms Primorial.TabooPhases.phase_square
#print axioms Primorial.TabooPhases.derivative_obstruction
#print axioms Primorial.TabooPhases.triple_normalization
#print axioms Primorial.TabooPhases.same_pairs
#print axioms Primorial.TabooPhases.distinct_triples
#print axioms Primorial.TabooPhases.third_moment
#print axioms Primorial.TabooPhases.strict_rounding
#print axioms Primorial.TabooPhases.sample_exponent
#print axioms Primorial.TabooPhases.median_bound
#print axioms Primorial.TabooPhases.omitted_triples
#print axioms Primorial.TabooPhases.centred_values
#print axioms Primorial.TabooPhases.stabilizer
#print axioms Primorial.TabooPhases.energy_constant
