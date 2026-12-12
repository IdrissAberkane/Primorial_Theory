import Std

/-! CH04.PROP003. Odd coordinates. Negative turns are tested by moving forwards
from the proposed output. All congruences use divisibility of differences. -/

namespace Primorial.Wheel

def Z (x : Int) := 3*x+1

def turn : Nat → Int → Int
  | 0, x => x
  | d+1, x => 4 * turn d x + 1

theorem conjugacy (d : Nat) (x : Int) : Z (turn d x) = 4^d * Z x := by
  induction d with
  | zero => simp [turn]
  | succ d ih =>
    rw [turn, Int.pow_succ]
    unfold Z at *
    grind

theorem lift (m a b : Int) : 3*m ∣ Z a - Z b ↔ m ∣ a-b := by
  unfold Z
  constructor
  · rintro ⟨t, h⟩
    exact ⟨t, by grind⟩
  · rintro ⟨t, h⟩
    exact ⟨t, by grind⟩

theorem backward (d : Nat) (m x a : Int) (ha : 3*a+1 = 2*x) :
    m ∣ turn d a - x ↔ 3*m ∣ 2*x*4^d - Z x := by
  rw [← lift, conjugacy, show Z a = 2*x from ha, Int.mul_comm (4^d)]

theorem forward (d : Nat) (m y c : Int) (hc : 3*c+1 = 4*y) :
    m ∣ c - turn d y ↔ 3*m ∣ 4*y - 4^d * Z y := by
  rw [← lift, conjugacy, show Z c = 4*y from hc]

theorem pairing_identity (x y : Int) :
    Z x * Z y - 8*x*y = (x+3)*(y+3)-8 := by
  unfold Z
  grind

theorem paired (n r x y : Int) (hu : n.natAbs.Coprime (2*x).natAbs)
    (ha : n ∣ 2*x*r - Z x) :
    n ∣ 4*y - r*Z y ↔ n ∣ (x+3)*(y+3)-8 := by
  have he : (x+3)*(y+3)-8 = -(2*x)*(4*y - r*Z y) - (2*x*r - Z x)*Z y := by
    rw [← pairing_identity]
    grind
  rw [he]
  obtain ⟨u, h⟩ := ha
  constructor
  · rintro ⟨v, hv⟩
    exact ⟨-(2*x)*v-u*Z y, by grind⟩
  · rintro ⟨v, hv⟩
    have hm : n ∣ (2*x)*(4*y - r*Z y) := ⟨-v-u*Z y, by grind⟩
    have hd := Int.natAbs_dvd_natAbs.mpr hm
    rw [Int.natAbs_mul] at hd
    exact Int.natAbs_dvd_natAbs.mp (hu.dvd_of_dvd_mul_left hd)

theorem example_nine :
    Z 7 = 2*11 ∧ Z 17 = 4*13 ∧ turn 1 7 % 9 = 11 % 9 ∧
    turn 1 13 % 9 = 17 % 9 ∧ (11+3 : Int)*(13+3) % 27 = 8 := by
  decide

end Primorial.Wheel

#print axioms Primorial.Wheel.conjugacy
#print axioms Primorial.Wheel.lift
#print axioms Primorial.Wheel.backward
#print axioms Primorial.Wheel.forward
#print axioms Primorial.Wheel.pairing_identity
#print axioms Primorial.Wheel.paired
#print axioms Primorial.Wheel.example_nine
