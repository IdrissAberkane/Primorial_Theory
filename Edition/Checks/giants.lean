import Std

/-! The finite counts and the polynomial that detects an empty window.
    The infinite representation and convergence arguments are in the text. -/
namespace Primorial.Edition.Giants

def hit (n : Nat) : Bool := Nat.gcd (n * (n + 2)) 210 == 1

def phases : List Nat := List.range 210

def marks (u : Nat) : Nat :=
  ((List.range 18).filter fun j => hit (u + j)).length

def bins (us : List Nat) : List Nat :=
  let counts := us.map marks
  [0,1,2].map fun k => counts.count k

example : (phases.filter fun u => hit u && hit (u + 2)) = [] := by decide +kernel
example : (phases.filter fun u => hit u && hit (u + 6)) = [11,101,191] := by decide +kernel

set_option maxHeartbeats 2000000 in
example : bins phases = [24,102,84] := by decide +kernel

example : bins (phases.filter fun u => u % 30 == 12) = [1,2,4] := by decide +kernel
example : bins (phases.filter fun u => u % 30 == 0) = [0,4,3] := by decide +kernel

theorem void_indicator (n : Int) (lo : 0 ≤ n) (hi : n ≤ 2) :
    (1 - n) * (2 - n) = if n = 0 then 2 else 0 := by
  have h : n = 0 ∨ n = 1 ∨ n = 2 := by omega
  rcases h with h | h | h <;> subst n <;> decide

end Primorial.Edition.Giants
