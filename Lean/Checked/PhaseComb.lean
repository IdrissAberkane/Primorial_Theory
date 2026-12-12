import Std

/-! CH04.EX002. All pure prefixes in the first positive lap of the 27-tick wheel. -/

namespace Primorial.PhaseComb

def advance (x : Nat) : Nat → Nat
  | 0 => x
  | n+1 => 4 * advance x n + 1

def orbit (n : Nat) : Nat := advance 1 n

theorem ray_shift (y p : Nat) (h : y % 27 = orbit p % 27) (s : Nat) :
    advance y s % 27 = orbit (p+s) % 27 := by
  induction s with
  | zero => exact h
  | succ s ih =>
    change (4 * advance y s + 1) % 27 = (4 * orbit (p+s) + 1) % 27
    omega

theorem wheel :
    orbit 27 % 27 = 1 ∧
    ((List.range 27).map fun t => orbit t % 27).eraseDups.length = 27 := by
  decide

/-- Each row gives the letter multiplier (2 for A, 4 for C, 0 for no action)
    and the successive output phases. Row zero starts at the integer V(1). -/
def rows : List (Nat × List Nat) :=
  [(2,[11]), (0,[]), (4,[1]),
   (2,[16,15]), (0,[]), (4,[17]),
   (2,[9]), (0,[]), (4,[12,13]),
   (2,[26]), (0,[]), (4,[4]),
   (2,[22,19,23]), (0,[]), (4,[11]),
   (2,[6]), (0,[]), (4,[24,14]),
   (2,[14]), (0,[]), (4,[7]),
   (2,[1,11]), (0,[]), (4,[5]),
   (2,[3]), (0,[]), (4,[9,21,25])]

/-- At the end, one more action of the same kind must be illegal. -/
def maximal (b x : Nat) : List Nat → Bool
  | [] => b*x % 3 != 1
  | p :: ps =>
    let y := (b*x - 1) / 3
    3*y + 1 == b*x && p < 27 && orbit p % 27 == y % 27 && maximal b y ps

def valid (i b : Nat) (ps : List Nat) : Bool :=
  let x := orbit (i+1)
  if ps.isEmpty then b == 0 && x % 3 == 0
  else (b == 2 || b == 4) && maximal b x ps

theorem first_lap :
    rows.length = 27 ∧
    rows.zipIdx.all (fun r => valid r.2 r.1.1 r.1.2) = true := by
  decide

def phases := rows.flatMap Prod.snd

theorem totals :
    (rows.filter fun r => !r.2.isEmpty).length = 18 ∧
    phases.length = 26 ∧ phases.eraseDups.length = 21 := by
  decide

def count (b j : Nat) := (rows.filter fun r => r.1 == b && j ≤ r.2.length).length

theorem layers :
    [count 2 1, count 2 2, count 2 3] = [9,3,1] ∧
    [count 4 1, count 4 2, count 4 3] = [9,3,1] := by
  decide

end Primorial.PhaseComb

#print axioms Primorial.PhaseComb.ray_shift
#print axioms Primorial.PhaseComb.wheel
#print axioms Primorial.PhaseComb.first_lap
#print axioms Primorial.PhaseComb.totals
#print axioms Primorial.PhaseComb.layers
