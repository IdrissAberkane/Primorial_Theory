import Std

/-! Finite algebra of the tent, the prime blocks, and the two sector scores. -/
namespace Primorial.WindowTransition

theorem peak_loss (a b : Int) :
    b*b - 4*a*(b-a) = (b-2*a)*(b-2*a) := by grind

theorem tent_mass (j q : Int) :
    j * (q-j) + (q-j)*(q-j) = q*(q-j) := by grind

theorem double_layers (q j k : Nat) :
    min j k * q - j*k = if j ≤ k then j*(q-k) else k*(q-j) := by
  split
  · rw [Nat.min_eq_left (by omega), Nat.mul_sub]
  · rw [Nat.min_eq_right (by omega), Nat.mul_sub, Nat.mul_comm k j]

theorem half_residue (r s : Nat) :
    3*((2*r+1)*(2*s+1)) - 1 = 2*((3*s+1)*(2*r+1)+r) := by
  have h : 3*((2*r+1)*(2*s+1)) = 2*((3*s+1)*(2*r+1)+r)+1 := by grind
  omega

theorem half_witness (q j : Nat) :
    min (2*j) q - j = min j (q-j) := by omega

theorem crt_interval (r n : Nat) (h : r < n) :
    n ≤ r+n ∧ r+n < 2*n := by omega

theorem shifted_tick (q p : Int) :
    q*(p-1) - (q-1)*p = p-q := by grind

theorem short_scale (l : Nat) (h : 2 ≤ l) : 25+35 = 60 ∧ 2 < 12 ∧ 2*l ≤ l*l := by
  have H := Nat.mul_le_mul_right l h
  omega

theorem band_cost (m n b l : Int) :
    (b+n)*(m+b*l) = b*m + n*m + b*b*l + n*b*l := by grind

theorem crossover (u a : Int) :
    16*u < 8*u+a ↔ 8*u < a := by omega

theorem split_loss (base j h e z : Int) (hz : base ≤ z) (hj : h+e < j) :
    base-j+h+e < z := by omega

theorem ticks (m q j k : Int) :
    q*(m*k + min j k) - (m*q+j)*k = q*(min j k) - j*k := by grind

/-- Extra tick included at a right limit of the width a/b. -/
def rightCount (n a b q : Nat) : Nat :=
  let k := q*a/b+1
  n/q*k + min (n%q) k

theorem visits :
    let clocks := [3,5,7,11,13]
    (clocks.map (rightCount 17 2 5)).sum = 52 ∧
    (clocks.map (rightCount 17 0 5)).sum = 17 ∧
    52*5 - 17*5*2 = 18*5 := by decide

end Primorial.WindowTransition
#print axioms Primorial.WindowTransition.peak_loss
#print axioms Primorial.WindowTransition.tent_mass
#print axioms Primorial.WindowTransition.double_layers
#print axioms Primorial.WindowTransition.half_residue
#print axioms Primorial.WindowTransition.half_witness
#print axioms Primorial.WindowTransition.crt_interval
#print axioms Primorial.WindowTransition.shifted_tick
#print axioms Primorial.WindowTransition.short_scale
#print axioms Primorial.WindowTransition.band_cost
#print axioms Primorial.WindowTransition.crossover
#print axioms Primorial.WindowTransition.split_loss
#print axioms Primorial.WindowTransition.ticks
#print axioms Primorial.WindowTransition.visits
