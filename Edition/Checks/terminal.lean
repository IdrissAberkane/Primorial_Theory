import Std

/-! Local arithmetic steps in TERM.THM002, TERM.PROP002 and TERM.LEM002.
The alternating search, prime distribution estimates and asymptotic
conclusions are outside these declarations. -/
namespace Primorial.Edition.Terminal

theorem diminishingReturns (k common left right : Nat) :
    min k (common + left) + min k (common + right) ≥
    min k common + min k (common + left + right) := by
  omega

theorem outsideStillFits (k larger hits inside outside : Nat)
    (increase : k ≤ larger) (fixed : outside + min k hits ≤ k)
    (uniqueRows : inside ≤ hits) (capacity : inside ≤ larger) :
    outside + inside ≤ larger := by
  omega

theorem restrictCut (old small outside union : Int)
    (optimal : union ≤ old) (supermod : old + outside ≤ small + union) :
    outside ≤ small := by
  omega

theorem overlapFactor (h k : Int) :
    h * (h - 1) - (4*k - 2) * (h-k) = (h-2*k) * (h-2*k+1) := by
  grind

theorem consecutive (a : Int) : 0 ≤ a * (a + 1) := by
  by_cases h : a ≥ 0
  · exact Int.mul_nonneg h (by omega)
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

theorem oddIncrement (h : Int) : (h+1)^2 - h^2 = 2*h+1 := by
  grind

example : 2*(802-9)-(360+442+360) = 424 ∧ 802-793 = (9 : Nat) := by decide
example : 2*(79-13)-(34+44+34) + (2*77-153) = (21 : Nat) := by decide

end Primorial.Edition.Terminal
