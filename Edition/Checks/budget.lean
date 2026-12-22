import Std

/-! Local algebra of the interval tariff. The circle measure argument,
the analytic estimates and the choices of clocks are in the text. -/
namespace Primorial.Edition.Budget

theorem eight_survivor_gap : (385 : Nat) - 1 - (77 + 55 + 35) = 217 := by decide

theorem join (z u prev next : Rat) (skip : u ≤ z + prev)
    (order : prev ≤ next) : u ≤ z + next := by grind

theorem charge_left (x w : Rat) (h : w ≤ x) (h1 : x ≤ 1) :
    x + x*w - w = x*x + (1-x)*(x-w) ∧
    0 ≤ (1-x)*(x-w) := by
  constructor
  · grind
  · exact Rat.mul_nonneg (by grind) (by grind)

theorem charge_right (x w : Rat) (h : x ≤ w) (h0 : 0 ≤ x) :
    x + x*w - x = x*x + x*(w-x) ∧
    0 ≤ x*(w-x) := by
  constructor
  · grind
  · exact Rat.mul_nonneg h0 (by grind)

theorem norm_step (u q : Int) :
    (u+q)^2+(u+q)*(u+2*q)-(u+2*q)^2 = u^2+u*q-q^2 := by grind

theorem reverse_step (u q : Int) (pos : 2*u > q) (small : u < q) :
    0 < 2*u-q ∧ 0 < q-u ∧ q-u < q ∧
    (2*u-q)+(q-u) = u ∧ (2*u-q)+2*(q-u) = q := by omega

theorem drift (q Q : Rat) :
    Q*Q + q*q - 2*Q*q = (q-Q)^2 := by grind

theorem positive_coefficient :
    1693 * ((120 : Int)*1000^5 + 120*577*1000^4 + 60*577^2*1000^3
      + 20*577^3*1000^2 + 5*577^4*1000 + 577^5) > 3*120*1000^6 := by decide

theorem excess_square (t v : Rat) : t^2 - 2*v*t + v^2 ≥ 0 := by
  by_cases h : 0 ≤ t - v
  · have hh := Rat.mul_nonneg h h
    grind
  · have h2 : 0 ≤ v - t := by grind
    have hh := Rat.mul_nonneg h2 h2
    grind

theorem two_intervals (g L c R T : Rat) (h : T ≤ R)
    (cap : 0 ≤ 1 - 2*c)
    (hits : 2*g*L ≤ R + (1-2*c)*T + c*c*L + 2*c) :
    2*(1-c)*(R-g*L) ≥ c*(2*g*L-2-c*L) := by
  have h' := Rat.mul_nonneg cap (show 0 ≤ R - T by grind)
  grind

theorem equality_constant : (1 : Rat) - 1/3 = 2/3 := by grind

end Primorial.Edition.Budget
