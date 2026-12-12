import Std

/-! CH04.PROP004. The first unit of the midpoint launch and pure runs in odd coordinates. -/

namespace Primorial.Midpoint

theorem leading_unit (k : Nat) :
    ∃ a : Int, 2^(3^k) + 1 = 3^(k+1) * (1 + 3*a) := by
  induction k with
  | zero => exact ⟨0, by decide⟩
  | succ k ih =>
    obtain ⟨a, ha⟩ := ih
    let u : Int := 3^k * (1 + 3*a)
    have h : (2 : Int)^(3^k) = 3*u-1 := by
      rw [Int.pow_succ 3 k] at ha
      unfold u
      grind
    refine ⟨a + (1 + 3*a)*(u^2-u), ?_⟩
    rw [Nat.pow_succ 3 k, Int.pow_mul, h, Int.pow_succ 3 (k+1), Int.pow_succ 3 k]
    unfold u
    grind

theorem a_step (x y : Int) (h : 3*y+1 = 2*x) :
    3*(y+1) = 2*(x+1) ∧ 3*(x-y) = x+1 := by
  omega

theorem c_step (x y : Int) (h : 3*y+1 = 4*x) :
    3*(y-1) = 4*(x-1) ∧ 3*(y-x) = x-1 := by
  omega

theorem pure_run (w : Nat → Int) (b : Int) (n : Nat)
    (h : ∀ i < n, 3*w (i+1) = b*w i) :
    3^n * w n = b^n * w 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih (fun i hi => h i (by omega))
    rw [Int.pow_succ, Int.pow_succ, Int.mul_assoc, h n (by omega)]
    grind

theorem early_remainder (H w : Int) :
    3*(1-(1+w)^2) + 2*(H-1) = 2*(H-(1+w)^3) + w^2*(3+2*w) := by
  grind

theorem c_fixed (y : Int) (h : 3*y+1 = 4*1) : y = 1 := by
  omega

def turn : Nat → Nat → Nat
  | 0, x => x
  | d+1, x => 4 * turn d x + 1

def backward (x y d : Nat) : Bool :=
  3*y+1 == 2*x && turn d y % 27 == x % 27

theorem example_27 :
    turn 13 1 = 89478485 ∧
    backward 89478485 59652323 18 ∧
    backward 59652323 39768215 3 ∧
    backward 39768215 26512143 23 := by
  decide

end Primorial.Midpoint

#print axioms Primorial.Midpoint.leading_unit
#print axioms Primorial.Midpoint.a_step
#print axioms Primorial.Midpoint.c_step
#print axioms Primorial.Midpoint.pure_run
#print axioms Primorial.Midpoint.early_remainder
#print axioms Primorial.Midpoint.c_fixed
#print axioms Primorial.Midpoint.example_27
