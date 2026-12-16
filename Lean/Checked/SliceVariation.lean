import Std

/-! Conditional variation on one label. Integer masses use a common denominator.
    The first two comparisons are the two signs after clearing both row masses. -/
namespace Primorial.SliceVariation

theorem heavier (a b x y : Int) (h : a ≤ b) (hy : 0 ≤ y) :
    a*x - b*y ≤ a*(x-y) := by
  have := Int.mul_nonneg (show 0 ≤ b-a by omega) hy
  grind

theorem lighter (a b x y : Int) (h : b ≤ a) (hx : x ≤ b) :
    a*x - b*y ≤ b*((a-y) - (b-x)) := by
  have := Int.mul_nonneg (show 0 ≤ a-b by omega) (show 0 ≤ b-x by omega)
  grind

theorem overlap (p c z : Int) :
    min p z ≤ min c z + max (p-c) 0 := by omega

theorem cost_split (u v c d : Int) :
    max (u+v-(c+d)) 0 ≤ max (u-c) 0 + max (v-d) 0 := by omega

theorem example_bounds (x y z : Int) (hs : x+y+z = 9)
    (ht : max (x-4) 0 + max (y-3) 0 + max (z-1) 0 ≤ 1) :
    let e := max (x-3) 0 + max (y-3) 0 + max (z-3) 0
    1 ≤ e ∧ e ≤ 2 := by
  dsimp
  omega

end Primorial.SliceVariation

#print axioms Primorial.SliceVariation.heavier
#print axioms Primorial.SliceVariation.lighter
#print axioms Primorial.SliceVariation.overlap
#print axioms Primorial.SliceVariation.cost_split
#print axioms Primorial.SliceVariation.example_bounds
