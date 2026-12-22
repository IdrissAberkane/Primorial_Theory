import Std

/-! Exact arithmetic for the linear sieve chapter. Analytic estimates, the
    Selberg weights and the probabilistic iteration are proved in the text. -/
namespace Primorial.Edition.Sieve

theorem contraction_arithmetic :
    (15/13 - 13/15 : Rat)/2 < 25/169 ∧
    (11/6 : Rat)*(90/169) < 49/50 ∧ (11/4 : Rat)/3 < 49/50 := by grind

theorem absorb (p c e : Rat) (hc : 0 ≤ c)
    (hp : p ≤ 49/50) (he : e ≤ c/100) :
    c * (p + 1/100) + e ≤ c := by
  have h := Rat.mul_nonneg hc (show 0 ≤ 49/50 - p by grind)
  grind

theorem class_energy (q n m : Int) (hm : 0 ≤ m)
    (h : 2*m < q*n ∨ 2*(q*n) < m) :
    m*m ≤ 4 * (q*n - m)^2 := by
  rcases h with hi | lo
  · have h' := Int.mul_nonneg
      (show 0 ≤ 2*(q*n-m) - m by omega)
      (show 0 ≤ 2*(q*n-m) + m by omega)
    grind
  · have h' := Int.mul_nonneg
      (show 0 ≤ 2*(m-q*n) - m by omega)
      (show 0 ≤ 2*(m-q*n) + m by omega)
    grind

theorem changed_steps (k m good bill : Int) (hk : 0 ≤ k) (hm : 0 < m)
    (steps : k < 2*good) (hits : 4*good*m ≤ bill) :
    k*m < bill := by
  have h := Int.mul_pos (show 0 < 4*good-k by omega) hm
  grind

theorem quadratic_table :
    (4+246+1176+784 : Nat) = 2210 ∧
    (246+2*1176+3*784 : Nat) = 4950 ∧
    (24+120+77 : Nat) = 221 ∧
    (2*2210 : Nat) = 4*1105 := by decide

end Primorial.Edition.Sieve
