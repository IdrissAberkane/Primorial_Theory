import Std
namespace Primorial.Edition.Role

-- Clear common denominator WH before subtracting the transposed cell.
theorem cancel (r u v w : Int) :
    r*(v+w)-v*(r+u) = r*w-v*u := by
  grind

-- The overlap of the two residual arrays costs the smaller mass.
theorem overlap (a b : Nat) :
    (a-b)+(b-a)+2*min a b = a+b := by omega

-- Whichever side contains the smaller index, the other has only tail mass.
theorem one_tail (r u v w t s : Nat)
    (h : r ≤ t ∨ u ≤ t) (h1 : v ≤ s) (h2 : w ≤ s) :
    min (r*w) (v*u) ≤ t*s := by
  rcases h with hr | hu
  · exact Nat.le_trans (by omega) (Nat.mul_le_mul hr h2)
  · rw [Nat.mul_comm t s]
    exact Nat.le_trans (by omega) (Nat.mul_le_mul h1 hu)

-- In the four-odd example each entry has unit 1/8.
def positive (r1 r2 r3 a1 a2 a3 : Nat) : Nat :=
    (r1*a2-r2*a1)+(r1*a3-r3*a1)+(r2*a3-r3*a2)
    +(r2*a1-r1*a2)+(r3*a1-r1*a3)+(r3*a2-r2*a3)

theorem at_three : positive 1 1 0 2 1 1 = 3 := by decide

theorem late_factor : 3*17^4 > 20^4 ∧ 20*777611894 > 17*912882630 := by decide

end Primorial.Edition.Role
