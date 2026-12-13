import Std

/-! Integer identities for the two observation schedules of the ACV inverse. -/
namespace Primorial.InverseMemory

-- Read zero as a one-bit A. A leading one consumes one more bit.
def completed : List Bool → Nat
  | [] => 0
  | [true] => 0
  | false :: t => 1 + completed t
  | true :: false :: t => 1 + completed t
  | true :: true :: t => completed t

theorem zero_count (u : List Bool) : completed u = u.count false := by
  induction u using completed.induct <;> simp_all [completed, Nat.add_comm]

theorem v_step (x y : Int) (h : x = 4*y + 1) : 3*x+1 = 4*(3*y+1) := by omega

theorem final_x (x y z p b : Int) (a : 3*x + 1 = p * (3*y + 1))
    (h : b*z = 3*y + 1) : (p*b)*z = 3*x + 1 := by
  rw [Int.mul_assoc, h, ← a]

theorem erase_digit {Q x y : Int} :
    (3*Q ∣ (3*x+1) - (3*y+1)) ↔ Q ∣ x-y := by
  rw [show (3*x+1)-(3*y+1) = 3*(x-y) by omega]
  constructor
  · rintro ⟨k, hk⟩
    refine ⟨k, ?_⟩
    rw [Int.mul_assoc] at hk; omega
  · rintro ⟨k, hk⟩
    exact ⟨k, by rw [hk, Int.mul_assoc]⟩

theorem surviving (r n : Nat) : (r-n)-1 = r-(n+1) := by omega

def mag (a : Int) := if a < 0 then -a else a

theorem inverse_norm (x y : Int) : mag (4*x-y) ≤ 4*mag x + mag y := by
  unfold mag; grind

theorem recover (p w z : Int) (h : 4*w = 3*p + z) : 4*w-z = 3*p := by omega

theorem extreme_pair :
    mag 4 + mag (-5) + mag 1 = 5*(mag 1 + mag (-1)) := by decide

theorem rank_drop (r j : Nat) (h : j < r) : 3^(r-j) = 3^(r-(j+1))*3 := by
  have e : r-j = r-(j+1)+1 := by omega
  conv => lhs; rw [e, Nat.pow_succ]

theorem odd_clock : 4*2 = 8 ∧ 4*8 = 21+11 ∧ 4*11 = 2*21+2 := by decide

theorem mass_pair (x : Int) : x + 2*x = 3*x := by omega

theorem square_pair (x : Int) : x*x+(2*x)*(2*x) = 5*x*x := by grind

theorem stationary_square :
    3*(2^2 + 8^2 + 11^2)*7 = 9*21^2 := by decide

theorem spread (x y : Int) : (4*x-y)^2 = 16*x^2 - 8*x*y+y^2 := by grind

theorem two_shifts (a b : Int) : (a+b)^2 - a^2 - b^2 = 2*a*b := by grind

theorem moving_average (s n : Int) : (s-n)^2 = s^2-2*n*s+n^2 := by grind

theorem overlap_floor (n e t : Int) (h : n*n ≤ n*e + 2*t) :
    n*(n-e) ≤ 2*t := by grind

theorem adjacent_scales (n e : Int) (a : e + 1 ≤ n) (b : n ≤ e + 2) :
    1 ≤ n - e ∧ 1 - n ≥ -e-1 := by omega

theorem cubic_gain (x : Int) : (2*x)^3+x^3 = 9*x^3 := by grind

end Primorial.InverseMemory

#print axioms Primorial.InverseMemory.zero_count
#print axioms Primorial.InverseMemory.v_step
#print axioms Primorial.InverseMemory.final_x
#print axioms Primorial.InverseMemory.erase_digit
#print axioms Primorial.InverseMemory.surviving
#print axioms Primorial.InverseMemory.inverse_norm
#print axioms Primorial.InverseMemory.recover
#print axioms Primorial.InverseMemory.extreme_pair
#print axioms Primorial.InverseMemory.rank_drop
#print axioms Primorial.InverseMemory.odd_clock
#print axioms Primorial.InverseMemory.mass_pair
#print axioms Primorial.InverseMemory.square_pair
#print axioms Primorial.InverseMemory.stationary_square
#print axioms Primorial.InverseMemory.spread
#print axioms Primorial.InverseMemory.two_shifts
#print axioms Primorial.InverseMemory.moving_average
#print axioms Primorial.InverseMemory.overlap_floor
#print axioms Primorial.InverseMemory.adjacent_scales
#print axioms Primorial.InverseMemory.cubic_gain
