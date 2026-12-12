import Std

/-! CH01. The positive integer V-orbit in u, with chronological A then C. -/

namespace Primorial.Clock

def orbit : Nat → Nat
  | 0 => 1
  | t + 1 => 4 * orbit t - 1

def legalAC (u : Nat) : Prop := u % 3 = 0 ∧ (2*u/3) % 3 = 1

def daughter (u : Nat) : Nat := (4*(2*u/3) - 1)/3

theorem positive (t : Nat) : 0 < orbit t := by
  induction t with
  | zero => decide
  | succ t ih => rw [orbit]; omega

/-- Legality checks both letters before any integer division is used as an action. -/
theorem ac_cylinder (u : Nat) : legalAC u ↔ u % 9 = 6 := by
  unfold legalAC
  omega

theorem ac_formula (u : Nat) (h : legalAC u) : 9 * daughter u = 8*u - 3 := by
  unfold daughter
  unfold legalAC at h
  omega

theorem cycle_27 :
    ((List.range 27).map fun t => orbit t % 27).eraseDups.length = 27 ∧
    orbit 27 % 27 = 1 := by
  decide

theorem period_27 (t : Nat) : orbit (t+27) % 27 = orbit t % 27 := by
  induction t with
  | zero => exact cycle_27.2
  | succ t ih =>
    rw [Nat.succ_add]
    change (4 * orbit (t + 27) - 1) % 27 = (4 * orbit t - 1) % 27
    have h := positive t
    have h' := positive (t + 27)
    omega

theorem reduce_time (t : Nat) : orbit t % 27 = orbit (t % 27) % 27 := by
  induction t using Nat.strongRecOn with
  | ind t ih =>
    by_cases h : t < 27
    · rw [Nat.mod_eq_of_lt h]
    · have step := period_27 (t - 27)
      rw [show t - 27 + 27 = t by omega] at step
      rw [step, ih (t - 27) (by omega), show (t-27) % 27 = t % 27 by omega]

/-- Every legal AC launch and its converse, over the whole positive orbit. -/
theorem launch_times (t : Nat) : legalAC (orbit t) ↔ t % 9 = 7 := by
  have check : ∀ i : Fin 27, orbit i.val % 9 = 6 ↔ i.val % 9 = 7 := by decide
  have h := check ⟨t % 27, Nat.mod_lt _ (by decide)⟩
  change orbit (t % 27) % 9 = 6 ↔ (t % 27) % 9 = 7 at h
  rw [ac_cylinder]
  have h' := reduce_time t
  omega

theorem first_launches :
    [7,16,25].map (fun t => orbit t % 27) = [15,6,24] ∧
    [7,16,25].map (fun t => daughter (orbit t) % 3) = [1,2,0] := by
  decide

theorem daughter_trit (j : Nat) : daughter (orbit (7+9*j)) % 3 = (j+1) % 3 := by
  have h := ac_formula (orbit (7 + 9*j)) ((launch_times _).mpr (by omega))
  have hr := reduce_time (7 + 9*j)
  rw [show (7 + 9*j) % 27 = 7 + 9*(j%3) by omega] at hr
  have ho := positive (7 + 9*j)
  have hc : ∀ i : Fin 3, orbit (7 + 9*i.val) % 27 = (15 + 18*i.val) % 27 := by
    decide
  have hs := hc ⟨j % 3, Nat.mod_lt _ (by decide)⟩
  change orbit (7 + 9*(j%3)) % 27 = (15 + 18*(j%3)) % 27 at hs
  rw [hs] at hr
  omega

def f : Nat → Nat
  | 0 => 1
  | 1 => 1
  | n + 2 => f (n+1) + 2*f n

/-- The recurrence gives the exact adjacent sum for every n+1 ≥ 1. -/
theorem adjacent_sum (n : Nat) : f (n+1) + f n = 2^(n+1) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [f, Nat.pow_succ]
    omega

end Primorial.Clock

#print axioms Primorial.Clock.positive
#print axioms Primorial.Clock.ac_cylinder
#print axioms Primorial.Clock.ac_formula
#print axioms Primorial.Clock.cycle_27
#print axioms Primorial.Clock.period_27
#print axioms Primorial.Clock.reduce_time
#print axioms Primorial.Clock.launch_times
#print axioms Primorial.Clock.first_launches
#print axioms Primorial.Clock.daughter_trit
#print axioms Primorial.Clock.adjacent_sum
