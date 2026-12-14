import Std

/-! Finite identities for Chapter 25, Part I. -/
namespace Primorial.TranslatedWindow

theorem nestedMass (a b n : Rat) (ha : a ≠ 0) :
    b / a * (a / n) = b / n := by
  rw [Rat.div_def a n, ← Rat.mul_assoc, Rat.div_mul_cancel ha, Rat.div_def b n]

theorem emptyGap (s m : Rat) (hm : m ≠ 0) :
    (s - m) / m = -1 ↔ s = 0 := by
  have h := Rat.div_mul_cancel (a := s - m) hm
  grind

theorem intervalRemainder (H D : Nat) :
    (H % D) * (D - H % D) ≤ H * D :=
  Nat.mul_le_mul (Nat.mod_le H D) (Nat.sub_le D _)

theorem quarterErrors (B R e f : Nat) (h : B ≤ R + e + f)
    (he : 4 * e ≤ B) (hf : 4 * f ≤ B) : B ≤ 2 * R := by omega

theorem backwardProduct (s : Rat) (f : List Rat) :
    f.foldl (· * ·) s = s * f.prod := by
  induction f generalizing s with
  | nil => simp
  | cons a t ih => rw [List.foldl_cons, ih, List.prod_cons, Rat.mul_assoc]

theorem twinFactor (q : Int) :
    q * (q - 2) = (q - 1)^2 - 1 := by grind

theorem twinsAtFive :
    ((List.range' 6 18).filter fun n => Nat.gcd (n*(n+2)) 30 == 1) = [11,17] := by decide

theorem squareGuard (h x : Int) (hh : 0 ≤ h) :
    (1 - h) * x^2 ≤ if h = 0 then x^2 else 0 := by
  split
  · subst h; simp
  · exact Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (Int.sq_nonneg x)

end Primorial.TranslatedWindow
#print axioms Primorial.TranslatedWindow.nestedMass
#print axioms Primorial.TranslatedWindow.emptyGap
#print axioms Primorial.TranslatedWindow.intervalRemainder
#print axioms Primorial.TranslatedWindow.quarterErrors
#print axioms Primorial.TranslatedWindow.backwardProduct
#print axioms Primorial.TranslatedWindow.twinFactor
#print axioms Primorial.TranslatedWindow.twinsAtFive
#print axioms Primorial.TranslatedWindow.squareGuard
