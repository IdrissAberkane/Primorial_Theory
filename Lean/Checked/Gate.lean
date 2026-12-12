import Std

/-! CH06. The phase of a suffix (Bx-c)/D after retaining the legal
inputs. χ is an additive character of exact period DQ. All sums below
are unnormalized and retain repeated labels. -/

namespace Primorial.Gate

open Lean.Grind
attribute [local instance] Lean.Grind.Semiring.natCast

section Projection

variable {R : Type} [CommRing R] {D : Nat} {Q : Int} {χ : Int → R}

structure Character (D : Nat) (Q : Int) (χ : Int → R) : Prop where
  nonzero : Q ≠ 0
  mul : ∀ a b, χ (a+b) = χ a * χ b
  ker : ∀ a, χ a = 1 ↔ (D:Int)*Q ∣ a
  domain : ∀ a b : R, a*b = 0 → a = 0 ∨ b = 0

def total : Nat → (Nat → R) → R
  | 0, _ => 0
  | n+1, f => total n f + f n

def row : List Int → (Int → R) → R
  | [], _ => 0
  | x :: xs, f => f x + row xs f

def legal (D : Nat) (χ : Int → R) (h a : Int) : R :=
  if (D:Int) ∣ a then χ (h*a) else 0

def freq (h Q : Int) (v : Nat) : Int := h + (v:Int)*Q

theorem total_add (n : Nat) (f g : Nat → R) :
    total n (fun v => f v + g v) = total n f + total n g := by
  induction n with
  | zero => simp only [total]; grind
  | succ n ih => simp only [total, ih]; grind

theorem total_nil (n : Nat) : total n (fun _ => (0:R)) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [total, ih]; grind

theorem ratio_one (e : Character D Q χ) (a : Int) :
    χ (Q*a) = 1 ↔ (D:Int) ∣ a := by
  rw [e.ker, Int.mul_comm Q a, Int.mul_dvd_mul_iff_right e.nonzero]

theorem protected_frequency (e : Character D Q χ) (h a : Int)
    (ha : (D:Int) ∣ a) (v : Nat) :
    χ (freq h Q v * a) = χ (h*a) := by
  obtain ⟨k,hk⟩ := ha
  have hr : χ ((v:Int)*Q*a) = 1 := (e.ker _).mpr ⟨v*k, by grind⟩
  rw [freq, Int.add_mul, e.mul, hr]
  grind

theorem telescope (e : Character D Q χ) (n : Nat) (h a : Int) :
    (χ (Q*a) - 1) * total n (fun v => χ (freq h Q v * a)) =
      χ (freq h Q n * a) - χ (h*a) := by
  induction n with
  | zero => simp only [total, freq, Int.natCast_zero, Int.zero_mul, Int.add_zero]; grind
  | succ n ih =>
    have step : freq h Q (n+1)*a = Q*a + freq h Q n*a := by
      unfold freq
      rw [Int.natCast_succ]
      grind
    rw [total, step, e.mul]
    grind

theorem terminal_wave (e : Character D Q χ) (h a : Int) :
    χ (freq h Q D * a) = χ (h*a) := by
  have hz : χ ((D:Int)*Q*a) = 1 := (e.ker _).mpr (Int.dvd_mul_right _ _)
  rw [freq, Int.add_mul, e.mul, hz]
  grind

/-- At each input numerator a the D lifts vanish or agree exactly. -/
theorem point (e : Character D Q χ) (h a : Int) :
    total D (fun v => χ (freq h Q v * a)) = (D:R)*legal D χ h a := by
  unfold legal
  by_cases ha : (D:Int) ∣ a
  · rw [ite_eq_left ha]
    have hc (n : Nat) : total n (fun v => χ (freq h Q v * a)) = (n:R)*χ (h*a) := by
      induction n with
      | zero => rw [total, Semiring.natCast_zero]; grind
      | succ n ih =>
        rw [total, ih, protected_frequency e h a ha, Semiring.natCast_succ]
        grind
    exact hc D
  · rw [ite_eq_right ha, Semiring.mul_zero]
    have ht := telescope e D h a
    rw [terminal_wave e] at ht
    have hh : χ (Q*a) ≠ 1 := fun h => ha ((ratio_one e a).mp h)
    exact (e.domain _ _ (ht.trans (by grind))).resolve_left (by grind)

theorem projection (e : Character D Q χ) (B c h : Int) (xs : List Int) :
    total D (fun v => row xs (fun x => χ (freq h Q v * (B*x-c)))) =
      (D:R)*row xs (fun x => legal D χ h (B*x-c)) := by
  induction xs with
  | nil => simp only [row, total_nil]; grind
  | cons x xs ih =>
    simp only [row, total_add, point e, ih]
    grind

theorem suffix_phase (h a y : Int) (hy : a = (D:Int)*y) :
    legal D χ h a = χ ((D:Int)*(h*y)) := by
  unfold legal
  rw [ite_eq_left (show (D:Int) ∣ a from ⟨y,hy⟩), show h*a = (D:Int)*(h*y) by grind]

theorem same_gate (D : Nat) (B c x u : Int) :
    ((D:Int) ∣ B*(x+(D:Int)*u)-c) ↔ ((D:Int) ∣ B*x-c) := by
  constructor
  · rintro ⟨k,hk⟩
    exact ⟨k-B*u,by grind⟩
  · rintro ⟨k,hk⟩
    exact ⟨k+B*u,by grind⟩

