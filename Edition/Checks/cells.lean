import Std

/-! Integer checks for the CRT cell bounds. The endpoint test uses
W = P^j, B = ceil(P^s), d the product read and n = floor(H/d). -/
namespace Primorial.Edition.Cells

theorem floorBound (H W B d n : Int) (hd : 0 < d) (hdw : d ≤ W)
    (hb : 1 ≤ B) (h : W*(B-1) < H) (hr : H < d*(n+1)) :
    B-1 ≤ n := by
  by_cases neg : B-1 ≤ n
  · exact neg
  have t := Int.mul_nonneg (show 0 ≤ W-d by omega) (show 0 ≤ B-1 by omega)
  have r := Int.mul_nonneg (show 0 ≤ d by omega) (show 0 ≤ B-n-2 by omega)
  grind

-- If the largest prime P was already tested, the unread product is smaller.
theorem testedLargest (H W B d n P : Int) (hd : 0 < d) (hdw : d ≤ W)
    (hb : P ≤ B) (gap : P*d ≤ (P-1)*W)
    (h : W*(B-1) < H) (hr : H < d*(n+1)) :
    B ≤ n := by
  by_cases neg : B ≤ n
  · exact neg
  have t := Int.mul_nonneg (show 0 ≤ W-d by omega) (show 0 ≤ B-P by omega)
  have r := Int.mul_nonneg (show 0 ≤ d by omega) (show 0 ≤ B-n-1 by omega)
  grind

-- The chord for the positive part of the excess above the weighted mean.
theorem chord (l a u m : Int) (lo : l ≤ a) (hi : a ≤ u)
    (ml : l ≤ m) (mu : m ≤ u) :
    (u-l)*max (a-m) 0 ≤ (u-m)*(a-l) := by
  by_cases h : a ≤ m
  · have w : max (a-m) 0 = 0 := by omega
    rw [w]
    have t := Int.mul_nonneg (show 0 ≤ u-m by omega) (show 0 ≤ a-l by omega)
    grind
  · have w : max (a-m) 0 = a-m := by omega
    rw [w]
    have t := Int.mul_nonneg (show 0 ≤ m-l by omega) (show 0 ≤ u-a by omega)
    grind

theorem haarMaximum (r t m : Int) :
    m*(t-r)*(t-r) - (t*t-m)*(m-r*r) = (m-r*t)*(m-r*t) := by grind

theorem movedMaximum (l u m : Int) (hl : 0 ≤ l) (hu : 0 ≤ u) :
    min (m-l) (u-m) * (u+l) ≤ m*(u-l) := by
  by_cases h : m-l ≤ u-m
  · have w : min (m-l) (u-m) = m-l := by omega
    rw [w]
    have t := Int.mul_nonneg hl (show 0 ≤ u+l-2*m by omega)
    grind
  · have w : min (m-l) (u-m) = u-m := by omega
    rw [w]
    have t := Int.mul_nonneg hu (show 0 ≤ 2*m-u-l by omega)
    grind

-- Keep the multiples of three. Read five on even centres, seven on odd ones.
def leaves (length : Nat) (parity : Nat) : List Nat :=
  let q := if parity = 0 then 5 else 7
  (List.range q).map fun a =>
    ((List.range length).filter fun j =>
      let x := j+73
      x % 3 == 0 && x % 2 == parity && x % q == a).length

def deficit (length : Nat) : Nat :=
  let e := leaves length 0
  let o := leaves length 1
  let n := e.sum + o.sum
  ((e.map (fun k => 7*n-70*k)).sum + (o.map (fun k => 5*n-70*k)).sum)

example : leaves 18 0 = [1,0,0,1,1] ∧ leaves 18 1 = [0,0,0,1,1,1,0] ∧
    deficit 18 * 35 = 17 * 70 * 6 := by decide +kernel
example : leaves 39 0 = [1,1,1,2,1] ∧ leaves 39 1 = [1,1,1,1,1,1,1] ∧
    deficit 39 * 65 = 6 * 70 * 13 := by decide +kernel

end Primorial.Edition.Cells
