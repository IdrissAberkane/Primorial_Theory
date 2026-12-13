import Std

/-! Integer parts of the whole-column argument, with denominators cleared. -/
namespace Primorial.PhaseRigidity

theorem jump_range (x y lo hi : Int) (a : lo ≤ x) (b : x ≤ hi)
    (c : lo ≤ y) (d : y ≤ hi) : -(hi-lo) ≤ x-y ∧ x-y ≤ hi-lo := by omega

theorem full_arc (a b k : Int) :
    (k-a) - (k-b) = b-a := by omega

theorem translate (a t d q : Int) :
    ((a+t)%q+d)%q = (a+d+t)%q := by
  rw [Int.emod_add_emod, show a+t+d = a+d+t by omega]

theorem residual_bound (f g a b x y c l : Int) (hl : 0 ≤ l)
    (h : a+b ≤ c) (u : f-l*a ≤ x) (v : g-l*b ≤ y) :
    f+g ≤ l*c+x+y := by
  have p := Int.mul_le_mul_of_nonneg_left h hl
  rw [Int.mul_add] at p
  omega

theorem split_slack (s t u v a b c l : Int) :
    l*c+u+v-(s+t) = l*(c-(a+b)) + (u-(s-l*a)) + (v-(t-l*b)) := by grind

theorem tight (a b c : Int) (p : 0 ≤ a) (q : 0 ≤ b) (r : 0 ≤ c)
    (z : a+b+c = 0) : a = 0 ∧ b = 0 ∧ c = 0 := by omega

theorem necessary_scale (s score c t a u : Int) (ht : 0 ≤ t)
    (p : s ≤ score) (q : a ≤ c) (r : t*score-a ≤ u) :
    t*s-u ≤ c := by
  have := Int.mul_le_mul_of_nonneg_left p ht
  omega

theorem vertical_obstruction (s v score : Int) (hs : v < s) (hv : score ≤ v) :
    score < s := by omega

def spin (q n : Nat) : Int :=
  if n%q = 0 then 0 else if 2*(n%q) < q then 1 else -1

def score (a b : Nat) : Int :=
  spin 3 (a+1) + spin 5 (b+1) + spin 5 (b+2)

def hit (x a : Nat) : Int := if x = a then 1 else 0

theorem both_signs (a : Fin 3) (b : Fin 5) :
    score a.val b.val ≤ 1 + hit a.val 0 + hit b.val 0 ∧
    -score a.val b.val ≤ 1 + hit a.val 1 + hit b.val 2 := by
  revert a b
  decide

theorem actual : score (39%3) (39%5) = 2 := by decide

theorem mixed :
    11*score 0 0 + 4*score 2 0 = 41 ∧
    13*score 1 2 + 2*score 2 2 = -43 := by decide

theorem integer_gap (s : Int) (p : 15*s ≤ 41) (m : -(15*s) ≤ 43) :
    -2 ≤ s ∧ s ≤ 2 := by omega

#print axioms jump_range
#print axioms full_arc
#print axioms translate
#print axioms residual_bound
#print axioms split_slack
#print axioms tight
#print axioms necessary_scale
#print axioms vertical_obstruction
#print axioms both_signs
#print axioms actual
#print axioms mixed
#print axioms integer_gap

end Primorial.PhaseRigidity
