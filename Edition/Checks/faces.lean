import Std
namespace Faces

-- The two inequalities express the integer obstruction for a whole list.
theorem void_budget (b bi bj hits both : Int) (n : 0 ≤ both)
    (partition : hits = bi + bj - b + both) (empty : hits = 0)
    (r ri rj : Int) :
    ri + rj - r ≤ (b - r) - (bi - ri) - (bj - rj) := by omega

-- Pair sums held fixed force opposite changes on the two cells.
theorem opposite (u v x y : Int) (fixed : x+y = u+v) : x-u = -(y-v) := by omega

theorem twin_bound (w : Int) (cell : 0 ≤ 4 - w) : 11 ≤ 15 - w := by omega

-- Use a common denominator of 210 for all three errors in the 18-site example.
theorem example_equality :
    (3*210-18*35 : Int) - (2*210-18*21) - (1*210-18*25) = 18*11 := by decide
-- Errors paid in units of 1/35. If E is below 4/5 then b = 3 and
-- both sublists have at least two elements, forcing an intersection.
theorem integral_threshold (b bi bj : Int) (noOverlap : bi + bj ≤ b)
    (base : 35*b - 105 < 28) (five : 63 - 35*bi < 28)
    (seven : 75 - 35*bj < 28) : False := by omega

theorem divisible_threshold (e : Int) (loss : 33 ≤ e+e+e) : 11 ≤ e := by omega

#print axioms integral_threshold
#print axioms divisible_threshold
end Faces
