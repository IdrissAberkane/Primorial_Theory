import Std

/-! Pair counts, the physical cut and the algebra of the extremal comparison.
    The group classification and asymptotic estimates are proved in the text. -/
namespace Primorial.Edition.Exchange

def passes (x t q : Nat) : Bool :=
  x % q != (t + 1) % q && (x + 1) % q != t % q

def early : List Nat :=
  ((List.range' 4 45).map (fun j => 6*j)).filter (fun x => passes x 0 5)

def loss (q t : Nat) : Nat := (early.filter fun x => !(passes x t q)).length

def peak (q : Nat) : Nat := ((List.range q).map (loss q)).foldl max 0

example : early.length = 27 := by decide +kernel
example : [7,11,13,17].map peak = [9,6,5,4] := by decide +kernel
example : [7,11,13,17].map (fun q => loss q 0) = [8,4,3,3] := by decide +kernel

example : (early.filter fun x => [7,11,13,17].all (fun q => passes x 0 q)) =
    [30,42,60,72,102,108,138,150,180,192,198,228,240,270,282] := by decide +kernel

def overlap (q u : Nat) : Nat :=
  ((List.range q).filter fun t => passes 0 t q && passes u t q).length

example : (List.range 7).map (overlap 7) = [5,3,4,3,3,4,3] := by decide +kernel

-- Cancel the common positive weight in an integer comparison.
theorem common_population (left n v weight : Nat) (hw : 0 < weight)
    (h : left * weight ≤ n * (v * weight)) : left ≤ n * v := by
  rw [← Nat.mul_assoc] at h
  exact Nat.le_of_mul_le_mul_right h hw

end Primorial.Edition.Exchange
