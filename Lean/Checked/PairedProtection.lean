import Std

/-! Chapter 15. Finite parts of the signed mirror estimate at the actual root. -/
namespace Primorial.PairedProtection

theorem prefix_budget :
    3^15 < (2:Nat)^25 ∧ (2:Nat)^25 < 3^16 ∧
    377 + 15 + 3 = (395:Nat) ∧ 2^23+1 = (8388609:Nat) := by
  decide +kernel

theorem nesting (cost early late : Int) (h : late ≤ early) :
    cost ≤ cost + early - late := by omega

theorem pair_score (lo hi x a b : Int) (l : lo ≤ x) (h : x ≤ hi) :
    a + x*b ≤ max 0 (a + (if b < 0 then lo else hi)*b) := by
  split
  · have := Int.mul_le_mul_of_nonpos_right l (show b ≤ 0 by omega)
    omega
  · have := Int.mul_le_mul_of_nonneg_right h (show 0 ≤ b by omega)
    omega

theorem signed_identity (total loss target erased eps : Int) :
    total*target - erased - (target+eps)*(total-loss) =
    (target+eps)*loss - erased - total*eps := by grind

theorem final_bounds :
    344 * (1404:Nat) < 39 * 12516 ∧
    344 * (13711:Nat) < 380 * 12516 := by decide +kernel

end Primorial.PairedProtection
#print axioms Primorial.PairedProtection.prefix_budget
#print axioms Primorial.PairedProtection.nesting
#print axioms Primorial.PairedProtection.pair_score
#print axioms Primorial.PairedProtection.signed_identity
#print axioms Primorial.PairedProtection.final_bounds
