import Std

/-! Local steps of the Fano bound and the projective plane calculation.
    The incidence estimates and asymptotic statements have separate proofs. -/
namespace Primorial.Edition.Stability

theorem pair_cost (p h a : Rat) (ha : 1 ≤ a) (hp : -p ≤ a)
    (hh : -h ≤ 1) (hs : -(p+h) ≤ 1) : max (-p) 0 + max (-h) 0 ≤ a := by
  grind

theorem centered_slack (q u v w : Int) :
    let d := q^2+q+1;
    -d*(1-u)+q*d*(1-v)-q^3*(1-w) =
      -1+q^3*(w-v)+d*(u-v)+v := by
  dsimp
  grind

theorem incidence_sum (q u v w : Int) :
    let d := q^2+q+1;
    d*(q*w+u)-(q+1)*d*v = q*d*(w-v)+d*(u-v) := by
  dsimp
  grind

theorem line_cost (t : Int) (ht : 5 ≤ t) : 16*t+2 ≤ 21*(t-1) := by omega

theorem division_margin (q B d s : Int) (hd : 0 ≤ d) (hs : 0 ≤ s)
    (hq : 22*B ≤ q) :
    q*d*(2-s)+B*22*d*s ≤ 2*q*d := by
  have pos := Int.mul_nonneg (Int.mul_nonneg hd hs) (show 0 ≤ q-22*B by omega)
  grind

end Primorial.Edition.Stability
