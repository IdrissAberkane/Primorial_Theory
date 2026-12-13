import Std

/-! Components of the inverse, the energy comparison and the sharp rounding test. -/
namespace Primorial.TabooRigidity

theorem spectral_step (s t u v a : Nat) (h : s*a ≤ u) (k : t*a ≤ v) :
    (s+t)*a ≤ u+v := by rw [Nat.add_mul]; omega

theorem avg_inverse (m s q : Int) (h : q*m = s) :
    q*((q-1)*m) = (q-1)*s := by grind

theorem local_inverse (x sum q : Int) :
    (q-1)*sum - (q-1)*(sum-x) = (q-1)*x := by grind

theorem row_norm (q : Nat) (h : 2 ≤ q) :
    (q-2)+(q-1) = 2*q-3 := by omega

theorem remove_constant (s t c u v : Int) (h : u+v = 0) :
    (s-c)*u+(t-c)*v = s*u+t*v := by grind

theorem median_cost (lo mid hi x : Int) :
    (mid-lo)+(hi-mid) ≤ max (x-lo) (lo-x) + max (x-hi) (hi-x) := by omega

theorem two_directions (a b x y : Int) :
    a*x+a*y+b*x+b*y = (a+b)*(x+y) := by grind

theorem add_energy (a b x y : Nat) (h : a ≤ x) (g : b ≤ y) :
    a+b ≤ x+y := by omega

theorem exact_cycle (j length period : Nat) (h : length = j*period) :
    length % period = 0 := by rw [h, Nat.mul_mod_left]

theorem rounding (n m : Int) :
    (n-m)*(n-m-1) = n*n-(2*m+1)*n+m*(m+1) := by grind

theorem round_nonneg (x : Int) : 0 ≤ x*(x-1) := by
  by_cases h : x ≤ 0
  · exact Int.mul_nonneg_of_nonpos_of_nonpos h (by omega)
  · exact Int.mul_nonneg (by omega) (by omega)

theorem round_exact (x : Int) : x*(x-1) = 0 ↔ x=0 ∨ x=1 := by
  rw [Int.mul_eq_zero]
  omega

theorem variance_floor (mean m : Int) :
    mean*mean + (mean-m)*(m+1-mean) = (2*m+1)*mean-m*(m+1) := by grind

theorem one_less (p l k : Nat) (h : k*p = l+1) (g : 1 ≤ p) :
    l%p = p-1 := by
  have hk : 0 < k := by
    apply Classical.byContradiction
    intro h0
    rw [show k = 0 by omega, Nat.zero_mul] at h
    omega
  obtain ⟨b, hb⟩ := Nat.exists_eq_add_of_le hk
  rw [hb, Nat.add_mul, Nat.one_mul] at h
  rw [show l = p-1+b*p by omega, Nat.add_mul_mod_self_right]
  exact Nat.mod_eq_of_lt (by omega)

theorem thirty :
    (2*2-3)*(2*3-3)*(2*5-3) = 21 ∧ 48+162=210 ∧ 47*48+48*162=209*48 := by decide

theorem remove_prime (lo hi b : Nat) (hb : 3 ≤ b)
    (h : (b-1)*hi ≤ (b-1)*lo+b) : hi ≤ lo+1 := by
  apply Classical.byContradiction
  intro fail
  have t := Nat.mul_le_mul_left (b-1) (show lo+2 ≤ hi by omega)
  rw [Nat.mul_add, Nat.mul_two] at t
  omega

-- 105 times the first five weights, with y² clearing the fractional parts.
def residueCost (x y d : Nat) : Nat :=
  let r := (d*x) % y
  r*(y-r)

def fiveCosts (x y : Nat) : Nat :=
  105*residueCost x y 1 + 35*residueCost x y 3 +
  63*residueCost x y 5 + 75*residueCost x y 7 + 21*residueCost x y 15

theorem breakpoint_lower :
    [(1,35),(1,15),(2,15),(1,7),(1,5),(4,15),
     (2,7),(1,3),(2,5),(3,7),(7,15),(1,2)].all
    (fun p : Nat × Nat =>
      decide (356*105*p.2*p.2 ≤ 1225*fiveCosts p.1 p.2)) = true := by decide

theorem two_prime_cost : 4*2*9*4 > 11*25 ∧ 4*356 > 1225 := by decide

end Primorial.TabooRigidity
#print axioms Primorial.TabooRigidity.spectral_step
#print axioms Primorial.TabooRigidity.avg_inverse
#print axioms Primorial.TabooRigidity.local_inverse
#print axioms Primorial.TabooRigidity.row_norm
#print axioms Primorial.TabooRigidity.remove_constant
#print axioms Primorial.TabooRigidity.median_cost
#print axioms Primorial.TabooRigidity.two_directions
#print axioms Primorial.TabooRigidity.add_energy
#print axioms Primorial.TabooRigidity.exact_cycle
#print axioms Primorial.TabooRigidity.rounding
#print axioms Primorial.TabooRigidity.round_nonneg
#print axioms Primorial.TabooRigidity.round_exact
#print axioms Primorial.TabooRigidity.variance_floor
#print axioms Primorial.TabooRigidity.one_less
#print axioms Primorial.TabooRigidity.thirty
#print axioms Primorial.TabooRigidity.remove_prime
#print axioms Primorial.TabooRigidity.breakpoint_lower
#print axioms Primorial.TabooRigidity.two_prime_cost
