import Std

/- Scale each discrepancy by the period to use exact integers.
   h ranges over the doubling orbit at a fixed starting point.
   The caller supplies the attained minimum on the finite orbit. -/
namespace Blowout

theorem contrast (s t d : Int) :
    2 * (s - d) = (s - t) + ((s + t) - 2 * d) := by omega

theorem orbitLoss (D C : Nat → Int) (k : Nat)
    (step : ∀ i, 2 * D i = C i + D (i+1))
    (least : ∀ i, D k ≤ D i) :
    C k ≤ D 0 := by
  have ha := step k
  have hb := least (k+1)
  have hc := least 0
  omega

theorem voidForcesContrast (D C : Nat → Int) (k : Nat) (mass : Int)
    (step : ∀ i, 2 * D i = C i + D (i+1))
    (least : ∀ i, D k ≤ D i)
    (empty : D 0 = -mass) :
    mass ≤ -C k := by
  have := orbitLoss D C k step least
  omega

theorem gapStarts (g h : Nat) (hpos : 1 ≤ h) :
    (g - 1) - (h - 1) = g - h := by omega

theorem weightedCover (total covered budget : Nat)
    (coverage : total ≤ covered) (capacity : covered ≤ budget) :
    total ≤ budget := by omega

#print axioms orbitLoss
#print axioms voidForcesContrast
end Blowout
