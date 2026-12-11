import Std

/-!
Infrastructure check for GEN §P01 and ISO §r38.
Coordinates have balanced counts m+1 (j cells) and m (Q-j cells).
This file treats the integer arithmetic after the counts are known.
-/

namespace Primorial.Boundary

/-- Twice total variation multiplied by H Q, for a balanced histogram.
The two subtractions are nonnegative if H = m Q + j and j ≤ Q. -/
def scaledError (m Q j H : Nat) : Nat :=
  j * ((m + 1) * Q - H) + (Q - j) * (H - m * Q)

/-- The incomplete cycle contributes the entire scaled error. -/
theorem balanced_error (m Q j : Nat) :
    scaledError m Q j (m * Q + j) = 2 * j * (Q - j) := by
  unfold scaledError
  rw [Nat.add_mul, Nat.one_mul, Nat.add_sub_add_left, Nat.add_sub_cancel_left]
  rw [Nat.mul_comm (Q - j), ← Nat.two_mul, Nat.mul_assoc]

/-- The arithmetic inequality behind E_Q(H) ≤ Q / (4 H). -/
theorem boundary_bound (Q j : Nat) (hj : j ≤ Q) :
    4 * j * (Q - j) ≤ Q * Q := by
  have aux (a b : Int) : 4 * a * b ≤ (a + b) * (a + b) := by
    have h : 0 ≤ (a - b) * (a - b) := by
      by_cases h : 0 ≤ a - b
      · exact Int.mul_nonneg h h
      · have h' : 0 ≤ -(a - b) := by omega
        simpa only [Int.neg_mul_neg] using Int.mul_nonneg h' h'
    grind
  have h := aux (j : Int) ((Q : Int) - (j : Int))
  have he : (j : Int) + ((Q : Int) - (j : Int)) = (Q : Int) := by omega
  rw [he] at h
  have hd : (Q : Int) - (j : Int) = ((Q - j : Nat) : Int) := by omega
  rw [hd] at h
  exact_mod_cast h

/-- The concrete permutation example from GEN §P01, checked by reduction. -/
theorem cycle_15 :
    ((List.range 15).map (fun n => (7 + 2*n) % 15)).eraseDups.length = 15 := by
  decide

end Primorial.Boundary

#print axioms Primorial.Boundary.balanced_error
#print axioms Primorial.Boundary.boundary_bound
#print axioms Primorial.Boundary.cycle_15
