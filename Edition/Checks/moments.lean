import Std

/-! Local algebra and rounding. The limiting arguments use the proofs in the text. -/
namespace Primorial.Edition.Moments

theorem cubicMean (a : Rat) :
    12 - 12*a + 5*a^2 - a^3 = (2-a)*(a^2-3*a+6) := by grind

theorem diagonal (m j a : Rat) :
    (m+1-j)^2 - a - (m+1-a)*(m+1-j) =
      -j*(m+1-j) + a*(m-j) := by grind

theorem edgeLaw (c b a u : Rat) :
    2*(c+b) + (c+4*b+12*a+24*u) = 3*(c+2*b+4*a+8*u) := by grind

def scaledCost (r : Nat) := 64*r^3 + 448*r^2 + 804*r

theorem finiteWitness :
    96*17877 + scaledCost 130 < 15*10000000 ∧
    15*10000000 ≤ 96*17878 + scaledCost 130 ∧
    15*10000000 < scaledCost 131 := by decide

end Primorial.Edition.Moments
