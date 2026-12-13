import Std

/-! Local counting and algebra for translated samples of the accelerated map. -/
namespace Primorial.WindowDirections

theorem slot (a d t h : Int) :
    a + 2*d*(t+h) = (a+2*d*t)+2*h*d := by grind

theorem excess (e l h : Int) (he : e ≥ 0) (hh : h ≥ l) :
    min l (h+e) = l := by omega

theorem overlap (tail low high dist : Int)
    (h : 1 - dist = (1 - tail - low) + high)
    (hl : 0 ≤ low) (hh : 0 ≤ high) :
    tail - high ≤ dist ∧ dist ≤ tail + low := by omega

theorem later (h j k e : Nat) (he : h+(k-j) ≤ e) : h+k ≤ e+j := by omega

theorem repeat_bound (l r k : Nat) (h : l < 2*r*k) (hk : k > 0) :
    (l + k - 1) / k ≤ 2*r := by
  apply Nat.le_of_lt_succ
  rw [Nat.div_lt_iff_lt_mul hk, Nat.succ_mul]
  omega

theorem compose (x y z p q a b c d : Int)
    (h : a*y = p*x+c) (j : b*z = q*y+d) :
    (a*b)*z = q*p*x+q*c+a*d := by grind

theorem recover (z y p t b : Int) (h : t*z = p*y+b) :
    b = t*z-p*y := by omega

theorem twoCosts (a b : Nat) : a+b = b+a := by omega

theorem flip (x h : Int) :
    (9*x+7*h) - (9*x+5*h) = 2*h := by omega

theorem squareCost (k s : Int) :
    k*k - 4*s*(k-s) = (k-2*s)*(k-2*s) := by grind

theorem period_sum (a b k : Int) :
    (a*k+b) - (a*k) = b := by omega

theorem small_lifts (x y m t : Int)
    (hp : 9*y = 8*x+m*t) (hx : -m < 17*x ∧ 17*x < m)
    (hy : -m < 17*y ∧ 17*y < m) :
    9*y = 8*x := by
  by_cases hn : t < 0
  · have hm : 0 ≤ m := by omega
    have := Int.mul_le_mul_of_nonneg_left (show t ≤ -1 by omega) hm
    grind
  by_cases hz : t = 0
  · simp [hz] at hp
    exact hp
  have hm : 0 ≤ m := by omega
  have := Int.mul_le_mul_of_nonneg_left (show 1 ≤ t by omega) hm
  grind

theorem doubling (x : Int) : (1+x)*(1-x) = 1-x*x := by grind

theorem singleton (x k : Int) :
    (x-k)*(x-k-1) = x*x - (2*k+1)*x+k*(k+1) := by grind

theorem balanced (x k : Int) : (x-k)*(x-k-1) = 0 ↔ x = k ∨ x = k+1 := by
  rw [Int.mul_eq_zero]
  omega

theorem five : 9*2 % 5 = 8 % 5 ∧ 2^2 % 5 = 4 ∧
    (5*9+5*8) % 5 = 0 ∧ (7*9+5*8) % 5 = 3 ∧
    (5*9+7*8) % 5 = 1 ∧ (7*9+7*8) % 5 = 4 := by decide

end Primorial.WindowDirections
#print axioms Primorial.WindowDirections.slot
#print axioms Primorial.WindowDirections.excess
#print axioms Primorial.WindowDirections.overlap
#print axioms Primorial.WindowDirections.later
#print axioms Primorial.WindowDirections.repeat_bound
#print axioms Primorial.WindowDirections.compose
#print axioms Primorial.WindowDirections.recover
#print axioms Primorial.WindowDirections.twoCosts
#print axioms Primorial.WindowDirections.flip
#print axioms Primorial.WindowDirections.squareCost
#print axioms Primorial.WindowDirections.period_sum
#print axioms Primorial.WindowDirections.small_lifts
#print axioms Primorial.WindowDirections.doubling
#print axioms Primorial.WindowDirections.singleton
#print axioms Primorial.WindowDirections.balanced
#print axioms Primorial.WindowDirections.five
