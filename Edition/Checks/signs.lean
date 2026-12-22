import Std

/-! Three hidden primes at seventeen. For each of the three named sites
there is one striking phase at each prime, after removing the endpoint phase. -/
namespace Primorial.Edition.Signs

def choices (q : Nat) : List (Nat × Nat) :=
  [(1,1),(2,1),(4,1),(0,q-4)]

def rows : List (Nat × Nat) :=
  (choices 11).flatMap fun (a,n) =>
    (choices 13).flatMap fun (b,m) =>
      (choices 17).map fun (c,k) => (a ||| b ||| c, n*m*k)

def entry (x y : Nat) : Nat :=
  (rows.map fun (hit,mass) =>
    let first := (if hit &&& 1 == 0 then 1 else 0) + (if hit &&& 2 == 0 then 1 else 0)
    let second := if hit &&& 4 == 0 then 1 else 0
    if first == x && second == y then mass else 0).sum

example : [entry 0 0, entry 1 0, entry 2 0] = [6,128,301] := by decide +kernel
example : [entry 0 1, entry 1 1, entry 2 1] = [64,602,819] := by decide +kernel

-- Two free targets at most. Each group has three choices, one of which hits.
example : (301+819)*12 = 7*1920 ∧
    (654*9+906*6+360*4)*960 = 709*1920*9 ∧ 7*960 ≤ 709*12 := by decide

end Primorial.Edition.Signs
