import Std

/-! Exact arithmetic fragments for the tariff chapter.
The statements concern one balanced split, local costs after counting, and
two finite numerical certificates. They assume the CRT and counting inputs.
They do not certify analytic estimates, prime distribution, or asymptotics. -/
namespace Primorial.Edition.Tariffs

/-- Left and right excesses relative to the parent density sum to zero. -/
theorem siblingBalance (l r s t d : Rat) (h : s + t = (l+r)*d) :
    (s - l*d) + (t - r*d) = 0 := by grind

/-- The signed contribution of a single node to an interval sum. -/
theorem splitContribution (l r s t d a b : Rat) (h : s+t = (l+r)*d) :
    a*s + b*t - (a*l+b*r)*d = (a-b)*(s-l*d) := by
  have aux := congrArg (fun z : Rat => b * z) h
  grind

/-- A list of signed node contributions along the two paths.
    Each term is bounded below by the negative maximum contrast. -/
theorem pathBound (B : Rat) (steps : List Rat)
    (node : ∀ c ∈ steps, -B ≤ c) :
    -(steps.length : Rat)*B ≤ steps.sum := by
  induction steps with
  | nil => simp
  | cons x xs ih =>
    have hx := node x (by simp)
    have ht := ih (fun c h => node c (by simp [h]))
    simp only [List.length_cons, List.sum_cons]
    grind

/-- The measured contrasts have to fund the missing mass. -/
theorem voidForcesContrast (mass B : Rat) (steps : List Rat)
    (node : ∀ c ∈ steps, -B ≤ c) (empty : mass + steps.sum = 0) :
    mass ≤ (steps.length : Rat)*B := by
  have := pathBound B steps node
  grind

/-- Number of effective axes required after the early sieve.
    'volume' is an actual count at the early cutoff. -/
theorem lateAxes (volume cap axes uncovered : Nat)
    (loss : volume ≤ uncovered + axes * cap) (empty : uncovered = 0) :
    volume ≤ axes * cap := by omega

/-- Denote the truncated candidate count by A.  Here mass = L*d0 and b = R^k. -/
theorem oddTruncation (mass A b : Rat)
    (estimate : mass ≤ 2*A+4*b) (empty : A ≤ 0) : mass ≤ 4*b := by grind

/-- In a cycle, no more than u of the last r sites are forbidden. -/
theorem cycleDiscrepancy (P r u b : Nat)
    (hr : r ≤ P) (hb : b ≤ u) :
    r*u ≤ b*P + P*u ∧ b*P ≤ r*u + P*u := by
  have first := Nat.mul_le_mul_right u hr
  have second := Nat.mul_le_mul_right P hb
  rw [Nat.mul_comm u P] at second
  omega

/-- One complete period of 30, split at 7 inside the initial 15 sites. -/
theorem smallSplit : (1:Rat) - 7*4/15 = -13/15 := by decide +kernel

/-- Finite price comparison after CRT has counted the allowed choices. -/
theorem finitePrice :
    let M : Nat := 503*509*521*523*541*547*557*563
    let V : Nat := 12*12*13*13*13*13*13*14
    let R : Nat := 503+509+521+523+541+547+557+563-(12+12+13+13+13+13+13+14)
    V = 748526688 ∧ R = 4161 ∧ M * (8*R*5630) < (M/2)*V := by decide +kernel

/-- Two distinct placements of a multiple inside the radical test. -/
theorem twoRadicalWindows :
    (9:Nat)^20 > 6^21 ∧ 9 ≥ 3^2 ∧
    (15633:Nat)^20 > 5790^21 ∧ 193 < 15633 ∧
    2*15633 < 193^2 ∧ 193^2 ≤ 3*15633 := by decide +kernel

#print axioms splitContribution
#print axioms finitePrice
end Primorial.Edition.Tariffs
