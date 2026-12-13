import Std

/-! Arithmetic components of the legal carrier record and expenditure frontier. -/
namespace Primorial.MasterLegal

theorem affine_join (d e m n x : Int) :
    n*(m*x-d)-e = n*m*x-(n*d+e) := by grind

theorem class_shift (x b d a t q m : Int) (h : m*x-b = d*a) :
    m*(x+d*q*t)-b = d*(a+m*q*t) := by grind

theorem completion_cost (x j : Nat) :
    x^j + x^(j+1) = x^j*(1+x) := by rw [Nat.pow_succ, Nat.mul_add, Nat.mul_one]

theorem uniform_lifts (R k r : Nat) (h : k+r ≤ R) :
    3^R = (3:Nat)^(k+r) * 3^(R-(k+r)) := by
  rw [← Nat.pow_add, Nat.add_sub_of_le h]

theorem equalize (k r : Nat) :
    (3:Nat)^(k+r) = 3^k * 3^r := by rw [Nat.pow_add]

theorem hard_tail (full feasible retained : Int) :
    full-retained = full-feasible+(feasible-retained) := by omega

theorem contrast (a b m n L U : Nat) (ha : m*L ≤ a) (hb : b ≤ n*U) :
    m*L*(a+b) ≤ a*(m*L+n*U) := by
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm (m*L) a]
  exact Nat.add_le_add_left (Nat.mul_le_mul ha hb) _

theorem cheap_first (p q w z : Int) (h : p ≤ q) (e : 0 ≤ z) :
    p*(w+z) + q*(w-z) ≤ p*w+q*w := by
  have t := Int.mul_le_mul_of_nonneg_right h e
  rw [Int.mul_add, Int.mul_sub]
  omega

theorem surplus (m t c : Int) :
    c*m = c*t + c*(m-t) := by grind

theorem marginal_price (cost price volume : Int) :
    price*volume-cost*volume = (price-cost)*volume := by grind

theorem example_budget : 4+2*2=8 ∧ 1+4+2+9=16 ∧ 4+6*2=16 := by decide

theorem hit_clock (d n h : Nat) (hn : n < d) (hh : d ≤ h) :
    n < h ∧ n % d = n := by exact ⟨by omega, Nat.mod_eq_of_lt hn⟩

theorem split_clock (Q d n : Nat) :
    4*n*(Q*d) = n*(Q*(3*d))+n*(Q*d) := by grind

theorem stage_bits (M s overshoot : Nat) (h : overshoot ≤ s) :
    M ≤ M+overshoot ∧ M+overshoot ≤ M+s := by omega

end Primorial.MasterLegal

#print axioms Primorial.MasterLegal.affine_join
#print axioms Primorial.MasterLegal.class_shift
#print axioms Primorial.MasterLegal.completion_cost
#print axioms Primorial.MasterLegal.uniform_lifts
#print axioms Primorial.MasterLegal.equalize
#print axioms Primorial.MasterLegal.hard_tail
#print axioms Primorial.MasterLegal.contrast
#print axioms Primorial.MasterLegal.cheap_first
#print axioms Primorial.MasterLegal.surplus
#print axioms Primorial.MasterLegal.marginal_price
#print axioms Primorial.MasterLegal.example_budget
#print axioms Primorial.MasterLegal.hit_clock
#print axioms Primorial.MasterLegal.split_clock
#print axioms Primorial.MasterLegal.stage_bits
