import Std

/-! Chapter 24 G. Cleared arithmetic in the Hurwitz tests. -/
namespace Primorial.FrontierHurwitz

theorem histogram (h w u p v a : Int) (total : h = w+u)
    (part : h*p = w*v+a) : a = u*p+w*(p-v) := by grind

theorem projected (a c w u p q x y : Int) :
    a*(u*p+w*(p-x))+c*(u*q+w*(q-y)) =
      (a*p+c*q)*u+w*(a*(p-x)+c*(q-y)) := by grind

theorem balance (l m u v d e : Int) (h : l*v = m*u+d+e) :
    d = (l-m)*u-l*(u-v)-e := by grind

theorem bracket (u d t e n : Int) (lo : 0 ≤ e)
    (hi : e ≤ n*u) (h : d = t*u-e) :
    (t-n)*u ≤ d ∧ d ≤ t*u := by grind

theorem normalize (h w u d : Int) (hw : h = w+u) :
    h*d = w*d+u*d := by grind

theorem separation (x e : Int) (h : 5*x ≤ 1000*e)
    (he : e ≤ 0) (hx : 0 ≤ x) : x = 0 := by omega

theorem strict_drop :
    54080*1000 - 1578*34000 > 790*500 := by decide

theorem seed_words : 3*2^20 = 3145728 := by decide

theorem signed_price (a b x y : Int) (h : a*x = b*y) (z : Int) :
    z = z + (a*x-b*y) := by omega

theorem positive_cost (a m v : Int) (lo : 0 ≤ m) (hi : m ≤ a) :
    m*v ≤ a*max v 0 := by
  by_cases hv : 0 ≤ v
  · rw [show max v 0 = v by omega]
    exact Int.mul_le_mul_of_nonneg_right hi hv
  · rw [show max v 0 = 0 by omega, Int.mul_zero]
    exact Int.mul_nonpos_of_nonneg_of_nonpos lo (by omega)

theorem tail_product (q d : Int) (k : Nat) :
    d*(q^k) + d*(q^k)*(q-1) = d*q^(k+1) := by
  rw [Int.pow_succ]
  grind

theorem three_errors (x y z : Int) (hz : x+y+z=0) (hx : 0 ≤ x) :
    max (max (max x (-x)) (max y (-y))) (max z (-z)) = max (max x (x+y)) (-y) := by omega

theorem tariff (x y a c : Int) (hx : 0 ≤ x) (h : c ≤ a) :
    c*(x+y) ≤ a*x+c*y := by
  rw [Int.mul_add]
  exact Int.add_le_add_right (Int.mul_le_mul_of_nonneg_right h hx) _

theorem final_budget :
    541*35 < 20*965 ∧ 20*1000 < 39*723 := by decide

end Primorial.FrontierHurwitz
#print axioms Primorial.FrontierHurwitz.histogram
#print axioms Primorial.FrontierHurwitz.projected
#print axioms Primorial.FrontierHurwitz.balance
#print axioms Primorial.FrontierHurwitz.bracket
#print axioms Primorial.FrontierHurwitz.normalize
#print axioms Primorial.FrontierHurwitz.separation
#print axioms Primorial.FrontierHurwitz.strict_drop
#print axioms Primorial.FrontierHurwitz.seed_words
#print axioms Primorial.FrontierHurwitz.signed_price
#print axioms Primorial.FrontierHurwitz.positive_cost
#print axioms Primorial.FrontierHurwitz.tail_product
#print axioms Primorial.FrontierHurwitz.three_errors
#print axioms Primorial.FrontierHurwitz.tariff
#print axioms Primorial.FrontierHurwitz.final_budget
