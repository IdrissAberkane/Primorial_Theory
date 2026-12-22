import Std
namespace Primorial.Edition.Envelopes

def faces : List (List Nat) :=
  [[2],[3],[5],[7],[2,3],[2,5],[2,7],[3,5],[3,7],[5,7],
   [2,3,5],[2,3,7],[2,5,7],[3,5,7],[2,3,5,7]]

def tally (a L : Nat) (qs : List Nat) : Nat :=
  ((List.range L).filter fun j =>
    qs.all fun q => (a+j)%q != 0 && (a+j+2)%q != 0).length

set_option maxHeartbeats 3200000
set_option maxRecDepth 10000

example : faces.map (tally 2 18) = [9,6,11,13,3,5,6,4,4,7,2,2,3,3,2] := by decide +kernel
example : faces.map (tally 72 18) = [9,6,11,13,3,5,6,4,4,7,2,1,3,2,0] := by decide +kernel
example : faces.map (tally 8 40) = [20,14,24,29,7,12,15,9,10,17,5,5,9,6,4] := by decide +kernel

-- At the first disagreement, each deletion has zero difference.
-- Three bits leave the same absolute value at all eight corners.
theorem alternating (a b c d e f g h : Int)
    (ab : a+b=0) (ac : a+c=0) (ae : a+e=0)
    (bd : b+d=0) (bf : b+f=0) (cg : c+g=0) (dh : d+h=0) :
    a = -h ∧ b = h ∧ c = h ∧ d = -h ∧ e = h ∧ f = -h ∧ g = -h := by
  omega

-- At a height the swap compares each cell to its transpose.
theorem overlap_increment (x y u v : Nat) (hx : x ≤ u) (hy : y ≤ v) :
    min u v + x*y ≤ min x y + u*v := by
  by_cases h : y = 0
  · subst y
    cases v with
    | zero => simp
    | succ v =>
      have := Nat.mul_le_mul_left u (Nat.succ_pos v)
      simp only [Nat.mul_one] at this
      rw [Nat.succ_eq_add_one] at this
      have lo := Nat.min_le_left u (v+1)
      omega
  · by_cases g : u = 0
    · simp [g, Nat.eq_zero_of_le_zero (g ▸ hx)]
    have a := Nat.mul_le_mul_left (u-x) (show 1 ≤ y by omega)
    have b := Nat.mul_le_mul_right (v-y) (show 1 ≤ u by omega)
    rw [Nat.mul_one, Nat.sub_mul] at a
    rw [Nat.one_mul, Nat.mul_sub] at b
    have m := Nat.mul_le_mul_right y hx
    have n := Nat.mul_le_mul_left u hy
    omega
end Primorial.Edition.Envelopes
