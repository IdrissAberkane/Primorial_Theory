import Std

namespace Primorial.TabooWindows

theorem deletion (q S n : Int) :
    (q * (S-n) - (q-1)*S)^2 = (q*n-S)^2 := by grind

theorem curvature (d r : Int) :
    ((r+1)*(d-(r+1)) - 2*r*(d-r) + (r-1)*(d-(r-1)) = -2) ∧
    (1*(d-1)+(d-1)*(d-(d-1)) = 2*d-2) := by grind

theorem allowance (target count slack : Int)
    (small : slack < target) (lower : target-count ≤ slack) :
    0 < count := by omega

theorem extraBit (m v : Nat) (waits : (m+1)/2 ≤ v) :
    m+1 ≤ 2*v+1 := by omega

theorem lastTurn (a b n : Nat) (ha : 0 < a) (hb : 0 < b) :
    b*n < a ↔ n ≤ (a-1)/b := by
  rw [Nat.le_div_iff_mul_le hb, Nat.mul_comm n b]
  omega

end Primorial.TabooWindows

#print axioms Primorial.TabooWindows.deletion
#print axioms Primorial.TabooWindows.curvature
#print axioms Primorial.TabooWindows.allowance
#print axioms Primorial.TabooWindows.extraBit
#print axioms Primorial.TabooWindows.lastTurn
