import Std

/-! Two simultaneous voids on 210. Fixing r modulo 6 leaves the two
targets r and r+36, whose residues differ by one on 5 and 7. -/
namespace Primorial.Edition.Choices

def pair (r : Nat) := [r, r+36]
def targets := (List.range 6).flatMap pair

def hit (xs : List Nat) (i j : Nat) : Nat :=
  if xs.any (fun n => n%5 == i && n%7 == j) then 1 else 0

-- Compute the numerator before division by the product of charged primes.
def step (charged : Bool) (xs : List Nat) : Nat :=
  if charged then xs.sum else xs.foldl max 0

def read (xs : List Nat) (p q : Bool) : Nat :=
  step p ((List.range 5).map fun i =>
    step q ((List.range 7).map fun j => hit xs i j))

-- For each early history, charging 5, 7 or both gives 2/5, 1/7 and 2/35.
example : ((List.range 6).map fun r =>
    (read (pair r) true false, read (pair r) false true, read (pair r) true true))
    = List.replicate 6 (2,1,2) := by decide +kernel

-- Charging 5 and 7 first lets the early residues adapt to the late pair.
example : read targets true true = 7 := by decide +kernel

def cost (xs : List Nat) (n : Nat) : Nat :=
  (xs.map fun x =>
    (if x%5 == n%5 then 0 else 1) + (if x%7 == n%7 then 0 else 1)).foldl min 2

def counts (xs : List Nat) : List Nat :=
  let values := (List.range 35).map (cost xs)
  [values.count 0, values.count 1, values.count 2]

example : ((List.range 6).map fun r => counts (pair r))
    = List.replicate 6 [2,18,15] := by decide +kernel
example : counts targets = [7,28,0] := by decide +kernel

end Primorial.Edition.Choices
