import Std

/-! Exact changes of the four-site law, plus the single-clock remainder bound. -/
namespace Primorial.Edition.Labels

-- A permutation puts the bit from site i at the indicated new bit position.
def flag (u x : Nat) : Nat := if (x+u)%3 = 0 ∨ (x+u)%5 = 0 then 0 else 1

def sets (a b c d : Nat) : List Nat :=
  (List.range 15).map fun i =>
    a * flag (2*i) 9 + b * flag (2*i) 25 + c * flag (2*i) 7 + d * flag (2*i) 23

def original := sets 1 2 4 8

def pairCount (l : List Nat) (m : Nat) : Nat :=
  (l.filter (fun t => (t &&& m) == m)).length

def cost (l : List Nat) : Nat × Nat :=
  (([3,5,9,6,10,12].map (fun m => pairCount original m - pairCount l m)).sum,
   ((List.range 16).map (fun m => original.count m - l.count m)).sum)

-- In both coordinates the positive differences are measured in fifteenths.
example : cost (sets 8 4 2 1) = (0,0) := by decide +kernel
example : cost (sets 2 1 4 8) = (3,6) := by decide +kernel
example : cost (sets 4 8 1 2) = (3,7) := by decide +kernel

theorem incidentPairs (n k : Int) :
    n*(n-1) = (n-k)*(n-k-1) + k*(2*n-k-1) := by
  grind

-- Three times the absolute coefficient is bounded by four factorial charges.
theorem third (m : Int) (hm : m ≥ 3) :
    6*(m-1)*(m-1) ≤ 4*m*(m-1)*(m-2) := by
  have h : 0 ≤ 2*(m-1)*(2*m-1)*(m-3) :=
    Int.mul_nonneg (Int.mul_nonneg (by omega) (by omega)) (by omega)
  grind

end Primorial.Edition.Labels
