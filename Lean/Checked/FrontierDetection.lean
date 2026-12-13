import Std

/-! Integer identities underlying the positive mass tests. -/
namespace Primorial.FrontierDetection

theorem cell_loss (a b : Nat) :
    (a-b)+(b-a)+2*min a b = a+b := by omega

theorem finer (a b c d : Nat) :
    min a b + min c d ≤ min (a+c) (b+d) := by omega

theorem root_identity (W w e t : Int) :
    W*(w+t)-W*(w+e) = W*(t-e) := by grind

theorem lost_sign (U W r u : Int) :
    (U+W)*r-W*(r+u) = U*r-W*u := by grind

theorem cell_enclosure (w e t D M : Nat) (he : e ≤ t)
    (h : M*(w+e) = D*(w+t)) : M*w ≤ D*(w+t) ∧ D*(w+t) ≤ M*(w+t) := by
  rw [← h]
  exact ⟨Nat.mul_le_mul_left M (by omega), Nat.mul_le_mul_left M (by omega)⟩

theorem odd_cell (j q : Nat) :
    3*(1+2*q*j)+1 = 4+6*q*j := by grind

theorem vertical (x : Nat) : 3*(4*x+1)+1 = 4*(3*x+1) := by omega

theorem seed (x : Nat) : (4*(2*x+1)+1)%8 = 5 := by omega

theorem strict_prefix (u threshold missed : Nat) (small : u < threshold)
    (early : threshold ≤ missed) (lost : missed ≤ u) : False := by omega

theorem last_excluded (k : Nat) (h : 0 < k) : k-1 < k ∧ k ≤ k-1+1 := by omega

theorem late_split (w W H : Nat) (hw : w ≤ W) (hW : W ≤ H) :
    H-w = (H-W)+(W-w) := by omega

theorem finite_example : 6*3-4*5 = (0 : Nat) ∧ 4*5-6*3=2 ∧
    8*7000 < 9*81^2 ∧ 375 < 4*100 := by decide

end Primorial.FrontierDetection
#print axioms Primorial.FrontierDetection.cell_loss
#print axioms Primorial.FrontierDetection.finer
#print axioms Primorial.FrontierDetection.root_identity
#print axioms Primorial.FrontierDetection.lost_sign
#print axioms Primorial.FrontierDetection.cell_enclosure
#print axioms Primorial.FrontierDetection.odd_cell
#print axioms Primorial.FrontierDetection.vertical
#print axioms Primorial.FrontierDetection.seed
#print axioms Primorial.FrontierDetection.strict_prefix
#print axioms Primorial.FrontierDetection.last_excluded
#print axioms Primorial.FrontierDetection.late_split
#print axioms Primorial.FrontierDetection.finite_example
