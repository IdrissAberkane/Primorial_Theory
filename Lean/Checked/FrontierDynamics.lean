import Std

/-! Integer parts of the fixed-width stationary criterion and the root split. -/
namespace Primorial.FrontierDynamics

theorem balance (D R t B : Nat) (h : R ≤ B) :
    B-R + D*t = B ↔ D*t = R := by omega

theorem one_copy (D R t : Nat) (hp : 0 < R) (h : R < 2*D)
    (ht : D*t = R) : t = 1 := by
  by_cases hx : t = 0
  · rw [hx, Nat.mul_zero] at ht
    omega
  by_cases hx' : t = 1
  · exact hx'
  have k := Nat.mul_le_mul_left D (show 2 ≤ t by omega)
  rw [ht, Nat.mul_comm D 2] at k
  omega

theorem lifts (D c i : Nat) : i+D < D+c ↔ i<c := by omega

theorem fixed_criterion (D j B : Nat) (hd : D ≤ B) :
    D*j+B > B*j ↔ (B-D)*j < B := by
  have t := Nat.mul_le_mul_right j hd
  rw [Nat.sub_mul]
  omega

theorem last_duplicate (B D c m : Nat) (hc : B = D+c)
    (ha : c*m < B) (hb : B < c*(m+1)) :
    0 < c*m-D ∧ c*m-D < c := by rw [Nat.mul_add, Nat.mul_one] at hb; omega

theorem earlier_single (B D c i m : Nat) (hc : B = D+c)
    (hi : i < m) (hm : c*m < B) : c*i < D := by
  have t := Nat.mul_le_mul_left c (show i+1 ≤ m by omega)
  rw [Nat.mul_add, Nat.mul_one] at t
  omega

theorem two_tables : (16-9)*2 < 16 ∧ (16-9)*3 ≥ 16 ∧
    7*2 % 16 = 14 ∧ 7*3 % 16 = 5 ∧ 14 % 9 = 5 := by decide

theorem split_count (c : Nat) (h : 2 ≤ c) :
    2^(c-1) = 2*2^(c-2) := by
  rw [show c-1 = 1+(c-2) by omega, Nat.pow_add, Nat.pow_one]

theorem inverse_lift (a r : Nat) (h : a ≤ r) :
    3^r = (3:Nat)^a * 3^(r-a) := by
  rw [← Nat.pow_add, Nat.add_sub_of_le h]

theorem missing_digits (a r k : Nat) :
    r - a*(k+1) = (r - a*k) - a := by rw [Nat.mul_add, Nat.mul_one]; omega

theorem two_step_loss :
    (49*26 + 126*18)*3456 = 1771*256*27 := by decide

theorem root_layer (c n : Nat) :
    c*(c+1)^n*(c+1) = c*(c+1)^(n+1) := by rw [Nat.pow_succ, Nat.mul_assoc]

theorem strict_loss (B c D : Nat) (hb : B = c+D) (hd : 1 < D) :
    c+1 < B := by omega

theorem larger_example : 4^4 = 256 ∧ 3^5 = 243 ∧ 255/13 = 19 ∧
    2^11 = 2048 ∧ 13*14 = 182 := by decide

end Primorial.FrontierDynamics

#print axioms Primorial.FrontierDynamics.balance
#print axioms Primorial.FrontierDynamics.one_copy
#print axioms Primorial.FrontierDynamics.lifts
#print axioms Primorial.FrontierDynamics.fixed_criterion
#print axioms Primorial.FrontierDynamics.last_duplicate
#print axioms Primorial.FrontierDynamics.earlier_single
#print axioms Primorial.FrontierDynamics.two_tables
#print axioms Primorial.FrontierDynamics.split_count
#print axioms Primorial.FrontierDynamics.inverse_lift
#print axioms Primorial.FrontierDynamics.missing_digits
#print axioms Primorial.FrontierDynamics.two_step_loss
#print axioms Primorial.FrontierDynamics.root_layer
#print axioms Primorial.FrontierDynamics.strict_loss
#print axioms Primorial.FrontierDynamics.larger_example
