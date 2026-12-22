import Std

namespace Primorial.Edition.Recursion

/-- At fixed tail v, widening the gap product z and lowering c
preserves a narrower rival's success, with both prices over one denominator. -/
theorem narrower (t u v w z z' c c' : Nat)
    (size : u < t*z) (gain : c*v ≤ w) (hz : z ≤ z') (hc : c' ≤ c) :
    u < t*z' ∧ c'*v ≤ w :=
  ⟨Nat.lt_of_lt_of_le size (Nat.mul_le_mul_left t hz),
   Nat.le_trans (Nat.mul_le_mul_right v hc) gain⟩

/-- Reverse propagation for a wider rival. -/
theorem wider (t u v w z z' c c' : Nat)
    (size : z'*u < t) (gain : v ≤ c'*w) (hz : z ≤ z') (hc : c' ≤ c) :
    z*u < t ∧ v ≤ c*w :=
  ⟨Nat.lt_of_le_of_lt (Nat.mul_le_mul_right u hz) size,
   Nat.le_trans gain (Nat.mul_le_mul_right w hc)⟩

theorem middle_loses :
    60480 < 37*2160 ∧ 1211573*37*17280 > 38*26257*774144 := by decide

theorem check_counts :
    676+17414+39906+21003+161+1 = 79161 ∧ 2455+95+29 = 2579 := by decide

end Primorial.Edition.Recursion
