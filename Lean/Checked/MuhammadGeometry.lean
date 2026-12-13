import Std

/-! CH09.THM012 and CH09.PROP006 in the positive odd coordinate. -/
namespace Primorial.MuhammadGeometry

def V (x : Nat) := 4*x + 1

def rise (x : Nat) : Nat → Nat
  | 0 => x
  | j+1 => V (rise x j)

theorem trit (x j : Nat) : rise x j % 3 = (x+j) % 3 := by
  induction j with
  | zero => rfl
  | succ j ih => rw [rise, V]; omega

theorem launches (i : Nat) :
    rise 1 i % 3 = (i+1) % 3 ∧ rise 3 (i-1) % 3 = (i-1) % 3 := by
  rw [trit, trit]
  omega

theorem grows (x j : Nat) (hx : x > 0) : x + j ≤ rise x j := by
  induction j with
  | zero => exact Nat.le_refl _
  | succ j ih => rw [rise, V]; omega

def active (x : Nat) := 1 < x ∧ x % 3 ≠ 0

theorem new_axis (i : Nat) (hi : 1 ≤ i) :
    active (rise 1 i) ∨ active (rise 3 (i-1)) := by
  have := launches i
  have := grows 1 i (by decide)
  have := grows 3 (i-1) (by decide)
  unfold active
  omega

def step (x : Nat) : Option Nat :=
  if x ≤ 1 ∨ x % 3 = 0 then none
  else some (((if x % 3 = 2 then 2 else 4) * x - 1) / 3)

theorem active_iff (x : Nat) : active x ↔ step x ≠ none := by
  unfold active step
  split <;> simp_all <;> omega

/-- Only a blocked last site can certify a complete list. -/
def segment (x : Nat) : Nat → Option (List Nat)
  | 0 => if step x = none then some [x] else none
  | n+1 => match step x with
    | none => some [x]
    | some y => (segment y n).map (x :: ·)

def fibre (x : Nat) := segment (V x) 4

theorem start : fibre 1 = some [5,3] := by decide

theorem second :
    fibre 5 = some [21] ∧ fibre 3 = some [13,17,11,7,9] := by decide

theorem third :
    [21,13,17,11,7,9].map fibre =
    [some [85,113,75], some [53,35,23,15], some [69], some [45],
     some [29,19,25,33], some [37,49,65,43,57]] := by decide

/-- Read successive zero-based positions on the three certified fibres. -/
def atIndex (x j : Nat) : Option Nat := (fibre x).bind (·[j]?)

def endpoint (a b c : Nat) : Option Nat := do
  let x ← atIndex 1 a
  let y ← atIndex x b
  atIndex y c

def box := (List.range 2).flatMap fun a =>
  (List.range 5).flatMap fun b => (List.range 5).map fun c => (a,b,c)

def prism := box.filter fun (a,b,c) => b ≤ 4*a && 4*c ≤ 8+4*a+b

theorem census : prism.length = 24 ∧
    (box.filter fun (a,b,c) => (endpoint a b c).isSome).length = 18 := by decide

theorem holes :
    (prism.filter fun (a,b,c) => (endpoint a b c).isNone) =
    [(1,1,1),(1,1,2),(1,1,3),(1,2,1),(1,2,2),(1,2,3)] := by decide

theorem bounded (a b c : Nat) (h : a ≤ 1 ∧ b ≤ 4*a ∧ 4*c ≤ 8+4*a+b) :
    a < 2 ∧ b < 5 ∧ c < 5 := by omega

#print axioms launches
#print axioms new_axis
#print axioms active_iff
#print axioms start
#print axioms second
#print axioms third
#print axioms census
#print axioms holes
#print axioms bounded

end Primorial.MuhammadGeometry
