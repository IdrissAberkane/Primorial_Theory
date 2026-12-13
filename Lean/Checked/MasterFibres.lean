import Std

/-! Chapter 23 D. Affine records, real and integral TV costs, and divisor valuations. -/
namespace Primorial.MasterFibres

theorem split_excess (x y : Int) :
    max 0 x + max 0 y = max (max 0 (x+y)) (max x y) := by omega

theorem visible (x y : Int) :
    max 0 (x+y) ≤ max 0 x + max 0 y := by omega

theorem row_identity (a s k d : Int) :
    s*(k+d)-a*k = s*d+(s-a)*k := by grind

theorem heavy_end (a s k : Int) (h : a ≤ s) (hk : 1 ≤ k) :
    s-a ≤ (s-a)*k := by
  have t := Int.mul_nonneg (show 0 ≤ s-a by omega) (show 0 ≤ k-1 by omega)
  rw [Int.mul_sub, Int.mul_one] at t
  omega

theorem light_end (a s k j : Int) (h : s ≤ a) (hk : k ≤ j) :
    (s-a)*j ≤ (s-a)*k := by
  have t := Int.mul_nonpos_of_nonpos_of_nonneg
    (show s-a ≤ 0 by omega) (show 0 ≤ j-k by omega)
  rw [Int.mul_sub] at t
  omega

theorem flat_complement (s m k d : Int) :
    s*(k+d)+s*(m-k-d)=s*m := by grind

theorem balanced_mass (u k v : Int) :
    (k-v)*u+v*(u+1) = k*u+v := by grind

theorem transfer (x y step : Int) (h : y+step ≤ x) (g : 0 ≤ step) :
    max 0 (x-step)+max 0 (y+step) ≤ max 0 x+max 0 y := by omega

theorem mean_order (j n m k : Int) (h : n*k < j*m) :
    (n-j)*k < j*(m-k) := by
  rw [Int.sub_mul, Int.mul_sub]
  omega

theorem clipped_total (h e : Nat) (he : e ≤ h) :
    e+(h-e+1)=h+1 := by omega

theorem tail_increase (l k : Int) (hk : 0 ≤ k) :
    (l-k)*(l+1) ≤ (l+1-k)*l := by
  have t : (l+1-k)*l-(l-k)*(l+1)=k := by grind
  omega

theorem last_ratio (q h e : Int) (hq : 2 ≤ q) (he : e ≤ h) :
    1 ≤ (h-e+1)*(q-1) := by
  have t := Int.mul_nonneg (show 0 ≤ h-e by omega) (show 0 ≤ q-1 by omega)
  rw [Int.add_mul, Int.one_mul]
  omega

theorem small_tables :
    2+2+0+0+9+1+1+1 = 16 ∧ 9-2=7 ∧
    1+1+0+0+5+1+0+0 = 8 ∧ 2*(5-1)-7=1 := by decide

end Primorial.MasterFibres
#print axioms Primorial.MasterFibres.split_excess
#print axioms Primorial.MasterFibres.visible
#print axioms Primorial.MasterFibres.row_identity
#print axioms Primorial.MasterFibres.heavy_end
#print axioms Primorial.MasterFibres.light_end
#print axioms Primorial.MasterFibres.flat_complement
#print axioms Primorial.MasterFibres.balanced_mass
#print axioms Primorial.MasterFibres.transfer
#print axioms Primorial.MasterFibres.mean_order
#print axioms Primorial.MasterFibres.clipped_total
#print axioms Primorial.MasterFibres.tail_increase
#print axioms Primorial.MasterFibres.last_ratio
#print axioms Primorial.MasterFibres.small_tables
