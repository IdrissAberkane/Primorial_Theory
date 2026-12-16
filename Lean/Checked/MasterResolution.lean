import Std

namespace Primorial.MasterResolution

theorem centred_event (a b p q : Int) :
    (1-p)*(a*p-b*q)-p*(a*(1-p)-b*(1-q)) = b*(p-q) := by grind

theorem three_cells (x d : Int) :
    max x 0 + max (d-x) 0 + max (-d) 0 =
      max (max (max x (-x)) (max (d-x) (x-d))) (max d (-d)) := by
  omega

theorem grid_four (k : Int) (hk : 1 ≤ k) (hm : k < 4) :
    min (4-k) (1+k) ≤ 2 := by omega

theorem branching (u v : Int) :
    2*(4*u+v) + 4*u = 4*(3*u)+2*v := by omega

theorem event_ratio (a b c d : Int) (ha : 0 ≤ a)
    (hc : a ≤ c) (hd : 0 ≤ d) (he : d ≤ b) :
    a*(c+d) ≤ c*(a+b) := by
  have h₁ := Int.mul_le_mul_of_nonneg_right hc hd
  have h₂ := Int.mul_le_mul_of_nonneg_left he (Int.le_trans ha hc)
  grind

end Primorial.MasterResolution

#print axioms Primorial.MasterResolution.centred_event
#print axioms Primorial.MasterResolution.three_cells
#print axioms Primorial.MasterResolution.grid_four
#print axioms Primorial.MasterResolution.branching
#print axioms Primorial.MasterResolution.event_ratio
