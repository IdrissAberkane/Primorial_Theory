import Std

/-! Integer components of the common zero argument after clearing denominators. -/
namespace Primorial.ZeroSector

theorem different_ticks (r t : Int) (hr : 0 ≤ r ∧ r < 3)
    (ht : 1 ≤ t ∧ t < 5) : 5*r ≠ 3*t := by omega

theorem two_grids (x s r t : Int) (hs : 0 < s) (hr : 0 ≤ r ∧ r < 3)
    (ht : 1 ≤ t ∧ t < 5) (lo : r*s ≤ 3*x) (hi : t*s ≤ 5*x) :
    s ≤ 5*(3*x-r*s) + 3*(5*x-t*s) := by
  have h := different_ticks r t hr ht
  rcases Int.lt_or_gt_of_ne h with h₁ | h₂
  · have u := Int.mul_le_mul_of_nonneg_right
      (show 5*r+1 ≤ 3*t by omega) (show 0 ≤ s by omega)
    rw [Int.add_mul, Int.one_mul, Int.mul_assoc, Int.mul_assoc] at u
    omega
  · have u := Int.mul_le_mul_of_nonneg_right
      (show 3*t+1 ≤ 5*r by omega) (show 0 ≤ s by omega)
    rw [Int.add_mul, Int.one_mul, Int.mul_assoc, Int.mul_assoc] at u
    omega

theorem margin (x s d : Int) (hs : 0 < s) (hd : s ≤ 15*d) :
    s*s ≤ 240*d*s - 60*x*(s-x) := by
  have h := Int.mul_le_mul_of_nonneg_right hd (show 0 ≤ s by omega)
  have hsq : 0 ≤ (s-2*x)*(s-2*x) := by
    by_cases h₁ : 0 ≤ s-2*x
    · exact Int.mul_nonneg h₁ h₁
    · have h₂ : 0 ≤ 2*x-s := by omega
      have h₃ := Int.mul_nonneg h₂ h₂
      grind
  grind

theorem square_slice (q : Int) : 4*q = q^2-(q-2)^2+4 := by grind

theorem new_mass (t l q k : Int) (hb : 4*t ≤ l+4*q+4*k)
    (hk : k ≤ q) (hl : 8*q ≤ l) : 2*t ≤ l := by omega

theorem short_arc (w z l r : Int) (bound : 5*w ≤ 5*z-l+5+5*r)
    (margin : 5+5*r < l) : w < z := by omega

theorem long_arc (w z g d b r h a : Int)
    (sum : w ≤ g-d+b+2*r+h) (zero : g ≤ z+r)
    (loss : a ≤ d-b) (gap : 3*r+h < a) : w < z := by omega

theorem short_sweep : (17 : Int)*5 + 7 = 92 ∧ 7*5 = 35 := by decide

theorem long_sweep :
    (33 : Nat)+20+14+8+3 = 78 ∧ 78*205 = 410*39 := by decide

theorem increasing (x y s k : Int) :
    (4*k*s*y-y*(s-y)) - (4*k*s*x-x*(s-x)) =
    (y-x)*((4*k-1)*s+x+y) := by grind

theorem deletion (a b z d t e : Int) (gap : a ≤ z-e) (change : b ≤ a+d)
    (lost : t ≤ d) (safe : 2*d < e) : b < z-t := by omega

theorem deletion_example :
    (410 : Nat)-1 = 409 ∧ (78 : Nat)-1 = 77 := by decide

theorem center_balance (u z w t e : Int) (h : 12*u = -6*w-t+e) :
    6*(-2*u-z) - t = 6*(w-z)-e := by omega

theorem spin_balance (u z w t e g h : Int) (hc : 12*u = -6*w-t+e)
    (hs : 4*g = t+h) : 6*(-2*u-z)-4*g = 6*(w-z)-e-h := by omega

theorem power_gap : (24 : Int)*7 - 164 = 4 ∧ 24*164 = 4*984 := by decide

#print axioms different_ticks
#print axioms two_grids
#print axioms margin
#print axioms square_slice
#print axioms new_mass
#print axioms short_arc
#print axioms long_arc
#print axioms short_sweep
#print axioms long_sweep
#print axioms increasing
#print axioms deletion
#print axioms deletion_example
#print axioms center_balance
#print axioms spin_balance
#print axioms power_gap

end Primorial.ZeroSector
