import Std

/-! Exact identities used in the two-list experiment. In the first identity
    a class receives a or a+1 votes, and exactly j classes have the larger load.
    In the second identity v counts the survivors before the current prime. -/
namespace Primorial.Edition.Horizon

theorem pairCount (a d j : Int) :
    d * ((d-j)*a^2 + j*(a+1)^2) =
      (d*a+j)^2 + j*(d-j) := by grind

theorem centered (y v q : Int) :
    (q*y-v)^2 = q^2*y^2 - 2*q*y*v + v^2 := by grind

theorem collision (s u : Int) (hu : 0 ≤ u)
    (miss : u = 0 → s = 0) (hit : 0 < u → s = 1) :
    2*u - u*(u-1) ≤ 2*s := by
  by_cases h : u = 0
  · rw [miss h, h]
    decide
  · have a := hit (by omega)
    have b : 0 ≤ (u-1)*(u-2) := by
      by_cases k : u = 1
      · rw [k]
        decide
      · exact Int.mul_nonneg (by omega) (by omega)
    grind

theorem varianceAtThirteen :
    (1+5+32+176+861+3140+7801+9834+6117+1740+304+19 : Nat) = 30030 ∧
    (5+2*32+3*176+4*861+5*3140+6*7801+7*9834+8*6117+9*1740+10*304+11*19 : Nat)
      = 10*20323 ∧
    (5+4*32+9*176+16*861+25*3140+36*7801+49*9834+64*6117+81*1740+100*304+121*19 : Nat)
      * 30030 * 45090045 = 69744088*30030^2 + (10*20323)^2*45090045 := by decide

end Primorial.Edition.Horizon
