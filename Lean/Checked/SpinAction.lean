import Std

/-! Chapter 12. A binomial mode, block displacements, first-contact
    reflection of the suffix, and endpoint and barrier algebra. -/
namespace Primorial.SpinAction

theorem mode_gap (m i j : Int) :
    j*(m-i)-(m-j)*(i+1) = m*(j-i-1)+j := by grind

theorem mode_before (m i j : Int) (hm : 0 ≤ m) (hi : 0 ≤ i) (h : i < j) :
    (m-j)*(i+1) < j*(m-i) := by
  have hh := Int.mul_nonneg hm (show 0 ≤ j-i-1 by omega)
  have he := mode_gap m i j
  omega

theorem mode_after (m i j : Int) (hm : 0 ≤ m) (hj : j < m) (h : j ≤ i) :
    j*(m-i) < (m-j)*(i+1) := by
  have hh := Int.mul_nonneg hm (show 0 ≤ i-j by omega)
  have he : (m-j)*(i+1)-j*(m-i) = m*(i-j)+(m-j) := by grind
  omega

theorem mode_total (l : List Nat) (peak : Nat) (h : ∀ a ∈ l, a ≤ peak) :
    l.sum ≤ l.length*peak := by
  induction l with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have hxs := ih (fun b hb => h b (by simp [hb]))
    rw [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

theorem block_deviation (a b x y : Rat) :
    (a+b)*(a*x^2+b*y^2)-(a*x+b*y)^2 = a*b*(x-y)^2 := by grind

theorem successive_cost (a b c : Rat) : (a-b)+(b-c)=a-c := by grind

theorem bridge_split (j m t u : Int) :
    (2*j-m)+(2*t-u)=2*(j+t)-(m+u) := by omega

def step (b : Bool) : Int := if b then 1 else -1

def height : List Bool → Int
  | [] => 0
  | b::w => step b + height w

def hit (h : Int) : List Bool → Prop
  | [] => h = 0
  | b::w => h = 0 ∨ hit (h-step b) w

def reflect (h : Int) : List Bool → List Bool
  | [] => []
  | b::w => if h = 0 then (b::w).map (!·) else b::reflect (h-step b) w

theorem turn (w : List Bool) : height (w.map (!·)) = -height w := by
  induction w with
  | nil => simp [height]
  | cons b w ih => cases b <;> simp [height, step, ih] <;> omega

theorem at_barrier (w : List Bool) : reflect 0 w = w.map (!·) := by
  cases w <;> simp [reflect]

theorem same_length (h : Int) (w : List Bool) :
    (reflect h w).length = w.length := by
  induction w generalizing h with
  | nil => simp [reflect]
  | cons b w ih =>
    by_cases hz : h = 0
    · simp [hz, at_barrier]
    · simp [reflect, hz, ih]

theorem twice (h : Int) (w : List Bool) :
    reflect h (reflect h w) = w := by
  induction w generalizing h with
  | nil => simp [reflect]
  | cons b w ih =>
    by_cases hz : h = 0
    · simp [hz, at_barrier, List.map_map, Function.comp_def]
    · simp [reflect, hz, ih]

theorem crossing (h : Int) (w : List Bool) (hp : 0 ≤ h) (hd : h ≤ height w) :
    hit h w := by
  induction w generalizing h with
  | nil => simp [height] at hd; simp [hit]; omega
  | cons b w ih =>
    rw [hit]
    by_cases hz : h = 0
    · exact Or.inl hz
    · right
      have hb : step b ≤ 1 := by cases b <;> decide
      rw [height] at hd
      exact ih _ (by omega) (by omega)

theorem preserve_hit (h : Int) (w : List Bool) (hw : hit h w) :
    hit h (reflect h w) := by
  induction w generalizing h with
  | nil => exact hw
  | cons b w ih =>
    rw [hit] at hw
    by_cases hz : h = 0
    · simp [hz, at_barrier, hit]
    · simp only [reflect, hz, ite_false, hit]
      exact Or.inr (ih _ (hw.resolve_left hz))

theorem reflected_height (h : Int) (w : List Bool) (hw : hit h w) :
    height (reflect h w) = 2*h-height w := by
  induction w generalizing h with
  | nil => simp [hit] at hw; simp [reflect, height, hw]
  | cons b w ih =>
    rw [hit] at hw
    by_cases hz : h = 0
    · rw [hz, at_barrier, turn]; omega
    · have htail := ih _ (hw.resolve_left hz)
      simp only [reflect, hz, ite_false, height]
      omega

theorem reflect_bridge (m : Nat) (h d : Int) (hh : 0 ≤ h) (hd : d ≤ h)
    (w : List Bool) :
    (w.length = m ∧ height w = d ∧ hit h w) ↔
      ((reflect h w).length = m ∧ height (reflect h w) = 2*h-d) := by
  rw [same_length]
  constructor
  · rintro ⟨hl, he, hitw⟩
    exact ⟨hl, by rw [reflected_height _ _ hitw, he]⟩
  · rintro ⟨hl, he⟩
    have hc := crossing h (reflect h w) hh (by omega)
    have h1 := preserve_hit _ _ hc
    have h2 := reflected_height _ _ hc
    rw [twice] at h1 h2
    exact ⟨hl, by omega, h1⟩

theorem reflected_gap (h d : Int) :
    (2*h-d)^2-d^2 = 4*h*(h-d) := by grind

theorem step_gap (r : Int) : (r+2)^2-r^2 = 4*(r+1) := by grind

theorem dyadic_refine (a b : Rat) :
    (a^2+b^2)/2-((a+b)/2)^2 = ((a-b)/2)^2 := by grind

theorem tent_endpoint (rho b t : Rat) (h : (2*rho-b)*t = rho) :
    rho-(2*rho-b)*(1-t) = b := by grind

theorem tent_pinned (rho b : Rat) (h : b < rho) (hd : 0 ≤ rho) :
    0 < 2*rho-b := by grind

end Primorial.SpinAction
#print axioms Primorial.SpinAction.mode_gap
#print axioms Primorial.SpinAction.mode_before
#print axioms Primorial.SpinAction.mode_after
#print axioms Primorial.SpinAction.mode_total
#print axioms Primorial.SpinAction.block_deviation
#print axioms Primorial.SpinAction.successive_cost
#print axioms Primorial.SpinAction.bridge_split
#print axioms Primorial.SpinAction.turn
#print axioms Primorial.SpinAction.at_barrier
#print axioms Primorial.SpinAction.same_length
#print axioms Primorial.SpinAction.twice
#print axioms Primorial.SpinAction.crossing
#print axioms Primorial.SpinAction.preserve_hit
#print axioms Primorial.SpinAction.reflected_height
#print axioms Primorial.SpinAction.reflect_bridge
#print axioms Primorial.SpinAction.reflected_gap
#print axioms Primorial.SpinAction.step_gap
#print axioms Primorial.SpinAction.dyadic_refine
#print axioms Primorial.SpinAction.tent_endpoint
#print axioms Primorial.SpinAction.tent_pinned
