import Std

/-! Terminal V rails.  Scalar flux telescoping, dipole arithmetic, and
    computations on legal words.  No analytic Fourier API is assumed. -/
namespace Primorial.RailCurrent

def rail (z : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => rail z n + z n

theorem telescope (z : Nat → Int) (n : Nat) :
    rail (fun j => z j - z (j+1)) n = z 0 - z n := by
  induction n with
  | zero => simp [rail]
  | succ n ih => rw [rail, ih]; omega

theorem leakage (u b h p d : Int) (step : h - d * p = b) :
    (h - u) - d * (p - u) = b - (1 - d) * u := by
  rw [Int.mul_sub, Int.sub_mul, Int.one_mul]
  omega

def v (x : Nat) := 4 * x + 1

theorem height (x : Nat) : 3 * v x + 1 = 4 * (3 * x + 1) := by
  unfold v
  omega

inductive Letter where
  | A | C | V
open Letter

def walk (x : Nat) : List Letter → Option Nat
  | [] => some x
  | A :: w => if x % 3 = 2 then walk ((2*x - 1)/3) w else none
  | C :: w => if x % 3 = 1 then walk ((4*x - 1)/3) w else none
  | V :: w => walk (v x) w

theorem starters :
    walk 1 [V,A,V,C] = some 17 ∧ walk 1 [V,A,V,V,A] = some 35 := by
  decide

def clock (x q : Nat) : Nat → List Nat
  | 0 => []
  | n+1 => x % q :: clock (v x) q n

theorem joined_clock : clock 1 9 4 ++ clock 17 9 5 = [1,5,3,4,8,6,7,2,0] := by
  decide

theorem aligned_clock : clock 17 9 5 = clock 35 9 5 ∧
    clock 17 9 5 = [8,6,7,2,0] := by
  decide

theorem dipole_cap (d q : Int) :
    4 * (d * (q - d)) = q*q - (q - 2*d)*(q - 2*d) := by
  grind

theorem odd_cap (d m : Int) : d * (2*m+1 - d) ≤ m * (m+1) := by
  have pos : 0 ≤ (m-d)*(m-d+1) := by
    by_cases h : d ≤ m
    · exact Int.mul_nonneg (by omega) (by omega)
    · have hpos : 0 ≤ (d-m)*(d-m-1) := Int.mul_nonneg (by omega) (by omega)
      grind
  grind

theorem dipole_increment (a b r : Int) :
    (1-r*a)*(1-b) - (1-a)*(1-r*b) = (1-r)*(a-b) := by
  grind

theorem aligned_tv : 5 * (9*2 - 10) + 4 * 10 = 2 * (2 * (5*4)) := by
  decide

theorem three_tones : (List.range 3).map (fun t =>
    ((9 + 4*t)%3, (19 + 8*t)%3)) = [(0,1),(1,0),(2,2)] := by
  decide

theorem phase_words :
    walk 7 [C] = some 9 ∧ walk 7 [V,A] = some 19 := by
  decide

theorem shared_slope (t : Nat) :
    walk (7 + 9*t) [C,V,C] = some (49 + 64*t) ∧
    walk (7 + 9*t) [V,A,V,A] = some (51 + 64*t) := by
  simp only [walk]
  rw [ite_eq_left (by omega), ite_eq_left (by unfold v; omega),
      ite_eq_left (by unfold v; omega), ite_eq_left (by unfold v; omega)]
  unfold v
  simp only [Option.some.injEq]
  omega

theorem clock_repeat (x : Nat) : v (v (v x)) % 9 = (x + 3) % 9 := by
  unfold v
  omega

theorem factor_nine :
    3 * (64^2 - 1) * 1387 = 5 * (64^2 + 64 + 1) * 819 := by
  decide

theorem factor_three :
    3 * (4^2 - 1) * 7 = 5 * (4^2 + 4 + 1) * 3 := by
  decide

end Primorial.RailCurrent

#print axioms Primorial.RailCurrent.telescope
#print axioms Primorial.RailCurrent.leakage
#print axioms Primorial.RailCurrent.height
#print axioms Primorial.RailCurrent.starters
#print axioms Primorial.RailCurrent.joined_clock
#print axioms Primorial.RailCurrent.aligned_clock
#print axioms Primorial.RailCurrent.dipole_cap
#print axioms Primorial.RailCurrent.odd_cap
#print axioms Primorial.RailCurrent.dipole_increment
#print axioms Primorial.RailCurrent.aligned_tv
#print axioms Primorial.RailCurrent.three_tones
#print axioms Primorial.RailCurrent.phase_words
#print axioms Primorial.RailCurrent.shared_slope
#print axioms Primorial.RailCurrent.clock_repeat
#print axioms Primorial.RailCurrent.factor_nine
#print axioms Primorial.RailCurrent.factor_three
