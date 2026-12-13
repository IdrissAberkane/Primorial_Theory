import Std

/-! Arithmetic behind order tests, integer energy and signed cycles. -/
namespace Primorial.ConductorCost

theorem order12 (t : Nat) : 12 ∣ 8*t ↔ 3 ∣ t := by omega

theorem order6 (t : Nat) : 6 ∣ 3*t ↔ 2 ∣ t := by omega

theorem zero_mode (i j : Nat) :
    (2*i+3*j)%6 = 0 ↔ i%3 = 0 ∧ j%2 = 0 := by omega

theorem half_box :
    ((List.range 3).flatMap fun i =>
      (List.range 2).map fun j => (2*i+3*j)%6) = [0,3,2,5,4,1] := by decide

theorem positive_product (a b : Nat) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    1 ≤ a*b := Nat.mul_pos ha hb

theorem binary_norm (a : Nat) (h : 0 < a) : a/a = 1 := Nat.div_self h

theorem four_cost : 4*(1+4+1) - 4*4 = 8 := by decide

theorem smooth (a b : Nat) (h : b+1 < a) :
    (a-1)*(a-1)+(b+1)*(b+1) < a*a+b*b := by
  obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le (show b+2 ≤ a by omega)
  rw [hk, show b+2+k-1=b+1+k by omega]
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_one, Nat.one_mul]
  omega

theorem move (a b : Nat) (h : a < b) : a+1 ≤ b := h

theorem threshold : 5*17-9*9 = 4 ∧ 5*21-9*9 = 24 := by decide

theorem signed_cycle (n : Nat) : (4*n+3*n)%7 = 0 ∧ (6*n+n)%7 = 0 := by omega

theorem unit_cube :
    let a := [0,1,2,3,3,4,5,6]
    (List.range 7).map (fun r => a.count r) = [1,1,1,2,1,1,1] := by decide

theorem punctured : (List.range 8).map (·%9) = [0,1,2,3,4,5,6,7] := by decide

#print axioms order12
#print axioms order6
#print axioms zero_mode
#print axioms half_box
#print axioms positive_product
#print axioms binary_norm
#print axioms four_cost
#print axioms smooth
#print axioms move
#print axioms threshold
#print axioms signed_cycle
#print axioms unit_cube
#print axioms punctured

end Primorial.ConductorCost
