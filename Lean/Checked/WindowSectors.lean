import Std

/-! Arithmetic components of the angular window estimates. -/
namespace Primorial.WindowSectors

theorem overlap (hits j k : Nat) (hj : hits ≤ j) (hk : hits ≤ k) :
    hits ≤ min j k := by omega

theorem first_ticks (j k i : Nat) :
    (i < j ∧ i < k) ↔ i < min j k := by omega

theorem extra_tick (m j k : Nat) :
    m * (k+1) + min j (k+1) =
      m * k + min j k + m + (if k < j then 1 else 0) := by
  rw [Nat.mul_add, Nat.mul_one]
  split <;> omega

theorem split_grid (m q j k t b : Int) :
    q * (b * (m*k+min j k) - (m*q+j)*t) =
      (m*q+j) * (b*k-q*t) + b * (q*min j k - j*k) := by grind

theorem complement (obs w b t : Int) :
    b*(w-obs) - w*(b-t) = -(b*obs-w*t) := by grind

theorem example_peak :
    (1 * 2 + min 4 2) + (1 * 2 + min 2 2) = 8 ∧
    5 * 8 - 18 = 22 := by decide

theorem adjacent_min (j k : Nat) :
    min j (k+1) - min j k = if k < j then 1 else 0 := by
  split <;> omega

theorem interpolate (b r u v : Int) :
    (b-r)*u + r*v = b*u + r*(v-u) := by grind

theorem quantile (w cut left atCut : Nat) :
    ((w : Int) - left - cut ≥ 0 ∧
      (w : Int) - left - atCut - cut ≤ 0) ↔
      (left + cut ≤ w ∧ w ≤ left + atCut + cut) := by omega

theorem quantile_example :
    (12 : Int) - 6 = 6 ∧ (12 : Int) - 7 - 6 = -1 ∧
    (12 : Int) - 7 - 5 - 6 = -6 := by decide

theorem mixed_bound (u v row col : Int) (hu : u ≤ row) (hv : v ≤ col) :
    u+v ≤ row+col := by omega

theorem row_selection (n h b : Nat) :
    min n (b*h) ≤ n ∧ min n (b*h) ≤ b*h := by omega

theorem comparison (s off grid : Int) (h : s ≤ grid) :
    s-off ≤ grid-off := by omega

theorem complete_cycles (m q k : Nat) :
    q*(m*k + min 0 k) = (m*q)*k := by
  simp only [Nat.zero_min, Nat.add_zero]
  grind

end Primorial.WindowSectors
#print axioms Primorial.WindowSectors.overlap
#print axioms Primorial.WindowSectors.first_ticks
#print axioms Primorial.WindowSectors.extra_tick
#print axioms Primorial.WindowSectors.split_grid
#print axioms Primorial.WindowSectors.complement
#print axioms Primorial.WindowSectors.example_peak
#print axioms Primorial.WindowSectors.adjacent_min
#print axioms Primorial.WindowSectors.interpolate
#print axioms Primorial.WindowSectors.quantile
#print axioms Primorial.WindowSectors.quantile_example
#print axioms Primorial.WindowSectors.mixed_bound
#print axioms Primorial.WindowSectors.row_selection
#print axioms Primorial.WindowSectors.comparison
#print axioms Primorial.WindowSectors.complete_cycles
