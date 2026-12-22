import Std

/-! Local arithmetic in the phase budget argument.  The asymptotic
    assertions and prime distribution inputs are proved in the book. -/
namespace Primorial.Edition.Prices

theorem normalized_change (x q k struck : Int) :
    (x - struck)*q - x*(q-k) = x*k - struck*q := by grind

theorem early_slack (m n v w : Rat) (hw : v ≤ w)
    (a : (3/1000 : Rat) * w ≤ m) (b : n ≤ v/1000) :
    w/500 ≤ m - n := by grind

theorem late_charge (x α β T : Rat) (hx : x ≤ α + β)
    (ha : α < T/2) (hb : β < T/2) : x < T := by grind

theorem grid_dominates (a b w v : Int) (hab : a ≤ b) (h : v ≤ w) :
    (b-a)*v ≤ (b-a)*w := by
  have pos := Int.mul_nonneg (show 0 ≤ b-a by omega) (show 0 ≤ w-v by omega)
  grind

theorem residual (k j m a b c : Int) :
    m*(j+1)*c + j*a - k*(a-b) =
    m*(j+1)*c - ((k-j)*a-k*b) := by grind

theorem twin_partition :
    (8+72+63 : Nat) = 143 ∧ (72+2*63 : Nat) = 2*9*11 ∧
    (12+1322+7257+9976+7246+3545+652+20 : Nat) = 30030 ∧
    (1322+2*7257+3*9976+4*7246+5*3545+6*652+7*20 : Nat) = 65*1485 ∧
    (30030*8*3 : Nat) = 210*143*12*2 := by decide

end Primorial.Edition.Prices
