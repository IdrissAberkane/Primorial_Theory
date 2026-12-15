import Std

/-! Book V. Repair costs and discrete summation by parts around a closed walk. -/
namespace Primorial.BoundaryTurns

-- a is the relative number of alternative output cells, (d-1)/d.
theorem square_budget (a d e : Rat) (h : a*e ≤ 2*a*d-d*d) :
    (a-d)^2 ≤ a*(a-e) := by
  rw [show (a-d)^2 = a*a-(2*a*d-d*d) by grind,
      show a*(a-e) = a*a-a*e by grind]
  grind

def total (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => total f n + f n

-- t i labels the outgoing edge at vertex i. On a closed walk t n = t 0.
theorem switches (k t : Nat → Int) (n : Nat) :
    total (fun i => t i * (k i - k (i+1))) n =
    total (fun i => (t (i+1) - t i) * k (i+1)) n
    + t 0 * k 0 - t n * k n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [total, total, ih]
    grind

theorem closed (k t : Nat → Int) (n : Nat)
    (hk : k n = k 0) (ht : t n = t 0) :
    total (fun i => t i * (k i - k (i+1))) n =
    total (fun i => (t (i+1) - t i) * k (i+1)) n := by
  rw [switches, hk, ht]
  omega

def hole (top right : Int) : Int :=
  -1 + total (fun i =>
    [0,top,right,0].getD i 0 *
    ([0,0,1,0,0].getD i 0 - [0,0,1,0,0].getD (i+1) 0)) 4

theorem clockwise :
    (hole 0 0, hole 1 0, hole 0 1, hole 1 1) = (-1,-2,0,-1) := by
  decide +kernel

end Primorial.BoundaryTurns
#print axioms Primorial.BoundaryTurns.square_budget
#print axioms Primorial.BoundaryTurns.switches
#print axioms Primorial.BoundaryTurns.closed
#print axioms Primorial.BoundaryTurns.clockwise
