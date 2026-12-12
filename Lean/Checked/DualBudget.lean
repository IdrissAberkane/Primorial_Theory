import Std

/-!
CH05 · Algebra for the reciprocal phase and the derivative budget.

The stationary substitution is checked after clearing denominators.
For the size estimates, all inputs are integer-scaled exponents. A common
denominator gives the same inequalities for arbitrary rational powers.
The derivative tests and Fourier approximation are in the manuscript.
-/

namespace Primorial.DualBudget

section Saddle

open Lean.Grind
variable {A : Type} [CommRing A]

/-- At x₀ = a, the stationary phase has an exact quadratic coordinate. -/
theorem square_phase (c ν a x : A) (ha : c = ν*a^2) :
    c + ν*x^2 = 2*ν*a*x + ν*(x-a)^2 := by grind

/-- Derivative at the endpoint in factored form. -/
theorem endpoint_gap (c ν a x : A) (ha : c = ν*a^2) :
    ν*x^2 - c = ν*(x-a)*(x+a) := by grind

/-- Put z = √x and b = √a. The factor z-b cancels at the saddle. -/
theorem amplitude (z b : A) :
    2*z^3 - b*(z^2+b^2) = (z-b)*(2*z^2+b*z+b^2) := by grind

/-- Cross multiplication for the smooth quotient (w-b)/u, including z=b. -/
theorem saddle_quotient (z b u w : A)
    (hu : z*u = z^2-b^2) (hw : (z^2+b^2)*w = 2*z^3) :
    (w-b)*(z^2+b^2)*(z+b) = u*z*(2*z^2+b*z+b^2) := by
  have ha := amplitude z b
  grind

/-- The quotient is unchanged when both square roots scale together. -/
theorem same_scale (z b c : A) :
    (c*z)*(2*(c*z)^2+(c*b)*(c*z)+(c*b)^2) =
      c^3*(z*(2*z^2+b*z+b^2)) ∧
    ((c*z)^2+(c*b)^2)*(c*z+c*b) =
      c^3*((z^2+b^2)*(z+b)) := by grind

/-- Scaling c = M² W and ν = W makes c / ν⁹ = M² / W⁸.
    This is the scale of the square of the fifth derivative. -/
theorem fifth_scale (M W : A) :
    (M^2*W)*W^8 = M^2*W^9 := by grind

end Saddle

/-- For d → d+1, the shift exponent is 1/(2^d-1).
    The square root doubles the new denominator. -/
theorem derivative_step (d : Nat) (hd : 2 ≤ d) :
    2^(d+1)-2 = 2*(2^d-1) ∧
    2^d-1 = (2^d-2)+1 ∧ 2^(d+1-2) = 2*2^(d-2) := by
  have hp : 1 ≤ 2^d := Nat.two_pow_pos d
  refine ⟨?_, ?_, ?_⟩
  · rw [Nat.pow_succ]
    omega
  · have hh : 4 ≤ 2^d := Nat.pow_le_pow_right (by decide : 0 < 2) hd
    omega
  · rw [show d+1-2 = d-2+1 by omega, Nat.pow_succ, Nat.mul_comm]

/-- The normalized fifth derivative terms are λ^(1/30), W^(-1/8) λ^(-1/30). -/
theorem derivative_five :
    (2:Nat)^5-2=30 ∧ (2:Nat)^(5-2)=8 ∧ (2:Nat)^4-1=15 := by decide

/-- Multiply by √(MW), use λ=M/W^4, clear denominators 30 and 120. -/
theorem dual_exponents (m w : Int) :
    15*(m+w)+(m-4*w) = 16*m+11*w ∧
    60*(m+w)-15*w-4*(m-4*w) = 56*m+61*w := by omega

/-
Exponent convention with a common multiplier.
 X ↦ 82z, Y/X ↦ r, K/√Y ↦ t, U ↦ u, M ↦ m, K ↦ k,
 P = min(K,U√Y/K) ↦ p, W ↦ w, frequency h ↦ j.
The target X^(2−2δ) has exponent 150z for δ=7/82.
-/

/-- The short axis K is at least U. The cell width parameter lies between them. -/
theorem cell_range (z r t u k : Int) (hz : 0 ≤ z)
    (hr : -7*z ≤ r) (ht : t ≤ 0) (hu : u = 14*z+r) (hk : u ≤ k) :
    0 ≤ 7*z ∧ 7*z ≤ u ∧ u ≤ min k (u-t) ∧ min k (u-t) ≤ k := by omega

/-- The frequency in the dual sum is bounded by nP/Y² up to constants. -/
theorem dual_range (z r t u k p w : Int) (hu : u = 14*z+r)
    (hp : p = min k (u-t)) (hw : w ≤ 2*(82*z)+p-2*(82*z+r)) :
    w ≤ 14*z-r-t := by omega

