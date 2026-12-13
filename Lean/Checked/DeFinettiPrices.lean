import Std

/-! Finite calculations for Chapter 23. Prices and weights use rational units.
The integer identities use common denominators. -/
namespace Primorial.DeFinettiPrices

/- CH23.LEM009 -/

/-- The disjoint union ticket minus its two parts has constant payoff.
Coherence for both signs of this portfolio forces additivity. -/
theorem additive (a b c x y : Rat)
    (sell : (x+y-c) - (x-a) - (y-b) ≤ 0)
    (buy : (x-a) + (y-b) - (x+y-c) ≤ 0) : c = a+b := by grind

/-- Anonymous singleton prices exhaust the unit stake. -/
theorem anonymous (prices : List Rat) (p : Rat) (h : ∀ x ∈ prices, x = p)
    (total : prices.sum = 1) : prices.length * p = 1 := by
  rw [← total]
  clear total
  induction prices with
  | nil => simp
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun y hy => h y (by simp [hy]))
    simp only [List.length_cons, List.sum_cons]
    grind

/-- Counts of ordered column tuples with replacement in a binary row. -/
def matchesIn (a b : Nat) : List Bool → Nat
  | [] => 1
  | t :: ts => (if t then a else b) * matchesIn a b ts

theorem word_count (a b : Nat) (w : List Bool) :
    matchesIn a b w = a^(w.count true) * b^(w.count false) := by
  induction w with
  | nil => simp [matchesIn]
  | cons x xs ih =>
    cases x <;> simp [matchesIn, ih, Nat.pow_succ] <;> grind

/-- Posterior prediction by a ratio of weighted counts, before division. -/
theorem posterior (rows : List (Rat × Rat)) (z : Rat) (h : z ≠ 0) :
    ((rows.map (fun r => (r.1 / z) * r.2)).sum) * z =
      (rows.map (fun r => r.1 * r.2)).sum := by
  induction rows with
  | nil => simp
  | cons r rs ih =>
    simp only [List.map_cons, List.sum_cons]
    have cancel : r.1 / z * z = r.1 := Rat.div_mul_cancel h
    grind

def mid (x : Nat) := x*x/100%10000

theorem middle_cycle : mid 6100 = 2100 ∧ mid 2100 = 4100 ∧
    mid 4100 = 8100 ∧ mid 8100 = 6100 := by decide

/- CH23.THM009 -/

/-- Two disjoint odd blocks, each of size at least a fifth of the horizon. -/
theorem odd_blocks (k : Nat) (h : 2 ≤ k) :
    let m := 2*((k-2)/4)+1
    2*m ≤ k ∧ k ≤ 5*m := by
  dsimp
  omega

/-- Signed count of two agreeing majorities minus two disagreeing ones. -/
theorem two_blocks (a b : Int) : a*a - a*b - b*a + b*b = (a-b)^2 := by grind

/-- If b/d is the central mass, its update by (2r+1)/(2r+2)
preserves the squared lower bound 1/(4r). -/
theorem central_step (r b d : Nat) (h : d^2 ≤ 4*r*b^2) :
    ((2*r+2)*d)^2 ≤ 4*(r+1)*((2*r+1)*b)^2 := by
  have bound := Nat.mul_le_mul_left ((2*r+2)^2) h
  have ident : 4*(r+1)*((2*r+1)*b)^2 =
      (2*r+2)^2*(4*r*b^2)+4*(r+1)*b^2 := by grind
  rw [ident, Nat.mul_pow]
  exact Nat.le_trans bound (Nat.le_add_right _ _)

/-- One fair sign advances the second moment by a factor of 1+d². -/
theorem likelihood_pair (a d : Rat) :
    (a*(1+d))^2 + (a*(1-d))^2 = 2*a^2*(1+d^2) := by grind

/-- Remaining squared norm after deleting constant and linear terms. -/
def tailSq (q : Rat) : Nat → Rat
  | 0 => 0
  | n+1 => tailSq q n * (1+q) + n*q^2

theorem likelihood_tail (q : Rat) (n : Nat) :
    tailSq q n = (1+q)^n - 1 - n*q := by
  induction n with
  | zero => simp [tailSq]; grind
  | succ n ih =>
    rw [tailSq, ih, Rat.pow_succ]
    grind

