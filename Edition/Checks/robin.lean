import Std

/-! Arithmetic fragments of "Robin's inequality and the layers of a primorial".
These lemmas do not formalize real logarithms, the prime number theorem,
Littlewood's oscillation theorem or Robin's criterion. -/
namespace Primorial.Edition.Robin

theorem smallerRecord (n m : Nat) (r s : Rat)
    (nPositive : 0 < n) (less : m < n) (rPositive : 0 < r)
    (best : s * n ≤ r * m) : s < r := by
  have aux := Rat.mul_lt_mul_of_pos_left
    (show (m : Rat) < n by exact_mod_cast less) rPositive
  apply Classical.byContradiction
  intro h
  have pos : (0 : Rat) < n := by exact_mod_cast nPositive
  have := Rat.mul_le_mul_of_nonneg_right
    (show r ≤ s by grind) (show (0 : Rat) ≤ n by grind)
  grind

theorem stackCap (r qpow cutoff : Nat)
    (h : (r+1)*qpow + r < r*qpow + (r+1)*cutoff) :
    qpow + r < (r+1)*cutoff := by grind

theorem lowerBlock (j m : Nat) (hj : 2 ≤ j) (hm : 1 ≤ m) :
    j*m-1 < j*m ∧ j*m < j*m+1 := by
  have := Nat.mul_pos (show 0 < j by omega) (show 0 < m by omega)
  omega

theorem exchangeSigns (j m u : Rat)
    (h : 1 < m*(j-u)) : m*u < j*m-1 := by grind

theorem reverseSigns (j m v : Rat)
    (h : 1 < m*(v-j)) : j*m+1 < m*v := by grind

theorem oppositeMoves (d a b : Rat) (h : a < d) (k : d < b) :
    0 < d-a ∧ d-b < 0 := by grind

theorem exactMargin (F γ E T B C : Rat)
    (decomposition : F-γ = E-(T+B)) (minimum : C ≤ T+B) :
    γ-F = C-E+(T+B-C) ∧ C-E ≤ γ-F := by grind

theorem errorBudget (T B e a b : Rat)
    (lower : a ≤ T) (upper : b ≤ B) (failure : T+B ≤ e) :
    a+b ≤ e := by grind

theorem phaseBoundary (x y : Rat) (hx : 0 < x) :
    x*(x+y^2/x-2*y) = (x-y)^2 := by
  have := Rat.div_mul_cancel (a := y^2) (Rat.ne_of_gt hx)
  grind

theorem bandBound (a b c β : Rat)
    (ha : -β ≤ a) (hb : b ≤ β) (hc : -β ≤ c) :
    1/2+5*b/4-a/2-c/2 ≤ 1/2+9*β/4 := by grind

theorem cancelInitial (s t C v initial : Rat) :
    (v*C*initial + t) - v*(C*initial + s) = t-v*s := by grind

theorem finiteComparisons : (80:Rat)/21 < 403/105 ∧
    (403:Rat)/105 < 39/10 ∧ 2*3*5*7*11*13*24 = 720720 := by decide +kernel

#print axioms smallerRecord
#print axioms stackCap
#print axioms lowerBlock
#print axioms exchangeSigns
#print axioms reverseSigns
#print axioms oppositeMoves
#print axioms exactMargin
#print axioms errorBudget
#print axioms phaseBoundary
#print axioms bandBound
#print axioms cancelInitial
#print axioms finiteComparisons

end Primorial.Edition.Robin
