import Std

/-! Chapter 23, Part L. Counting costs on the divisor lattice. -/
namespace Primorial.Parking

-- CH23.LEM013
theorem escape (s hits remain total cap : Int)
    (h : s ≤ hits + remain) (hc : remain ≤ cap)
    (ht : hits ≤ total) : s - cap ≤ total := by omega

theorem paired_counts (a b : Int) :
    (a+b)^2 - (a^2+b^2) = 2*a*b := by grind

theorem balance (q m s r : Int) :
    q*(m-s) + r - (q*m + r - q*s) = 0 := by grind

-- CH23.PROP013
theorem smoothing (a b : Int) (h : a ≥ b+2) :
    (a-1)^2+(b+1)^2 < a^2+b^2 := by
  have he : a^2+b^2-((a-1)^2+(b+1)^2) = 2*(a-b-1) := by grind
  omega

theorem min_variance (d k r : Int) :
    d*((d-r)*k^2+r*(k+1)^2) - (d*k+r)^2 = r*(d-r) := by grind

theorem shadow_partition (a b e : Int) :
    a*e+(b-a)*e=b*e := by grind

theorem squarefree_weight (r : Nat) :
    (2:Nat)^(r+1)-2^r = 2^r := by
  rw [Nat.pow_succ]
  omega

-- CH23.THM018
theorem interval_energy (r m : Int) :
    m^2 - 4*r*(m-r) = (m-2*r)^2 := by grind

theorem cauchy_pair (a b c d : Int) :
    (a^2+b^2)*(c^2+d^2)-(a*c+b*d)^2 = (a*d-b*c)^2 := by grind

theorem rise (x y b t : Int) (h : x ≤ y + t) (hy : y ≤ b) :
    x-b ≤ t := by omega

theorem vertical_factor (n : Int) :
    (n-2)*(n+2)=n^2-4 := by grind

-- CH23.THM019
theorem chain (a b c : Int) :
    (b-a)+(c-b)=c-a := by omega

theorem overlap (d a b g l i : Int) (h : g+l-a-b=i) :
    (d-a)+(d-b)=(d-g)+(d-l)+i := by omega

theorem conditional_count (a t m b : Int) :
    (a*t)*(m*b) = (a*m)*(t*b) := by grind

-- CH23.COR015
theorem between_tiles (lo hi x y e d : Int)
    (ha : lo-d ≤ x) (hb : x ≤ hi+d)
    (hc : y-e ≤ lo) (hd : hi ≤ y+e) :
    -(d+e) ≤ x-y ∧ x-y ≤ d+e := by omega

theorem complement (x y : Int) :
    (x-y)^2 = ((1-x)-(1-y))^2 := by grind

-- CH23.THM020
theorem phase_grid (rows q : Nat) :
    2*rows*(3*q)=3*(2*rows*q) := by grind

theorem retained (kept inside outside total cap : Nat)
    (hc : kept = inside + outside) (hi : inside ≤ cap)
    (hn : kept ≤ total) : total - cap ≤ (total-kept) + outside := by omega

theorem missing (a q h : Int) :
    2*a*q - 2*a*h = 2*a*(q-h) := by grind

end Primorial.Parking

#print axioms Primorial.Parking.escape
#print axioms Primorial.Parking.paired_counts
#print axioms Primorial.Parking.balance
#print axioms Primorial.Parking.smoothing
#print axioms Primorial.Parking.min_variance
#print axioms Primorial.Parking.shadow_partition
#print axioms Primorial.Parking.squarefree_weight
#print axioms Primorial.Parking.interval_energy
#print axioms Primorial.Parking.cauchy_pair
#print axioms Primorial.Parking.rise
#print axioms Primorial.Parking.vertical_factor
#print axioms Primorial.Parking.chain
#print axioms Primorial.Parking.overlap
#print axioms Primorial.Parking.conditional_count
#print axioms Primorial.Parking.between_tiles
#print axioms Primorial.Parking.complement
#print axioms Primorial.Parking.phase_grid
#print axioms Primorial.Parking.retained
#print axioms Primorial.Parking.missing
