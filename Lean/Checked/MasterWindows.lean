import Std

/-! Boundary expenditure, clipping and the sharp projection profile in Chapter 23. -/
namespace Primorial.MasterWindows

theorem layer_charge (a b : Nat) :
    b - a = b - min a b := by omega

theorem chord (i j x : Int) :
    (j-x)*i+(x-i)*j = (j-i)*x := by grind

theorem priced_merge (a b i j s t u v : Int)
    (hu : u ≤ a*i+b*s) (hv : v ≤ a*j+b*t) :
    u+v ≤ a*(i+j)+b*(s+t) := by grind

theorem split_turns (b R j k : Int) :
    R*(b*k+min k j)-k*(b*R+j) = R*min k j-k*j := by grind

theorem peak_loss (R k j : Int) :
    k*(R-k)-(R*min k j-k*j) =
      if j ≤ k then (k-j)*(R-k) else k*(j-k) := by
  by_cases h : j ≤ k
  · rw [Int.min_eq_right h, ite_eq_left h]
    grind
  · rw [Int.min_eq_left (by omega), ite_eq_right h]
    grind

theorem ambient_shift (R Q k n s : Int) :
    R*(Q*s-k*n) = Q*(R*s-k*n)+(Q-R)*k*n := by grind

theorem filled_overlap (R h j c : Nat) (hj : j < R) :
    min (R*c) (R*h+j) = R * min c h + (if h < c then j else 0) := by
  by_cases g : h < c
  · have m := Nat.mul_le_mul_left R (show h+1 ≤ c by omega)
    rw [Nat.mul_add, Nat.mul_one] at m
    rw [Nat.min_eq_right (by omega), Nat.min_eq_right (by omega), ite_eq_left g]
  · have m := Nat.mul_le_mul_left R (show c ≤ h by omega)
    rw [Nat.min_eq_left (by omega), Nat.min_eq_left (by omega), ite_eq_right g]
    omega

theorem clipping_rank (small big target : Nat) (h : small ≤ big) :
    min target small ≤ min target big := by omega

theorem bonus_first (R j spent first bonus : Nat) (hj : j ≤ R)
    (g : spent+bonus ≤ first) :
    R*spent+j*bonus ≤ R*first := by
  have a := Nat.mul_le_mul_left R g
  have b := Nat.mul_le_mul_right bonus hj
  rw [Nat.mul_add] at a
  omega

theorem price_max (R k : Int) :
    4*k*(R-k)+(R-2*k)^2 = R^2 := by grind

theorem resolution_growth (r s k : Nat) (h : r ≤ s) :
    r*(s-k) ≥ s*(r-k) := by
  by_cases g : k ≤ r
  · have e := Nat.mul_le_mul_right k h
    rw [Nat.mul_sub, Nat.mul_sub, Nat.mul_comm s r]
    omega
  · rw [Nat.sub_eq_zero_of_le (by omega : r ≤ k), Nat.mul_zero]
    omega

theorem clipped_slope (k x R : Nat) (h : k ≤ x) (g : 2*x ≤ R) :
    k*(R-k) ≤ x*(R-x) := by
  have e : (x: Int)*(R-x) - (k:Int)*(R-k) =
      ((x:Int)-k)*((R:Int)-x-k) := by grind
  have p := Int.mul_nonneg (show 0 ≤ (x:Int)-k by omega)
    (show 0 ≤ (R:Int)-x-k by omega)
  have hx : (↑(R-x) : Int) = (R:Int)-x := by omega
  have hk : (↑(R-k) : Int) = (R:Int)-k := by omega
  apply Int.ofNat_le.mp
  rw [Int.natCast_mul, Int.natCast_mul, hx, hk]
  omega

end Primorial.MasterWindows
#print axioms Primorial.MasterWindows.layer_charge
#print axioms Primorial.MasterWindows.chord
#print axioms Primorial.MasterWindows.priced_merge
#print axioms Primorial.MasterWindows.split_turns
#print axioms Primorial.MasterWindows.peak_loss
#print axioms Primorial.MasterWindows.ambient_shift
#print axioms Primorial.MasterWindows.filled_overlap
#print axioms Primorial.MasterWindows.clipping_rank
#print axioms Primorial.MasterWindows.bonus_first
#print axioms Primorial.MasterWindows.price_max
#print axioms Primorial.MasterWindows.resolution_growth
#print axioms Primorial.MasterWindows.clipped_slope
