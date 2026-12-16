import Std

namespace Primorial.BookIXReview

theorem jump_variance (m a : Rat) :
    m*a - m*m ≤ a*a/4 := by
  have h : 0 ≤ (2*m-a)*(2*m-a) := by
    rcases (show 2*m-a ≤ 0 ∨ 0 ≤ 2*m-a from Rat.le_total) with hn | hp
    · have h' := Rat.mul_nonneg (show 0 ≤ a-2*m by grind) (show 0 ≤ a-2*m by grind)
      grind
    · exact Rat.mul_nonneg hp hp
  grind

theorem three_scales (a b c d e h i j : Rat)
    (l : 4*h = 5*b - 2*a - 2*c)
    (m : 4*i = 5*c - 2*b - 2*d)
    (r : 4*j = 5*d - 2*c - 2*e) :
    8*h + 20*i + 8*j = 17*c - 4*(a+e) := by grind

theorem switch_count (a b r : Int) :
    (r*a+b) - (a+r*b) = (r-1)*(a-b) := by grind

theorem twin_width :
    (1-2/3 : Rat)*(1-2/5)*(1-2/7) = 2*15/210 ∧
    (1-1/7 : Rat)/2 = 3/7 ∧ (1+1/7 : Rat)/2 = 4/7 := by decide +kernel

end Primorial.BookIXReview

#print axioms Primorial.BookIXReview.jump_variance
#print axioms Primorial.BookIXReview.three_scales
#print axioms Primorial.BookIXReview.switch_count
#print axioms Primorial.BookIXReview.twin_width
