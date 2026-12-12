import Std

/-!
CH03 · A ternary potential and paths from 5.
Here x is the positive odd integer itself. One horizontal step has
2^e * x = 3*y + 1 and leaves a unit modulo 3 for the next step.
-/

namespace Primorial.Potential

def heights : List Nat :=
  [0,4,2, 0,4,5, 0,6,2, 0,3,3, 0,0,4, 0,7,1, 0,4,1, 0,2,7, 0,8,0,
   0,2,3, 0,6,5, 0,9,5, 0,2,2, 0,1,6, 0,7,0, 0,5,1, 0,3,6, 0,9,2,
   0,5,0, 0,7,4, 0,8,4, 0,3,4, 0,4,7, 0,6,0, 0,6,0, 0,0,8, 0,10,0]

def h (x : Nat) : Nat := heights[x % 81]?.getD 0

def test (r e : Nat) : Bool :=
  let t := 2^e * r - 1
  (t % 9 == 3 || t % 9 == 6) && (2*e + h (t/3) ≤ 5 + h r)

def units := (List.range 243).filter fun r => r % 3 != 0

def choices : List Nat := [1,2,3,4,5,6]

set_option maxRecDepth 4096 in
theorem parameters : heights.length = 81 ∧ h 5 = 5 ∧ units.length = 162 := by
  decide

set_option maxHeartbeats 1000000 in
theorem finite_certificate : units.all (fun r => choices.any (test r)) = true := by
  decide

theorem local_choice {r : Nat} (hr : r < 243) (hu : r % 3 ≠ 0) :
    ∃ e, 1 ≤ e ∧ e ≤ 6 ∧
      ((2^e * r - 1) % 9 = 3 ∨ (2^e * r - 1) % 9 = 6) ∧
      2*e + h ((2^e * r - 1)/3) ≤ 5 + h r := by
  have hm : r ∈ units := by simp [units, hr, hu]
  obtain ⟨e, he, ht⟩ := List.any_eq_true.mp (List.all_eq_true.mp finite_certificate r hm)
  simp [choices] at he
  simp [test] at ht
  exact ⟨e, by omega, by omega, ht⟩

structure Step (x e y : Nat) : Prop where
  lower : 1 ≤ e
  upper : e ≤ 6
  relation : 2^e * x = 3*y + 1
  unit : y % 3 ≠ 0
  budget : 2*e + h y ≤ 5 + h x

def vertical : Nat → Nat → Nat
  | 0, x => x
  | n+1, x => 4 * vertical n x + 1

/-- Each relation selects exactly one horizontal letter and at most
    two subsequent V steps. Odd e selects A and even e selects C. -/
theorem step_word {x e y : Nat} (s : Step x e y) :
    0 < y ∧ y % 2 = 1 ∧ (e-1)/2 ≤ 2 ∧
    ((x % 3 = 2 ∧ e = 1 + 2*((e-1)/2) ∧ y = vertical ((e-1)/2) ((2*x-1)/3)) ∨
     (x % 3 = 1 ∧ e = 2 + 2*((e-1)/2) ∧ y = vertical ((e-1)/2) ((4*x-1)/3))) := by
  obtain ⟨hl,hh,hr,hu,_⟩ := s
  have he : e = 1 ∨ e = 2 ∨ e = 3 ∨ e = 4 ∨ e = 5 ∨ e = 6 := by omega
  rcases he with rfl | rfl | rfl | rfl | rfl | rfl <;>
    simp [vertical] at hr ⊢ <;> omega

theorem h_period (r q : Nat) : h (r + 81*q) = h r := by
  simp [h]

/-- Passing from r to r+243q adds 81·2^e q to the output. -/
theorem lift {r : Nat} (hr : r < 243) (hu : r % 3 ≠ 0) (q : Nat) :
    ∃ e y, Step (r + 243*q) e y := by
  obtain ⟨e, hlo, hhi, hm, hb⟩ := local_choice hr hu
  let z := (2^e * r - 1)/3
  have heq : 2^e * r = 3*z + 1 := by unfold z; omega
  have hz : z % 3 ≠ 0 := by unfold z; omega
  refine ⟨e, z + 81*(2^e*q), hlo, hhi, ?_, ?_, ?_⟩
  · rw [Nat.mul_add, heq, Nat.mul_left_comm (2^e) 243]
    omega
  · omega
  · rw [h_period, show 243*q = 81*(3*q) by omega, h_period]
    exact hb

theorem step_exists {x : Nat} (hu : x % 3 ≠ 0) : ∃ e y, Step x e y := by
  have hp := Nat.mod_add_div x 243
  have hr : x % 243 % 3 ≠ 0 := by omega
  have hl := lift (Nat.mod_lt x (by decide : 0 < 243)) hr (x/243)
  rw [hp] at hl
  exact hl

def Seed (a : Nat) := 1 < a ∧ a % 2 = 1 ∧ a % 3 ≠ 0

/-- The newest exponent is stored first. -/
inductive Route (a : Nat) : List Nat → Nat → Prop
  | start : Seed a → Route a [] a
  | extend {es x e y} : Route a es x → Step x e y → Route a (e :: es) y