theorem protected_shift (e : Character D Q χ) (B c h x u : Int) :
    legal D χ h (B*(x+(D:Int)*u)-c) =
      legal D χ h (B*x-c) * χ (h*B*(D:Int)*u) := by
  unfold legal
  simp only [same_gate D B c x u]
  by_cases hx : (D:Int) ∣ B*x-c
  · rw [ite_eq_left hx, ite_eq_left hx, ← e.mul]
    congr 1
    grind
  · rw [ite_eq_right hx, ite_eq_right hx]
    grind

def extend (D : Nat) (xs us : List Int) :=
  us.flatMap (fun u => xs.map (fun x => x+(D:Int)*u))

def packet (D : Nat) (xs : List Int) : List (List Int) → List Int
  | [] => xs
  | us :: more => packet D (extend D xs us) more

theorem row_append (xs ys : List Int) (f : Int → R) :
    row (xs ++ ys) f = row xs f + row ys f := by
  induction xs with
  | nil => rw [List.nil_append, row]; grind
  | cons x xs ih => rw [List.cons_append, row, ih, row]; grind

theorem shifted (e : Character D Q χ) (B c h u : Int) (xs : List Int) :
    row (xs.map (fun x => x+(D:Int)*u)) (fun x => legal D χ h (B*x-c)) =
      row xs (fun x => legal D χ h (B*x-c)) * χ (h*B*(D:Int)*u) := by
  induction xs with
  | nil => simp only [List.map_nil, row]; grind
  | cons x xs ih =>
    rw [List.map_cons, row, protected_shift e, ih, row]
    grind

theorem one_axis (e : Character D Q χ) (B c h : Int) (xs us : List Int) :
    row (extend D xs us) (fun x => legal D χ h (B*x-c)) =
      row xs (fun x => legal D χ h (B*x-c)) *
      row us (fun u => χ (h*B*(D:Int)*u)) := by
  unfold extend
  induction us with
  | nil => rw [List.flatMap_nil, row, row]; grind
  | cons u us ih => rw [List.flatMap_cons, row_append, shifted e, ih, row]; grind

def factors (D : Nat) (χ : Int → R) (B h : Int) (axes : List (List Int)) :=
  (axes.map (fun us => row us (fun u => χ (h*B*(D:Int)*u)))).prod

theorem shielded (e : Character D Q χ) (B c h : Int)
    (xs : List Int) (axes : List (List Int)) :
    row (packet D xs axes) (fun x => legal D χ h (B*x-c)) =
      row xs (fun x => legal D χ h (B*x-c)) * factors D χ B h axes := by
  induction axes generalizing xs with
  | nil => rw [packet, factors, List.map_nil, List.prod_nil]; grind
  | cons us more ih =>
    rw [packet, ih, one_axis e]
    unfold factors
    rw [List.map_cons, List.prod_cons]
    grind

/-- The suffix filter applies to the unprotected labels only. -/
theorem projected_box (e : Character D Q χ) (B c h : Int)
    (xs : List Int) (axes : List (List Int)) :
    total D (fun v => row (packet D xs axes) (fun x => χ (freq h Q v * (B*x-c)))) =
      (D:R)*row xs (fun x => legal D χ h (B*x-c)) * factors D χ B h axes := by
  rw [projection e, shielded e]
  grind

end Projection

/-- A raw ten-point row and a shift by 3·20. -/
def example_inputs : List Int := (List.range 10).map (fun i : Nat => 5+2*(i:Int))

def applyA (xs : List Int) : List Int :=
  xs.filterMap (fun x => if 3 ∣ 2*x-1 then some ((2*x-1)/3) else none)

theorem example_outputs :
    applyA example_inputs = [3,7,11,15] ∧
    applyA (packet 3 example_inputs [[0,20]]) = [3,7,11,15,43,47,51,55] := by
  decide

theorem example_residues :
    ((applyA example_inputs).map (· % 3)) = [0,1,2,0] ∧
    ((applyA (packet 3 example_inputs [[0,20]])).map (· % 3)) =
      [0,1,2,0,1,2,0,1] := by
  decide

/-- Each of the three lifted frequencies gives all nine phases, then zero. -/
theorem example_lifts :
    ([1,4,7] : List Int).map (fun k => example_inputs.map (fun x => k*(2*x-1)%9)) =
    [[0,4,8,3,7,2,6,1,5,0], [0,7,5,3,1,8,6,4,2,0], [0,1,2,3,4,5,6,7,8,0]] := by
  decide

/-- Raw character sums of the two parts have unit norm, as does their product. -/
theorem example_factors {R : Type} [CommRing R] (z : R) (hz : 1+z+z^2 = 0) :
    2+z+z^2 = 1 ∧ 1+z = -(z^2) ∧
      3+3*z+2*z^2 = (2+z+z^2)*(1+z) := by
  grind

end Primorial.Gate

#print axioms Primorial.Gate.total_add
#print axioms Primorial.Gate.total_nil
#print axioms Primorial.Gate.ratio_one
#print axioms Primorial.Gate.protected_frequency
#print axioms Primorial.Gate.telescope
#print axioms Primorial.Gate.terminal_wave
#print axioms Primorial.Gate.point
#print axioms Primorial.Gate.projection
#print axioms Primorial.Gate.suffix_phase
#print axioms Primorial.Gate.same_gate
#print axioms Primorial.Gate.protected_shift
#print axioms Primorial.Gate.row_append
#print axioms Primorial.Gate.shifted
#print axioms Primorial.Gate.one_axis
#print axioms Primorial.Gate.shielded
#print axioms Primorial.Gate.projected_box
#print axioms Primorial.Gate.example_outputs
#print axioms Primorial.Gate.example_residues
#print axioms Primorial.Gate.example_lifts
#print axioms Primorial.Gate.example_factors
