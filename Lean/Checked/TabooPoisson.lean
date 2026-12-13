import Std

/-! Finite identities in the thinning, Poisson averaging and gap formulas. -/
namespace Primorial.TabooPoisson

theorem single_deletion (m q : Nat) (h : m ≤ q) :
    (q-m)+m = q := by omega

theorem distinct_ticks (i j q k : Nat) (h : i < j) (g : j < i+q)
    (e : j = i+k*q) : False := by
  cases k with
  | zero => simp at e; omega
  | succ k => rw [Nat.succ_mul] at e; omega

theorem mass_deficit (p r m : Int) :
    m*p-m*r = m*(p-r) := by grind

theorem deletion_example :
    2*5 - 2*4 = 2 ∧ 2*(2-1) = 2 := by decide

theorem second_difference (a b c d : Int)
    (ha : 0 ≤ a ∧ a ≤ 1) (hb : 0 ≤ b ∧ b ≤ 1)
    (hc : 0 ≤ c ∧ c ≤ 1) (hd : 0 ≤ d ∧ d ≤ 1) :
    -2 ≤ a-b-c+d ∧ a-b-c+d ≤ 2 := by omega

theorem square_sum (x y : Int) :
    2*(x*x+y*y) - (x+y)*(x+y) = (x-y)*(x-y) := by grind

theorem combine (m n v : Int) :
    v*n + m*v*n = (m+1)*v*n := by grind

theorem translated_counts :
    7170+16920+5940 = 30030 ∧ 16920+2*5940 = 5*5760 := by decide

theorem pair_factor (q : Int) :
    q*(q-2) = (q-1)*(q-1)-1 ∧ q*(q-1) = q*(q-2)+q := by grind

theorem anchoring (k : Nat) :
    k - (if k = 0 then 0 else 1) ≤ k*(k-1) := by
  cases k with
  | zero => decide
  | succ k => rw [Nat.succ_mul]; simp

theorem lost_sites (a b k : Nat) (h : k ≤ b) (g : b ≤ a) :
    a - (b-k) = a-b+k := by omega

theorem count_one (a b : Nat) :
    (a+b = 0) ↔ a = 0 ∧ b = 0 := by omega

theorem empty_difference (v w s : Nat) (h : v = w+s) :
    v-w = s := by omega

theorem two_sides :
    1100+2*1690+1280 = 5760 ∧ 1100+1690 = 2790 := by decide

theorem gap_tail :
    7170 - 4380 = 2790 ∧ 2*1485 + 2790 = 5760 := by decide

end Primorial.TabooPoisson
#print axioms Primorial.TabooPoisson.single_deletion
#print axioms Primorial.TabooPoisson.distinct_ticks
#print axioms Primorial.TabooPoisson.mass_deficit
#print axioms Primorial.TabooPoisson.deletion_example
#print axioms Primorial.TabooPoisson.second_difference
#print axioms Primorial.TabooPoisson.square_sum
#print axioms Primorial.TabooPoisson.combine
#print axioms Primorial.TabooPoisson.translated_counts
#print axioms Primorial.TabooPoisson.pair_factor
#print axioms Primorial.TabooPoisson.anchoring
#print axioms Primorial.TabooPoisson.lost_sites
#print axioms Primorial.TabooPoisson.count_one
#print axioms Primorial.TabooPoisson.empty_difference
#print axioms Primorial.TabooPoisson.two_sides
#print axioms Primorial.TabooPoisson.gap_tail
