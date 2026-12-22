import Std
namespace Primorial.Edition.SpinCost

-- All distances in count units, with the integer clock q clearing denominators.
def tent (q r : Int) := min r (q-r)
def twice (q r : Int) := if 2*r < q then 2*r else 2*r-q
def triangle (q r : Int) := max 0 (q-3*max (2*r-q) (q-2*r))

theorem reading (a b : Int) :
    max (a-b) (b-a) - (a-b) = 2*max 0 (b-a) := by omega

theorem folded (q r : Int) (lo : 0 ≤ r) (hi : r < q) :
    2*max 0 (tent q r - tent q (twice q r)) = triangle q r := by
  unfold tent twice triangle
  split <;> omega

theorem one_column (q r c : Int) (lo : 0 ≤ r) (hi : r < q)
    (h : -1 ≤ c-(tent q (twice q r)-tent q r) ∧
         c-(tent q (twice q r)-tent q r) ≤ 1) :
    (-2 : Int) ≤ max c (-c) - c - triangle q r ∧
    max c (-c) - c - triangle q r ≤ 2 := by
  rw [← folded q r lo hi]
  omega

example : (0+0+2-1+0-3+8 : Int) = 6 ∧ (0+0+2+1+0+3+8 : Int) = 14 := by decide
example : (28605-16205 : Int) = 12400 := by decide

-- The discrete spin primitive in (17) at an odd clock.
def columnHeight (q r : Int) := max 0 (min (r-1) (q-r))

theorem starts (q : Int) (h : 2 < q) :
    columnHeight q 0 = 0 ∧ columnHeight q 1 = 0 := by
  unfold columnHeight
  omega

theorem primitive (q r : Int) (lo : 0 ≤ r) (hi : r < q) :
    tent q r - 1 ≤ columnHeight q r ∧ columnHeight q r ≤ tent q r := by
  unfold tent columnHeight
  omega

theorem old_column (q r : Int) (lo : 0 ≤ r) (hi : r < q) :
    let c := columnHeight q (twice q r) - columnHeight q r
    (-2 : Int) ≤ max c (-c) - c - triangle q r ∧
    max c (-c) - c - triangle q r ≤ 2 := by
  have range : 0 ≤ twice q r ∧ twice q r < q := by
    unfold twice
    split <;> omega
  have a := primitive q r lo hi
  have b := primitive q (twice q r) range.1 range.2
  apply one_column q r _ lo hi
  omega

-- A complete list of column sums at entrance a and exit b.
def columns (a b : Int) (primes : List Int) : List Int :=
  primes.map fun q => columnHeight q (b%q) - columnHeight q ((max a (q*q))%q)

example : columns 400 465 [3,5,7,11,13,17,19] = [0,0,2,-1,0,-3,8] := by decide +kernel
example : columns 100 200 [3,5,7,11,13] = [1,0,2,1,4] := by decide +kernel

-- One vote per divisor, then 12/d votes per divisor.
def weights (w : Nat → Nat) : List Nat :=
  (List.range 3).map fun i =>
    (([1,2,3,4,6,12].filter fun d => d%3 == i).map w).sum

example : weights (fun _ => 1) = [3,2,1] := by decide +kernel
example : weights (fun d => 12/d) = [7,15,6] := by decide +kernel

end Primorial.Edition.SpinCost
-- Exact rounding correction for the old columns.
namespace Primorial.Edition.SpinCost

def adjustment (q r : Int) : Int :=
  if 2*r < q then
    (if q < 3*r then -2 else 0)
  else
    (if 3*r ≤ 2*q then 2 else 0)

theorem exact_old (q r : Int) (lo : 0 ≤ r) (hi : r < q) (odd : 2*r ≠ q) :
    2*max 0 (columnHeight q r-columnHeight q (twice q r)) =
      triangle q r + adjustment q r := by
  unfold columnHeight twice triangle adjustment
  split <;> split <;> omega

end Primorial.Edition.SpinCost