theorem endpoint_seed {es : List Nat} {a x : Nat} (p : Route a es x) : Seed x := by
  induction p with
  | start ha => exact ha
  | @extend es x e y _ s ih =>
    obtain ⟨hx, ho, _⟩ := ih
    have h2 : 2^1 ≤ 2^e := Nat.pow_le_pow_right (by decide) s.lower
    have hh := Nat.mul_le_mul_right x h2
    rw [s.relation, Nat.pow_one] at hh
    exact ⟨by omega, (step_word s).2.1, s.unit⟩

theorem route_exists {a : Nat} (ha : Seed a) (n : Nat) :
    ∃ es x, Route a es x ∧ es.length = n := by
  induction n with
  | zero => exact ⟨[], a, .start ha, rfl⟩
  | succ n ih =>
    obtain ⟨es, x, p, hl⟩ := ih
    obtain ⟨e, y, s⟩ := step_exists (endpoint_seed p).2.2
    exact ⟨e :: es, y, .extend p s, by simp [hl]⟩

theorem route_budget {es : List Nat} {a x : Nat} (p : Route a es x) :
    2 * es.sum + h x ≤ 5 * es.length + h a := by
  induction p with
  | start => simp
  | extend _ s ih =>
    have hb := s.budget
    simp only [List.sum_cons, List.length_cons]
    omega

theorem route_growth {es : List Nat} {a x : Nat} (p : Route a es x) :
    3^es.length * x ≤ a * 2^es.sum := by
  induction p with
  | start => simp
  | @extend es x e y _ s ih =>
    have hy : 3*y ≤ 2^e*x := by rw [s.relation]; omega
    calc
      3^(e :: es).length * y = 3^es.length * (3*y) := by
        rw [List.length_cons, Nat.pow_succ, Nat.mul_assoc]
      _ ≤ 3^es.length * (2^e*x) := Nat.mul_le_mul_left _ hy
      _ = 2^e * (3^es.length * x) := Nat.mul_left_comm _ _ _
      _ ≤ 2^e * (a * 2^es.sum) := Nat.mul_le_mul_left _ ih
      _ = a * 2^(e :: es).sum := by rw [List.sum_cons, Nat.pow_add, Nat.mul_left_comm]

theorem route_bounds {es : List Nat} {a x : Nat} (p : Route a es x) :
    2*es.sum ≤ 5*es.length + h a ∧
    3^es.length * x ≤ a * 2^((5*es.length + h a)/2) := by
  have hb := route_budget p
  refine ⟨by omega, Nat.le_trans (route_growth p) (Nat.mul_le_mul_left _ ?_)⟩
  exact Nat.pow_le_pow_right (by decide) (by omega)

abbrev Path := Route 5

theorem path_exists (n : Nat) : ∃ es x, Path es x ∧ es.length = n :=
  route_exists (a := 5) (by unfold Seed; decide) n

theorem budget {es : List Nat} {x : Nat} (p : Path es x) :
    2 * es.sum + h x ≤ 5 * es.length + 5 := by
  simpa only [parameters.2.1] using route_budget p

theorem growth {es : List Nat} {x : Nat} (p : Path es x) :
    3^es.length * x ≤ 5 * 2^es.sum :=
  route_growth p

theorem path_bounds {es : List Nat} {x : Nat} (p : Path es x) :
    2*es.sum ≤ 5*es.length + 5 ∧
    3^es.length * x ≤ 5 * 2^((5*es.length + 5)/2) := by
  simpa only [parameters.2.1] using route_bounds p

theorem seed31 : Seed 31 ∧ h 31 = 6 := by
  unfold Seed
  decide

theorem path31_exists (n : Nat) : ∃ es x, Route 31 es x ∧ es.length = n :=
  route_exists seed31.1 n

theorem path31_bounds {es : List Nat} {x : Nat} (p : Route 31 es x) :
    2*es.sum + h x ≤ 5*es.length + 6 ∧
    3^es.length * x ≤ 31 * 2^es.sum ∧
    31 * 2^es.sum ≤ 31 * 2^((5*es.length + 6)/2) := by
  have hb := route_budget p
  rw [seed31.2] at hb
  exact ⟨hb, route_growth p, Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) (by omega))⟩

end Primorial.Potential

#print axioms Primorial.Potential.parameters
#print axioms Primorial.Potential.finite_certificate
#print axioms Primorial.Potential.local_choice
#print axioms Primorial.Potential.step_word
#print axioms Primorial.Potential.h_period
#print axioms Primorial.Potential.lift
#print axioms Primorial.Potential.step_exists
#print axioms Primorial.Potential.endpoint_seed
#print axioms Primorial.Potential.route_exists
#print axioms Primorial.Potential.route_budget
#print axioms Primorial.Potential.route_growth
#print axioms Primorial.Potential.route_bounds
#print axioms Primorial.Potential.path_exists
#print axioms Primorial.Potential.budget
#print axioms Primorial.Potential.growth
#print axioms Primorial.Potential.path_bounds
#print axioms Primorial.Potential.seed31
#print axioms Primorial.Potential.path31_exists
#print axioms Primorial.Potential.path31_bounds
