import Std

/-! Finite components of interpolation, covariance, balanced strides, and costs. -/
namespace Primorial.WindowPlacement

theorem arc_sum (a b c d : Int) :
    (a-b)+(c-d) = (a+c)-(b+d) := by omega

theorem arc_complement (x total mean : Int) :
    (total-x)-(total-mean) = -(x-mean) := by omega

theorem interpolation (n m q k j : Int) :
    q*((m*k+n)*q-(m*q+j)*k) = q*(n*q-j*k) := by grind

theorem range_error (x y u v e : Int)
    (hx : -e ≤ x-u ∧ x-u ≤ e) (hy : -e ≤ y-v ∧ y-v ≤ e) :
    -2*e ≤ (x-y)-(u-v) ∧ (x-y)-(u-v) ≤ 2*e := by omega

theorem mean_kernel (u v : Int) :
    3*((u-v)*(u-v)+v*v)-2*u*u = u*u-6*u*v+6*v*v := by grind

theorem integrate (x q : Int) :
    x*x*q*q - 2*x*x*x*q+x*x*x*x = x*x*(q-x)*(q-x) := by grind

theorem polarize (x y : Int) :
    x*x+y*y-(x-y)*(x-y) = 2*x*y := by grind

theorem scale (a b : Nat) (h : a ≤ b) :
    2*a*(b-a) ≤ b*b := by
  have h₁ : 2*a*(b-a) + a*a + (b-a)*(b-a) = b*b := by
    have e : b = (b-a)+a := by omega
    generalize b-a = c at *
    rw [e]
    grind
  omega

theorem visit_bounds (x y r q count b : Int) (h : 0 ≤ x ∧ x < q)
    (g : 0 ≤ y ∧ y < q) (s : 0 ≤ r ∧ r < q)
    (hc : count*q = b*q+r+x-y) : b ≤ count ∧ count ≤ b+1 := by
  apply Classical.byContradiction
  intro ht
  by_cases e : count < b
  · have H := Int.mul_le_mul_of_nonneg_right (show count+1 ≤ b by omega) (by omega : 0 ≤ q)
    rw [Int.add_mul, Int.one_mul] at H
    omega
  · have H := Int.mul_le_mul_of_nonneg_right (show b+2 ≤ count by omega) (by omega : 0 ≤ q)
    rw [Int.add_mul] at H
    omega

/-- A tick receives one extra vote exactly across a jump of the floor. -/
theorem hit_floor (q j n : Int) (hq : 0 < q) (hj : 0 ≤ j) (hlt : j < q) :
    (if n % q < j then (1 : Int) else 0) = n/q - (n-j)/q := by
  have hn := Int.emod_add_mul_ediv n q
  have hm := Int.emod_add_mul_ediv (n-j) q
  have zn := Int.emod_nonneg n (by omega : q ≠ 0)
  have zm := Int.emod_nonneg (n-j) (by omega : q ≠ 0)
  have ln := Int.emod_lt_of_pos n hq
  have lm := Int.emod_lt_of_pos (n-j) hq
  have hh : (n/q - (n-j)/q)*q = j + (n-j)%q - n%q := by
    rw [Int.mul_comm, Int.mul_sub]
    omega
  have hc := visit_bounds ((n-j)%q) (n%q) j q (n/q-(n-j)/q) 0
    ⟨zm,lm⟩ ⟨zn,ln⟩ ⟨hj,hlt⟩ (by rw [Int.zero_mul, Int.zero_add]; exact hh)
  rcases (show n/q-(n-j)/q = 0 ∨ n/q-(n-j)/q = 1 by omega) with e | e
  · rw [e, Int.zero_mul] at hh
    split <;> omega
  · rw [e, Int.one_mul] at hh
    split <;> omega

/-- Count hits at the successive ticks with indices 1 through k. -/
def hits (q j x : Int) : Nat → Int
  | 0 => 0
  | k+1 => hits q j x k + if (x + (k+1 : Nat)*j)%q < j then 1 else 0

theorem telescope (q j x : Int) (k : Nat) (hq : 0 < q)
    (hj : 0 ≤ j) (hlt : j < q) :
    hits q j x k = (x+k*j)/q - x/q := by
  induction k with
  | zero => simp [hits]
  | succ k ih =>
    rw [hits, ih, hit_floor _ _ _ hq hj hlt]
    have h : x+(k+1 : Nat)*j-j = x+k*j := by grind
    rw [h]
    omega

theorem balanced (q j x : Int) (k : Nat) (hq : 0 < q)
    (hj : 0 ≤ j) (hlt : j < q) :
    k*j/q ≤ hits q j x k ∧ hits q j x k ≤ (k*j+q-1)/q := by
  rw [telescope q j x k hq hj hlt]
  have hx := Int.emod_add_mul_ediv x q
  have hy := Int.emod_add_mul_ediv (x+k*j) q
  have hl := Int.emod_add_mul_ediv (k*j) q
  have hu := Int.emod_add_mul_ediv (k*j+q-1) q
  have z (v : Int) := Int.emod_nonneg v (by omega : q ≠ 0)
  have b (v : Int) := Int.emod_lt_of_pos v hq
  have sx := z x
  have tx := b x
  have sy := z (x+k*j)
  have ty := b (x+k*j)
  have sl := z (k*j)
  have tu := b (k*j+q-1)
  constructor
  · apply Classical.byContradiction
    intro ht
    have H := Int.mul_le_mul_of_nonneg_left
      (show (x+k*j)/q - x/q + 1 ≤ k*j/q by omega) (by omega : 0 ≤ q)
    rw [Int.mul_add, Int.mul_sub, Int.mul_one] at H
    omega
  · apply Classical.byContradiction
    intro ht
    have H := Int.mul_le_mul_of_nonneg_left
      (show (k*j+q-1)/q + 1 ≤ (x+k*j)/q - x/q by omega) (by omega : 0 ≤ q)
    rw [Int.mul_add, Int.mul_sub, Int.mul_one] at H
    omega

theorem product_step (err a b bound : Nat) (h : err ≤ bound) :
    err * (a*b) ≤ bound * a * b := by
  rw [Nat.mul_assoc bound]
  exact Nat.mul_le_mul_right _ h

theorem split_block (a b x y : Int) :
    a*x+b*y-(a+b)*x = b*(y-x) := by grind

end Primorial.WindowPlacement
#print axioms Primorial.WindowPlacement.arc_sum
#print axioms Primorial.WindowPlacement.arc_complement
#print axioms Primorial.WindowPlacement.interpolation
#print axioms Primorial.WindowPlacement.range_error
#print axioms Primorial.WindowPlacement.mean_kernel
#print axioms Primorial.WindowPlacement.integrate
#print axioms Primorial.WindowPlacement.polarize
#print axioms Primorial.WindowPlacement.scale
#print axioms Primorial.WindowPlacement.visit_bounds
#print axioms Primorial.WindowPlacement.hit_floor
#print axioms Primorial.WindowPlacement.telescope
#print axioms Primorial.WindowPlacement.balanced
#print axioms Primorial.WindowPlacement.product_step
#print axioms Primorial.WindowPlacement.split_block