/-- Type I, including the term Y/√F, with F=hn/Y. Both exponents are doubled. -/
theorem short_divisor (z r j u : Int)
    (hj : 0 ≤ j) (hh : j ≤ 7*z) (hu : u = 14*z+r) :
    4*u+(82*z+j-r) ≤ 145*z+3*r ∧
    2*(82*z+r)-(82*z+j-r) ≤ 82*z+3*r := by omega

/-- The two alternatives in P contribute the two diagonal terms. -/
theorem diagonal (z r t u k : Int) (hu : u = 14*z+r) :
    2*(82*z+r)-min k (u-t) =
    150*z+max (r+u-k) (r+t) := by omega

/-- The first term over X^(2−2δ) gains the factor (Y/X)^(7/5)(K/√Y)^(1/10). -/
theorem first_budget (z r t m w : Int)
    (hm : 2*m = 82*z+r-2*t) (hw : w ≤ 14*z-r-t) :
    60*(82*z+r)-14*m+11*w ≤ 30*(150*z)+42*r+3*t := by omega

/-- The second term has additional saving X^(−3/328). -/
theorem second_budget (z r t m w : Int)
    (hm : 2*m = 82*z+r-2*t) (hw : w ≤ 14*z-r-t) :
    240*(82*z+r)-64*m+61*w ≤ 120*(150*z)-90*z+147*r+3*t := by omega

/-- All four terms have nonpositive excess exponent, with explicit margins. -/
theorem budget (z r t m w u k : Int)
    (hr : r ≤ 0) (ht : t ≤ 0) (hk : u ≤ k)
    (hu : u = 14*z+r) (hm : 2*m = 82*z+r-2*t) (hw : w ≤ 14*z-r-t) :
    2*(82*z+r)-min k (u-t) ≤ 150*z ∧
    60*(82*z+r)-14*m+11*w ≤ 30*(150*z) ∧
    240*(82*z+r)-64*m+61*w ≤ 120*(150*z)-90*z := by
  have hd := diagonal z r t u k hu
  have hf := first_budget z r t m w hm hw
  have hs := second_budget z r t m w hm hw
  omega

/-- Among single dual derivative orders, the leading term permits at most
    (2^(d-1)-2)/(6*2^d-4*d-8). The upper bound is attained for d=5 only. -/
theorem order_line (d : Nat) :
    28*d ≤ 2^d+108 ∧ (28*d = 2^d+108 ↔ d=5) := by
  by_cases h : d ≤ 5
  · have hc : d=0 ∨ d=1 ∨ d=2 ∨ d=3 ∨ d=4 ∨ d=5 := by omega
    rcases hc with h0|h1|h2|h3|h4|h5 <;> subst d <;> decide
  · have step (i : Nat) : 28*(6+i) < 2^(6+i)+108 := by
      induction i with
      | zero => decide
      | succ i ih =>
        rw [← Nat.add_assoc, Nat.pow_succ]
        omega
    have hh := step (d-6)
    rw [show 6+(d-6)=d by omega] at hh
    omega

theorem single_order_peak (d : Nat) (hd : 2 ≤ d) :
    let a : Int := (2^d : Nat)
    let e : Int := d
    0 < 6*a-4*e-8 ∧
    41*(a-4) ≤ 7*(6*a-4*e-8) ∧
    (41*(a-4) = 7*(6*a-4*e-8) ↔ d=5) := by
  have hline := order_line d
  have hm : 4 ≤ 2^d := Nat.pow_le_pow_right (by decide : 0 < 2) hd
  dsimp only
  omega

/-- 7/164 − 1/24 = 1/984. The analytic logarithmic absorption is separate. -/
theorem clean_rate_gap :
    (7*24-164:Nat)*984 = 164*24 ∧ 164 < (7:Nat)*24 := by decide

end Primorial.DualBudget

#print axioms Primorial.DualBudget.square_phase
#print axioms Primorial.DualBudget.endpoint_gap
#print axioms Primorial.DualBudget.amplitude
#print axioms Primorial.DualBudget.saddle_quotient
#print axioms Primorial.DualBudget.same_scale
#print axioms Primorial.DualBudget.fifth_scale
#print axioms Primorial.DualBudget.derivative_step
#print axioms Primorial.DualBudget.derivative_five
#print axioms Primorial.DualBudget.dual_exponents
#print axioms Primorial.DualBudget.cell_range
#print axioms Primorial.DualBudget.dual_range
#print axioms Primorial.DualBudget.short_divisor
#print axioms Primorial.DualBudget.diagonal
#print axioms Primorial.DualBudget.first_budget
#print axioms Primorial.DualBudget.second_budget
#print axioms Primorial.DualBudget.budget
#print axioms Primorial.DualBudget.order_line
#print axioms Primorial.DualBudget.single_order_peak
#print axioms Primorial.DualBudget.clean_rate_gap
