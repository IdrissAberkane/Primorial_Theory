import Std

/-! Chapter 11. Exact state constraints, response sums and exchange algebra.
    The differentiations, logarithms and limits are in the manuscript. -/
namespace Primorial.HeightExchange

theorem feasible (m v c r : Nat) (h : r = 2*v+c) :
    m ≤ v ↔ 2*m+c ≤ r := by omega

theorem class_step (v c u d : Nat) :
    2*v+c = 2*u+d ↔ (c : Int) - d = 2*((u : Int) - v) := by omega

theorem fixed_cost (v c r β γ : Int) (h : 2*v+c = r) :
    β*v+γ*c = γ*r+(β-2*γ)*v := by
  rw [← h]
  grind

theorem gauge_pair (v c r β γ t : Int) (h : 2*v+c = r) :
    (β+2*t)*v + (γ+t)*c = β*v + γ*c + t*r := by
  rw [← h]
  grind

theorem example_pair :
    (4*7-1)/3 = (9 : Nat) ∧ (4*(4*9+1)-1)/3 = (49 : Nat) ∧
    (2*(4*7+1)-1)/3 = (19 : Nat) ∧ (2*(4*19+1)-1)/3 = (51 : Nat) := by
  decide

theorem wait_slots (j T δ : Nat) (h : δ ≤ T) :
    δ + 3*j ≤ T ↔ j < (T-δ)/3 + 1 := by omega

theorem shift (δ j : Nat) : 4^(δ + 3*j) = (4:Nat)^δ * 64^j := by
  rw [Nat.pow_add, Nat.pow_mul]

theorem physical (z b : Int) (t u : Nat) :
    b * 4^(t + u) * z - b*4^u =
        4^u * (b*(4^t*z - 1)) := by
  rw [Int.pow_add]
  grind

def total (xs : List α) (f : α → Int) : Int := (xs.map f).sum

theorem cons_total (i : α) (is : List α) (p : α → Int) :
    total (i :: is) p = p i + total is p := by simp [total]

theorem total_add (is : List α) (p q : α → Int) :
    total is (fun i => p i + q i) = total is p + total is q := by
  induction is with
  | nil => rfl
  | cons i is ih =>
    rw [cons_total, cons_total, cons_total, ih]
    omega

theorem total_mul (is : List α) (p : α → Int) (a : Int) :
    total is (fun i => a * p i) = a * total is p := by
  induction is with
  | nil => simp [total]
  | cons i is ih => rw [cons_total, cons_total, ih, Int.mul_add]

theorem totals (is : List α) (p q : α → Int)
    (h : ∀ i ∈ is, p i ≤ q i) : total is p ≤ total is q := by
  induction is with
  | nil => exact Int.le_refl _
  | cons i is ih =>
    rw [cons_total, cons_total]
    exact Int.add_le_add (h i (by simp)) (ih (fun j hj => h j (by simp [hj])))

theorem weighted_order (is : List α) (p q d : α → Int)
    (h : ∀ i ∈ is, ∀ j ∈ is, (p i*q j-p j*q i)*(d i-d j) ≥ 0) :
    total is p * total is (fun i => q i*d i) ≤
      total is q * total is (fun i => p i*d i) := by
  have hh : total is (fun i => p i * total is (fun j => q j*d j)
                        + (q i*d i) * total is p)
      ≤ total is (fun i => (p i*d i) * total is q
                        + q i * total is (fun j => p j*d j)) := by
    refine totals is _ _ ?_
    intro i hi
    simp only [← total_mul, ← total_add]
    refine totals is _ _ ?_
    intro j hj
    have := h i hi j hj
    grind
  have right (g : α → Int) (a : Int) :
      total is (fun i => g i * a) = total is g * a := by
    simp only [Int.mul_comm _ a, total_mul]
  simp only [total_add, right] at hh
  grind

theorem one_extra (x u y v z : Int) (h : 0 ≤ y) (hz : z ≤ u)
    (hh : 64*y*u ≤ x*v) :
    32*y*(u+z) ≤ x*v := by
  have := Int.mul_le_mul_of_nonneg_left hz h
  grind

theorem centered (q N L t a g G : Int) (h : N = q*L+t) :
    q*(L+a+g)-(N+G) = q*(a+g)-t-G := by grind


def tailScale : Nat → Nat
 | 0 => 0
 | n+1 => 64 * tailScale n + 1

theorem finite_tail (n : Nat) :
    63*tailScale n + 1 = 64^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [tailScale, Nat.pow_succ]
    omega

theorem first_error (H N R : Int) :
    H*(N+H-1+R) - H*(N+H) = H*(R-1) := by grind

theorem variance_pair (u v : Int) :
    (u+v)*u-u*u = u*v := by grind

end Primorial.HeightExchange
#print axioms Primorial.HeightExchange.feasible
#print axioms Primorial.HeightExchange.class_step
#print axioms Primorial.HeightExchange.fixed_cost
#print axioms Primorial.HeightExchange.gauge_pair
#print axioms Primorial.HeightExchange.example_pair
#print axioms Primorial.HeightExchange.wait_slots
#print axioms Primorial.HeightExchange.shift
#print axioms Primorial.HeightExchange.physical
#print axioms Primorial.HeightExchange.cons_total
#print axioms Primorial.HeightExchange.total_add
#print axioms Primorial.HeightExchange.total_mul
#print axioms Primorial.HeightExchange.totals
#print axioms Primorial.HeightExchange.weighted_order
#print axioms Primorial.HeightExchange.one_extra
#print axioms Primorial.HeightExchange.centered
#print axioms Primorial.HeightExchange.finite_tail
#print axioms Primorial.HeightExchange.first_error
#print axioms Primorial.HeightExchange.variance_pair
