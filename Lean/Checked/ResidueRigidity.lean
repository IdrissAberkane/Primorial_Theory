import Std

/-! Chapter 13. Integer versions of the comparison arguments in (57)–(64).
    The three edges are parametrized by the legal source, in half-coordinates. -/
namespace Primorial.ResidueRigidity

def close (D x y : Int) : Prop := x - y ≤ D ∧ y - x ≤ D

structure Controlled (f : Int → Int) (D : Int) : Prop where
  a : ∀ t, close D (f (3*t)) (f (2*t))
  c : ∀ t, close D (f (3*t+1)) (f (4*t+1))
  v : ∀ t, close D (f t) (f (4*t-1))

theorem join {a b x y z : Int} (h : close a x y) (k : close b y z) :
    close (a+b) x z := by
  unfold close at *
  omega

theorem seven_edges {f : Int → Int} {D : Int} (hf : Controlled f D) (t : Int) :
    close (7*D) (f (25+64*t)) (f (26+64*t)) := by
  have p := hf.c (1+3*t)
  have q := hf.v (5+12*t)
  have r := hf.c (6+16*t)
  have u := hf.v (4+9*t)
  have v := hf.a (5+12*t)
  have w := hf.v (10+24*t)
  have z := hf.a (13+32*t)
  unfold close at *
  grind

def vert : Nat → Int → Int
  | 0, u => u
  | n+1, u => 4 * vert n u - 1

theorem vert_shift (n : Nat) (u h : Int) :
    vert n (u+h) = vert n u + 4^n*h := by
  induction n with
  | zero => simp [vert]
  | succ n ih => rw [vert, vert, ih, Int.pow_succ]; grind

theorem fixed_slice (n : Nat) (u : Int) :
    3*vert n u - 1 = 4^n*(3*u-1) := by
  induction n with
  | zero => simp [vert]
  | succ n ih => rw [vert, Int.pow_succ]; grind

theorem climb {f : Int → Int} {D : Int} (hf : Controlled f D) (n : Nat) (u : Int) :
    close (n*D) (f u) (f (vert n u)) := by
  induction n with
  | zero => simp [close, vert]
  | succ n ih =>
    have h := join ih (hf.v (vert n u))
    rw [vert]
    rw [Int.natCast_succ, Int.add_mul, Int.one_mul]
    exact h

theorem lifted_pair {f : Int → Int} {D : Int} (hf : Controlled f D) (n : Nat) (t : Int) :
    close ((7 + 2*n)*D) (f (vert n (25+64*t))) (f (vert n (26+64*t))) := by
  have x := climb hf n (25+64*t)
  have y := climb hf n (26+64*t)
  have z := seven_edges hf t
  rw [Int.add_mul, Int.mul_assoc]
  unfold close at *
  omega

theorem digit (h L : Int) (ha : -4*L ≤ 2*h) (hb : 2*h ≤ 4*L) :
    ∃ k : Int, -L ≤ 2*k ∧ 2*k ≤ L ∧ -2 ≤ h-4*k ∧ h-4*k ≤ 2 := by
  by_cases hp : h ≥ 0
  · exact ⟨(h+1)/4, by omega⟩
  · exact ⟨(h+2)/4, by omega⟩

theorem radix_four (D : Int → Int) (c : Int) (hz : D 0 = 0)
    (hs : ∀ k h, -2 ≤ h-4*k → h-4*k ≤ 2 → D h ≤ D k + c)
    (n : Nat) (h : Int) (ha : -(4^n) ≤ 2*h) (hb : 2*h ≤ 4^n) :
    D h ≤ n*c := by
  induction n generalizing h with
  | zero =>
    have he : h = 0 := by simp at ha hb; omega
    simp [he, hz]
  | succ n ih =>
    rw [Int.pow_succ] at ha hb
    obtain ⟨k, a, b, d, e⟩ := digit h (4^n) (by omega) (by omega)
    have h1 := hs k h d e
    have h2 := ih k a b
    rw [Int.natCast_succ, Int.add_mul, Int.one_mul]
    omega

theorem path_cost (b l : Int) :
    b + (1+2*(7+2*b))*l + b = 2*b + (15+4*b)*l := by grind

theorem shift_cost (s : Rat) : 2 + 2*(5+4*s) = 12 + 8*s := by grind

theorem pair_energy (x y : Rat) :
    (x-y)^2 = x*(x-y) + y*(y-x) := by grind

theorem centered_pair (x y c : Rat) :
    (x-y)^2 = (x-c)^2+(y-c)^2-2*(x-c)*(y-c) := by grind

theorem degree_bound (a c : Int) (h : (a = 3 ∧ c = 0) ∨ (a = 0 ∧ c = 3) ∨
    (a = 0 ∧ c = 0)) : a+c+4 ≤ 7 := by omega

def squareSum : Nat → Int
  | 0 => 0
  | n+1 => squareSum n + (n:Int)^2

theorem square_formula (n : Nat) :
    6*squareSum n = (n:Int)*(n-1)*(2*n-1) := by
  induction n with
  | zero => decide
  | succ n ih => rw [squareSum, Int.natCast_succ]; grind

theorem tent_energy (r : Nat) :
    3*(2*squareSum r + (r:Int)^2) = 2*(r:Int)^3 + r := by
  have h := square_formula r
  grind

theorem slope_ratio (r : Nat) :
    2*(r:Int)*(r:Int)^2 ≤ 3*(2*squareSum r + (r:Int)^2) := by
  rw [tent_energy]
  grind

theorem packet_energy :
    2*(344^2 - 336^2 : Int) = 10880 ∧ 2*(344^2 - 315*336 : Int) = 24992 ∧
    2*(344^2 - 315*344 : Int) = 19952 := by decide

theorem example_bound :
    100 * (10880+24992+19952+2 : Nat) < 8 * 6 * 344^2 := by decide

end Primorial.ResidueRigidity
#print axioms Primorial.ResidueRigidity.join
#print axioms Primorial.ResidueRigidity.seven_edges
#print axioms Primorial.ResidueRigidity.vert_shift
#print axioms Primorial.ResidueRigidity.fixed_slice
#print axioms Primorial.ResidueRigidity.climb
#print axioms Primorial.ResidueRigidity.lifted_pair
#print axioms Primorial.ResidueRigidity.digit
#print axioms Primorial.ResidueRigidity.radix_four
#print axioms Primorial.ResidueRigidity.path_cost
#print axioms Primorial.ResidueRigidity.shift_cost
#print axioms Primorial.ResidueRigidity.pair_energy
#print axioms Primorial.ResidueRigidity.centered_pair
#print axioms Primorial.ResidueRigidity.degree_bound
#print axioms Primorial.ResidueRigidity.square_formula
#print axioms Primorial.ResidueRigidity.tent_energy
#print axioms Primorial.ResidueRigidity.slope_ratio
#print axioms Primorial.ResidueRigidity.packet_energy
#print axioms Primorial.ResidueRigidity.example_bound
