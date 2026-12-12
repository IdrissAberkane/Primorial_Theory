import Std

/-! CH10. Algebra of chain increments and rational bounds for balanced counts.
Integer variables represent scaled quantities after clearing common denominators.
No analytic logarithm or limit is assumed in the formal statements. -/
namespace Primorial.PrimorialTower

theorem normalized_change (s a c h : Int) :
    (s+h)*a - s*(a+c) = h*a - s*c := by
  grind

theorem sign_test (s a c h : Int) :
    s*(a+c) < (s+h)*a ↔ s*c < h*a := by
  rw [Int.add_mul, Int.mul_add]
  omega

theorem defect_split (c h v : Int) : c-h = (c-v) + (v-h) := by
  omega

theorem tower (s : Nat → Int) (n : Nat) :
    ((List.range n).map fun i => s (i+1) - s i).sum = s n - s 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ, List.map_append, List.sum_append, ih]
    simp
    omega

theorem tail_split (m e c : Nat) (he : e ≤ m) :
    (m-e)*c + e*c = m*c := by
  rw [← Nat.add_mul, Nat.sub_add_cancel he]

theorem balanced_total (q w b : Nat) (hw : w ≤ q) :
    (q-w)*b + w*(b+1) = q*b+w := by
  rw [Nat.mul_add, Nat.mul_one, ← Nat.add_assoc, tail_split q w b hw]

theorem linear_tangent (u v : Int) :
    v^2 - u*(2*v-u) = (v-u)^2 := by grind

theorem tangent_nonnegative (u v : Int) : u*(2*v-u) ≤ v^2 := by
  have h : 0 ≤ (v-u)^2 := by
    rw [Int.pow_succ, Int.pow_one]
    rcases Int.le_total 0 (v-u) with hp|hn
    · exact Int.mul_nonneg hp hp
    · rw [← Int.neg_mul_neg (v-u) (v-u)]
      exact Int.mul_nonneg (by omega) (by omega)
  have := linear_tangent u v
  omega

theorem middle_product (d k t : Int) :
    (d*t-k)*(k-t) = d*k*(t) - d*t^2 - k^2 + k*t := by grind

theorem quarter (s t : Int) :
    t^2 - 4*s*(t-s) = (t-2*s)^2 := by grind

theorem first_gap (d t z : Int) :
    4*(t-z)*t - (4*t+z)*(t-d*z) = (4*d-5)*t*z + d*z^2 := by
  grind

theorem middle_compare (d : Int) (hd : 2 ≤ d) :
    5*d < 16*(d-1) := by omega

theorem last_compare (d b : Int) (hd : 3 ≤ d) :
    d*(3*b+2) ≤ 3*(d*b+d-1) := by
  grind

theorem small_pairs (q d : Nat) (hq : 2 ≤ q) (hd : 2 ≤ d)
    (h : ¬ (4 ≤ q ∨ 4 ≤ d ∨ (3 ≤ q ∧ 3 ≤ d))) :
    (q,d) = (2,2) ∨ (q,d) = (2,3) ∨ (q,d) = (3,2) := by
  simp
  omega

theorem finite_edges :
    17*2 < 36 ∧ 5*3 < 18 ∧ 5*5 < 3*9 ∧ 3^5 > 6^3 ∧ 2^3 > 6 := by
  decide

end Primorial.PrimorialTower

#print axioms Primorial.PrimorialTower.normalized_change
#print axioms Primorial.PrimorialTower.sign_test
#print axioms Primorial.PrimorialTower.defect_split
#print axioms Primorial.PrimorialTower.tower
#print axioms Primorial.PrimorialTower.tail_split
#print axioms Primorial.PrimorialTower.balanced_total
#print axioms Primorial.PrimorialTower.linear_tangent
#print axioms Primorial.PrimorialTower.tangent_nonnegative
#print axioms Primorial.PrimorialTower.middle_product
#print axioms Primorial.PrimorialTower.quarter
#print axioms Primorial.PrimorialTower.first_gap
#print axioms Primorial.PrimorialTower.middle_compare
#print axioms Primorial.PrimorialTower.last_compare
#print axioms Primorial.PrimorialTower.small_pairs
#print axioms Primorial.PrimorialTower.finite_edges
