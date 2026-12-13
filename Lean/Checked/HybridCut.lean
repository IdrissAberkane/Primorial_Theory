import Std

/-! Run potentials, split cell balances, directed cuts, signed rounding. -/
namespace Primorial.HybridCut

def mag (a : Int) := if a < 0 then -a else a

theorem strip (p q A : Int) (hp : 0 ≤ p ∧ p ≤ A) (hq : 0 ≤ q ∧ q ≤ A) :
    mag (q - p) ≤ A := by unfold mag; split <;> omega

theorem shift (p lo hi A : Int) (hp : lo ≤ p ∧ p ≤ hi) (h : hi - lo ≤ A) :
    0 ≤ p-lo ∧ p-lo ≤ A := by omega

theorem link (x y d : Int) (a : 0 ≤ x ∧ x ≤ d) (b : 0 ≤ y ∧ y ≤ d) :
    -d ≤ x-y ∧ x-y ≤ d := by omega

theorem split_cell (p q a b x y : Int) (hn : p + y = q + x)
    (hj : a + x = b + y) : p - q = x - y ∧ b - a = x - y := by omega

theorem realise (f d : Int) (h : -d ≤ f ∧ f ≤ d) :
    max f 0 - max (-f) 0 = f ∧ max f 0 ≤ d ∧ max (-f) 0 ≤ d := by omega

def bit (a : Bool) : Int := if a then 1 else 0

theorem crossing (u v : Bool) :
    mag (1 - bit u - bit v) = bit (u == v) := by
  cases u <;> cases v <;> decide

theorem correction (u v : Bool) (x : Int) :
    bit u * x + bit v * x + (1 - bit u - bit v)*x = x := by grind

theorem incidence (x : Int) (u v : Bool) :
    bit u*x - bit v*x = bit (u && !v)*x - bit (v && !u)*x := by
  cases u <;> cases v <;> simp [bit]

theorem cut_slack (c outflow inflow : Int) (h : outflow ≤ c) (k : 0 ≤ inflow) :
    outflow-inflow = c ↔ outflow = c ∧ inflow = 0 := by omega

theorem rounding (w x y : Int) (R : Int → Int) (ht : ∀ a, R (w+a) = w + R a) :
    w - R x - (-R (-y)) = R (w-y) - R x := by
  have h : R (w-y) = w + R (-y) := by rw [Int.sub_eq_add_neg, ht]
  omega

theorem adjacent (x y : Int) (R : Int → Int) (h : x ≤ y) (m : R x ≤ R y) :
    mag (R y - R x) - mag (y-x) = (R y-y) - (R x-x) := by
  unfold mag; split <;> split <;> omega

theorem extend (a b p q : Int) (h : a+b ≤ p+q) : a - p ≤ q - b := by omega

theorem gap (x y z : Int) (h : mag (x+y+z) ≤ 1) (k : mag y ≤ 0) :
    mag (x+z) ≤ 1 := by
  unfold mag at *; grind

theorem elbow (K A b : Int) (h : A + 1 < K) (j : 0 ≤ b) :
    A + 1 < K + b := by omega

theorem sample : (0 : Int) + 1 + 0 + 1 - 1 + 0 + 1 = 2 := by decide

end Primorial.HybridCut

#print axioms Primorial.HybridCut.strip
#print axioms Primorial.HybridCut.shift
#print axioms Primorial.HybridCut.link
#print axioms Primorial.HybridCut.split_cell
#print axioms Primorial.HybridCut.realise
#print axioms Primorial.HybridCut.crossing
#print axioms Primorial.HybridCut.correction
#print axioms Primorial.HybridCut.incidence
#print axioms Primorial.HybridCut.cut_slack
#print axioms Primorial.HybridCut.rounding
#print axioms Primorial.HybridCut.adjacent
#print axioms Primorial.HybridCut.extend
#print axioms Primorial.HybridCut.gap
#print axioms Primorial.HybridCut.elbow
#print axioms Primorial.HybridCut.sample
