import Std

/-! Local arithmetic of the common phase schedules. The valuation of the
    factored moments and the asymptotic choice of parameters are proved in prose. -/
namespace Primorial.Edition.Seats

theorem carry (h p b lost : Int) (hb : 0 < b) (hl : lost ≤ p-b) :
    h < h+p-lost := by omega

theorem strict_jump (x z p q : Int) (step : z-x < p-q) :
    z-p < x-q := by omega

theorem group_separation (a b g : Int) (hg : 0 < g) (ha : a < g) (hb : -g < b) :
    a < 3*g + b := by omega

theorem moment_margin (t S L v : Int) (ht : 2 ≤ t) (hS : L ≤ S)
    (fact : 2*v ≤ t-1) : 0 < (t-1)*(S+1-L)-v := by
  have pos := Int.mul_nonneg (show 0 ≤ t-1 by omega) (show 0 ≤ S-L by omega)
  grind

theorem phase (i c n L e d S gb : Int) (h : gb-i-c = n*L + e)
    (hs : S = d+L+e) :
    i+c+(n-1)*L + (S+1) - (d+1) = gb := by grind

theorem final_cost (e h : Int) : (e+2)-(h+2) = (e+1)-(h+1) := by omega

theorem contrast (d u a : Rat) (h : d*u = u-a) :
    d*a*a+(1-d)*(u-a)*(u-a) = d*a*u := by
  grind

end Primorial.Edition.Seats
