import Std

/-! CH04.THM008. Bounds for lifted ticks and a frequency separation at the prime three. -/

namespace Primorial.ArcLifts

theorem lift_bounds (a u L : Nat) (ha : a < L) :
    u*L ≤ a+u*L ∧ a+u*L < (u+1)*L := by
  rw [Nat.add_mul, Nat.one_mul]
  omega

theorem lift_digit (a u L : Nat) (ha : a < L) :
    (a+u*L)/L = u := by
  have hL : 0 < L := by omega
  rw [Nat.mul_comm u L, Nat.add_mul_div_left _ _ hL, Nat.div_eq_of_lt ha, Nat.zero_add]

theorem sub_tick (a L D e : Nat) (ha : a < L) (he : e < D) :
    a*D+e < L*D := by
  have h := Nat.mul_le_mul_right D (show a+1 ≤ L from ha)
  rw [Nat.add_mul, Nat.one_mul] at h
  omega

theorem refined_digit (a u L D e : Nat) (ha : a < L) (he : e < D) :
    ((a+u*L)*D+e)/(L*D) = u := by
  rw [show (a+u*L)*D+e = (a*D+e)+u*(L*D) by grind]
  exact lift_digit _ _ _ (sub_tick a L D e ha he)

theorem refined_box (a u L D e M : Nat) (ha : a < L) (he : e < D) (hu : u < M) :
    u*(L*D) ≤ (a+u*L)*D+e ∧ (a+u*L)*D+e < (u+1)*(L*D) ∧ (u+1)*(L*D) ≤ M*(L*D) := by
  rw [show (a+u*L)*D+e = (a*D+e)+u*(L*D) by grind]
  have h := lift_bounds _ u _ (sub_tick a L D e ha he)
  exact ⟨h.1, h.2, Nat.mul_le_mul_right _ hu⟩

theorem frequency_unit (a b : Int) (d : Nat) (hb : ¬ 3 ∣ b) :
    ¬ 3 ∣ 9^(d+1)*a-b := by
  rintro ⟨t, ht⟩
  apply hb
  refine ⟨3*9^d*a-t, ?_⟩
  rw [Int.pow_succ] at ht
  grind

end Primorial.ArcLifts

#print axioms Primorial.ArcLifts.lift_bounds
#print axioms Primorial.ArcLifts.lift_digit
#print axioms Primorial.ArcLifts.sub_tick
#print axioms Primorial.ArcLifts.refined_digit
#print axioms Primorial.ArcLifts.refined_box
#print axioms Primorial.ArcLifts.frequency_unit