/- CH23.THM010 -/

theorem hellinger_gap (u v x y s : Int) (h : u^2+v^2 = s) (k : x^2+y^2 = s) :
    (u-x)^2+(v-y)^2 = 2*(s-(u*x+v*y)) := by grind

/-- Each new binary coordinate appends one of two square-root products. -/
def affinity (a b : Rat) : Nat → Rat
  | 0 => 1
  | n+1 => a * affinity a b n + b * affinity a b n

theorem affinity_power (a b : Rat) (n : Nat) :
    affinity a b n = (a+b)^n := by
  induction n with
  | zero => simp [affinity]
  | succ n ih => rw [affinity, ih, Rat.pow_succ]; grind

/-- Joint affinity deficit when both experiments disclose the same row. -/
theorem conditioning (rows : List (Rat × Rat)) :
    (rows.map (fun r => r.1 * (1-r.2))).sum =
      (rows.map Prod.fst).sum - (rows.map (fun r => r.1*r.2)).sum := by
  induction rows with
  | nil => simp; grind
  | cons r rs ih =>
    simp only [List.map_cons, List.sum_cons]
    grind

/-- Cauchy deficit for pooling two rows. -/
theorem mixing (a b c d : Int) :
    (a*c+b*d)^2 ≤ (a^2+b^2)*(c^2+d^2) := by
  have id : (a^2+b^2)*(c^2+d^2) - (a*c+b*d)^2 = (a*d-b*c)^2 := by grind
  have nn : 0 ≤ (a*d-b*c)^2 := by
    rw [Int.pow_succ, Int.pow_one]
    rcases Int.le_total 0 (a*d-b*c) with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  omega

/-- Coordinatewise change from square-root distances to probability gaps. -/
theorem rationalize (a b : Int) :
    (a^2-b^2)^2 = (a-b)^2 * (a+b)^2 := by grind

/-- For an affinity a the tensor deficit is small exactly at scale n(1-a). -/
theorem power_gap (a : Rat) (h : 0 ≤ a) (u : a ≤ 1) (n : Nat) :
    n*(1-a)*a^n ≤ 1-a^n ∧ 1-a^n ≤ n*(1-a) := by
  induction n with
  | zero => simp; grind
  | succ n ih =>
    have step := Rat.mul_le_mul_of_nonneg_left u (Rat.pow_nonneg (n := n) h)
    have lo := Rat.mul_le_mul_of_nonneg_right ih.1 h
    have hi := Rat.mul_le_mul_of_nonneg_right ih.2 h
    have hn : (0 : Rat) ≤ n := by grind
    have small := Rat.mul_le_mul_of_nonneg_left u (Rat.mul_nonneg hn (show 0 ≤ 1-a by grind))
    have pos := Rat.mul_nonneg (Rat.mul_nonneg hn (show 0 ≤ 1-a by grind))
      (Rat.pow_nonneg (n := n) h)
    have bound : a^n*a ≤ 1 := by grind
    have extra := Rat.mul_le_mul_of_nonneg_left bound (show 0 ≤ 1-a by grind)
    rw [Rat.pow_succ]
    grind

end Primorial.DeFinettiPrices

#print axioms Primorial.DeFinettiPrices.additive
#print axioms Primorial.DeFinettiPrices.anonymous
#print axioms Primorial.DeFinettiPrices.word_count
#print axioms Primorial.DeFinettiPrices.posterior
#print axioms Primorial.DeFinettiPrices.middle_cycle
#print axioms Primorial.DeFinettiPrices.odd_blocks
#print axioms Primorial.DeFinettiPrices.two_blocks
#print axioms Primorial.DeFinettiPrices.central_step
#print axioms Primorial.DeFinettiPrices.likelihood_pair
#print axioms Primorial.DeFinettiPrices.likelihood_tail
#print axioms Primorial.DeFinettiPrices.hellinger_gap
#print axioms Primorial.DeFinettiPrices.affinity_power
#print axioms Primorial.DeFinettiPrices.conditioning
#print axioms Primorial.DeFinettiPrices.mixing
#print axioms Primorial.DeFinettiPrices.rationalize
#print axioms Primorial.DeFinettiPrices.power_gap
