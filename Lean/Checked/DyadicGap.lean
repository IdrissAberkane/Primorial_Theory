import Std

/-! CH04.COR004. Finite dyadic mass of the reduced ACV address tree. -/

namespace Primorial.DyadicGap

/-- 4^n times the mass through n letters, including the empty word. -/
def mass (x : Int) : Nat → Nat
  | 0 => 1
  | n+1 => 4^(n+1) + mass (4*x+1) n +
      if x % 3 = 2 ∧ x ≠ -1 then 2 * mass ((2*x-1)/3) n
      else if x % 3 = 1 ∧ x ≠ 1 then mass ((4*x-1)/3) n
      else 0

theorem subtree (x : Int) (n : Nat) : mass x n ≤ 4 * 4^n := by
  induction n generalizing x with
  | zero => simp [mass]
  | succ n ih =>
    rw [mass, Nat.pow_succ]
    have hv := ih (4*x+1)
    have ha := ih ((2*x-1)/3)
    have hc := ih ((4*x-1)/3)
    split <;> try split
    all_goals omega

theorem negative_prefix (n : Nat) :
    mass (-1) (n+3) = 84 * 4^n + mass (-43) n + mass (-15) n := by
  change 4^(n+3) + (4^(n+2) + (4^(n+1) + mass (-43) n + mass (-15) n) + 0) + 0 = _
  rw [Nat.pow_succ, Nat.pow_succ, Nat.pow_succ]
  omega

theorem negative_bound (n : Nat) : mass (-1) (n+3) ≤ 92 * 4^n := by
  rw [negative_prefix]
  have hv := subtree (-43) n
  have hc := subtree (-15) n
  omega

theorem ray (x : Int) (n : Nat) : 4^(n+1) ≤ 3 * mass x n + 1 := by
  induction n generalizing x with
  | zero => simp [mass]
  | succ n ih =>
    rw [mass, Nat.pow_succ]
    have hv := ih (4*x+1)
    omega

theorem two_rays (n : Nat) : 24 * 4^n ≤ mass 1 (n+2) + 1 := by
  change 24 * 4^n ≤ 4^(n+2) + (4^(n+1) + mass 21 n + 2 * mass 3 n) + 0 + 1
  rw [Nat.pow_succ, Nat.pow_succ]
  have hv := ray 21 n
  have ha := ray 3 n
  rw [Nat.pow_succ] at hv ha
  omega

theorem gap (n : Nat) : mass (-1) (n+3) + 4 * 4^n ≤ mass 1 (n+3) + 1 := by
  have hp := two_rays (n+1)
  change 24 * 4^(n+1) ≤ mass 1 (n+3) + 1 at hp
  rw [Nat.pow_succ] at hp
  have hm := negative_bound n
  omega

end Primorial.DyadicGap

#print axioms Primorial.DyadicGap.subtree
#print axioms Primorial.DyadicGap.negative_prefix
#print axioms Primorial.DyadicGap.negative_bound
#print axioms Primorial.DyadicGap.ray
#print axioms Primorial.DyadicGap.two_rays
#print axioms Primorial.DyadicGap.gap
