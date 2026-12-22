import Std

/-! Conditional on even translation, compare two observations of the same four sites. -/
namespace Primorial.Edition.Thinning

def pass (n : Nat) : Nat := if n % 3 = 0 ∨ n % 5 = 0 then 0 else 1

def bits (i : Nat) : Nat × Nat :=
  let u := 2*i
  (2*pass (9+u) + pass (25+u), 2*pass (7+u) + pass (23+u))

def weight (n : Nat) : Nat := n/2 + n%2

def counts (i : Nat) : Nat × Nat :=
  let p := bits i
  (weight p.1, weight p.2)

-- For a row code below n, sum the positive parts over all ordered record pairs.
def loss (n : Nat) (read : Nat → Nat × Nat) : Nat :=
  let rows := (List.range 15).map read
  ((List.range n).map fun i =>
    ((List.range n).map fun j => rows.count (i,j) - rows.count (j,i)).sum).sum

example : counts 0 = (0,2) := by decide
example : (List.range 15).all (fun i => (bits i).1 < 4 && (bits i).2 < 4) = true := by
  decide +kernel

set_option maxHeartbeats 800000 in
example : loss 3 counts = 0 ∧ loss 4 bits = 7 := by decide +kernel

-- One matched pair. The score is 2/15 - (1/6)(9/15) = 1/30.
example : ((List.range 15).map bits).count (1,2) = 2 ∧
    ((List.range 15).filter (fun i => (counts i).1 + (counts i).2 == 2)).length = 9 := by
  decide +kernel

-- Equal marginals determine all changes on the empty set and singletons
-- for two sites. Here the signed masses have a common denominator.
theorem pairChange (e a b c : Int)
    (total : e+a+b+c = 0) (first : a+c = 0) (second : b+c = 0) :
    e = c ∧ a = -c ∧ b = -c ∧
    e.natAbs + a.natAbs + b.natAbs + c.natAbs = 4*c.natAbs := by
  omega

end Primorial.Edition.Thinning
