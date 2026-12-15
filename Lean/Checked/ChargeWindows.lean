import Std

/-! CH09.THM002 and CH09.THM005. Algebra of the sliding sums, a
shared coefficient and the cost of the internal vertical letters. -/
namespace Primorial.ChargeWindows
open Lean.Grind
variable {R : Type} [CommRing R]

def recent (s : Int → R) (n : Int) : Nat → R
  | 0 => 0
  | j+1 => recent s n j + s (n-j)

theorem slide (s : Int → R) (n : Int) (j : Nat) :
    recent s n j - recent s (n-1) j = s n - s (n-j) := by
  induction j with
  | zero => simp only [recent]; grind
  | succ j ih =>
    rw [recent, recent, show n-↑(j+1) = n-1-j by omega]
    grind

variable [LE R] [LT R] [Std.IsLinearOrder R] [Std.LawfulOrderLT R] [OrderedRing R]

theorem shared_part (e x y pivot lo hi : R) (he : e ≤ 1) (hx : x ≤ hi) (hy : lo ≤ y) :
    (e*pivot + (1-e)*x) - (e*pivot + (1-e)*y) ≤ (1-e)*(hi-lo) := by
  have h := OrderedRing.mul_nonneg (show 0 ≤ 1-e by grind) (show 0 ≤ hi-lo-(x-y) by grind)
  grind

theorem joint_cost (q d v : Nat) (hq : 0 < q) :
    3^d*q + v ≤ 3^(d+v)*q := by
  induction v with
  | zero => simp
  | succ v ih =>
    have hp : 0 < 3^(d+v)*q := Nat.mul_pos (Nat.pow_pos (by decide)) hq
    rw [← Nat.add_assoc, ← Nat.add_assoc d, Nat.pow_succ, Nat.mul_right_comm]
    omega

theorem phase_count :
    746704213 * (67409^21 * 46749165) < 195520^21 * 6776151 ∧
    195520^21 * 6776151 ≤ 746704214 * (67409^21 * 46749165) := by
  decide

end Primorial.ChargeWindows

#print axioms Primorial.ChargeWindows.slide
#print axioms Primorial.ChargeWindows.shared_part
#print axioms Primorial.ChargeWindows.joint_cost
#print axioms Primorial.ChargeWindows.phase_count
