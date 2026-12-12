import Std

/-! Chapter 11. Finite algebra of the phase-averaged multiplier ensemble.
    Rational activities stand for the scalar identities after clearing denominators. -/
namespace Primorial.PhaseEnsemble

def partition (r : Rat) : Nat → Rat
  | 0 => 1
  | n+1 => 1 + r * partition r n

theorem finite_balance (r : Rat) (n : Nat) :
    (1-r) * partition r n = 1 - r^(n+1) := by
  induction n with
  | zero => simp [partition]
  | succ n ih =>
    rw [partition, Rat.pow_succ r (n+1)]
    grind

theorem stop_law (a b v : Rat) :
    (1-a-b-v) + a + b + v = 1 := by grind

theorem two_orders (x v : Rat) :
    (1-x) - v = (1-v) - x := by grind

theorem mean_response (a b v A B V d : Rat) (ha : A*d=a) (hb : B*d=b)
    (hv : V*d=v) (hd : d=1-a-b-v) :
    (1+A+B+V)*d=1 := by grind

theorem dual_factor (x v d : Rat) (h : d = 1-x-v) :
    d * (1-v) = (1-v)^2 - x*(1-v) := by grind

theorem iso_v_birth (x v : Rat) (n : Nat) :
    x * v^(n+1) = x * v^n * v := by rw [Rat.pow_succ, Rat.mul_assoc]

theorem inverse_entry (diagonal a N : Rat) :
    (1+N)*(diagonal+a) - (a+a*N) = (1+N)*diagonal := by
  grind

theorem hessian_entry (δ a b d : Rat) :
    (δ*a*d + a*b) - a*b = δ*a*d := by grind

theorem iso_x (k : Nat) (r : Rat) :
    ((k:Rat)+1) * r - (k:Rat)*r = r := by grind

theorem geometric_split (z : Rat) :
    1-z^2 = (1-z)*(1+z) := by grind

theorem double_power (z : Rat) (i : Nat) : z^(2*i) = (z^2)^i := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [Nat.mul_succ, Rat.pow_succ z (2*i+1), Rat.pow_succ z (2*i), ih,
        Rat.pow_succ (z^2) i]
    grind

theorem geometric_digit (z : Rat) (i : Nat) :
    (1-z) * z^(2*i) + (1-z) * z^(2*i+1) = (1-z^2)*(z^2)^i := by
  rw [Rat.pow_succ z (2*i), double_power]
  grind

theorem gear_mean (a b c d : Rat) (h : a+b+c = 3*d) :
    (a+b+c) / 3 = d := by
  rw [h, Rat.mul_comm, Rat.mul_div_cancel (by decide : (3:Rat) ≠ 0)]

theorem refine_ratio (r a b c d : Rat) (h : a+b+c = 3*d) :
    r*a+r*b+r*c = 3*(r*d) := by grind

theorem entropy_balance (s h l lw capacity : Rat) (h₁ : h = l+capacity-s*lw) :
    s*lw - l = capacity-h := by grind

theorem mean_cost (a z : Rat) (h : a*(1-z)=z) :
    (1+a) * (1-z) = 1 := by grind

theorem fourth_split (n : Nat) :
    3*(n+1)*n = 3*n*(n-1)+6*n := by
  cases n with
  | zero => decide
  | succ n => simp only [Nat.succ_sub_one]; grind

theorem fourth_power (x y : Int) :
    (x+y)^4 = x^4+4*x^3*y+6*x^2*y^2+4*x*y^3+y^4 := by grind

end Primorial.PhaseEnsemble
#print axioms Primorial.PhaseEnsemble.finite_balance
#print axioms Primorial.PhaseEnsemble.stop_law
#print axioms Primorial.PhaseEnsemble.two_orders
#print axioms Primorial.PhaseEnsemble.mean_response
#print axioms Primorial.PhaseEnsemble.dual_factor
#print axioms Primorial.PhaseEnsemble.iso_v_birth
#print axioms Primorial.PhaseEnsemble.inverse_entry
#print axioms Primorial.PhaseEnsemble.hessian_entry
#print axioms Primorial.PhaseEnsemble.iso_x
#print axioms Primorial.PhaseEnsemble.geometric_split
#print axioms Primorial.PhaseEnsemble.double_power
#print axioms Primorial.PhaseEnsemble.geometric_digit
#print axioms Primorial.PhaseEnsemble.gear_mean
#print axioms Primorial.PhaseEnsemble.refine_ratio
#print axioms Primorial.PhaseEnsemble.entropy_balance
#print axioms Primorial.PhaseEnsemble.mean_cost
#print axioms Primorial.PhaseEnsemble.fourth_split
#print axioms Primorial.PhaseEnsemble.fourth_power
