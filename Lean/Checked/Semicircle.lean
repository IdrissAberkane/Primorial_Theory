import Std

/-! CH04.PROP005. Tick positions of legal pure runs and closed clockwise arcs. -/

namespace Primorial.Semicircle

def orbit : Nat → Nat
  | 0 => 1
  | n+1 => 4 * orbit n + 1

/-- b = 2 for A and b = 4 for C. The last tick must end the pure run. -/
def visit (b q x : Nat) : List Nat → Bool
  | [] => false
  | p :: rest =>
    let y := (b*x-1)/3
    p < q && x % q == orbit p % q &&
      (if rest.isEmpty then 3*y+1 != b*x else 3*y+1 == b*x && visit b q y rest)

set_option maxRecDepth 8192 in
theorem a_ticks : visit 2 243 (orbit 121) [121,202,175,157,91,53] := by
  decide

theorem c_ticks : visit 4 27 (orbit 27) [0,9,21,25] := by
  decide

/-- Tick p lies at clockwise distance at most d from the start s, on a q-wheel. -/
def onArc (q s d p : Nat) : Prop :=
  s < q ∧ p < q ∧ ((s ≤ p ∧ p ≤ s+d) ∨ (p < s ∧ p+q ≤ s+d))

theorem three_gaps (q s d a b c : Nat)
    (ha : onArc q s d a) (hb : onArc q s d b) (hc : onArc q s d c) :
    q+a ≤ d+b ∨ q+b ≤ d+c ∨ c ≤ d+a := by
  unfold onArc at *
  omega

theorem a_span (s d : Nat) :
    (∀ p ∈ [202,175,157,91,53], onArc 243 s d p) → 149 ≤ d := by
  intro h
  have h₁ := h 53 (by decide)
  have h₂ := h 91 (by decide)
  have h₃ := h 175 (by decide)
  have h₄ := h 202 (by decide)
  unfold onArc at *
  omega

theorem c_span (s d : Nat) :
    (∀ p ∈ [9,21,25], onArc 27 s d p) → 15 ≤ d := by
  intro h
  have := three_gaps 27 s d 9 21 25 (h 9 (by decide)) (h 21 (by decide))
    (h 25 (by decide))
  omega

theorem optimal_arcs :
    (∀ p ∈ [121,202,175,157,91,53], onArc 243 53 149 p) ∧
    (∀ p ∈ [0,9,21,25], onArc 27 21 15 p) := by
  simp [onArc]

end Primorial.Semicircle

#print axioms Primorial.Semicircle.a_ticks
#print axioms Primorial.Semicircle.c_ticks
#print axioms Primorial.Semicircle.three_gaps
#print axioms Primorial.Semicircle.a_span
#print axioms Primorial.Semicircle.c_span
#print axioms Primorial.Semicircle.optimal_arcs
