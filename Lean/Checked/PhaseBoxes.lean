import Std

/-!
CH06. Character sums on full products of independent lists of choices.
Keep every address, even when two addresses agree as points. The ambient
coordinates may include height if the phase carries an exponential weight.
-/

namespace Primorial.PhaseBoxes

open Lean.Grind
attribute [local instance] Lean.Grind.Semiring.natCast

section Products

variable {X R : Type} [Add X] [CommRing R]

/-- Every new axis acts on every accumulated point. -/
def box : List (List X) → X → List X
  | [], a => [a]
  | u :: us, a => u.flatMap (fun x => box us (a + x))

def wave (χ : X → R) (xs : List X) : R := (xs.map χ).sum

theorem box_size (us : List (List X)) (a : X) :
    (box us a).length = (us.map List.length).prod := by
  induction us generalizing a with
  | nil => rfl
  | cons u us ih =>
    rw [box, List.length_flatMap, List.map_cons, List.prod_cons]
    induction u with
    | nil => simp
    | cons x u hx =>
      rw [List.map_cons, List.sum_cons, ih, hx, List.length_cons, Nat.succ_mul, Nat.add_comm]

omit [Add X] in
theorem wave_append (χ : X → R) (xs ys : List X) :
    wave χ (xs ++ ys) = wave χ xs + wave χ ys := by
  induction xs with
  | nil => simp only [wave, List.nil_append, List.map_nil, List.sum_nil]; grind
  | cons x xs ih =>
    simp only [wave, List.cons_append, List.map_cons, List.sum_cons] at *
    grind

omit [Add X] in
theorem distribute (χ : X → R) (f : X → List X) (c : R)
    (h : ∀ x, wave χ (f x) = c * χ x) (xs : List X) :
    wave χ (xs.flatMap f) = c * wave χ xs := by
  induction xs with
  | nil => simp only [List.flatMap_nil, wave, List.map_nil, List.sum_nil]; grind
  | cons x xs ih =>
    rw [List.flatMap_cons, wave_append, h x, ih]
    simp only [wave, List.map_cons, List.sum_cons]
    grind

theorem tensor (χ : X → R) (h : ∀ x y, χ (x + y) = χ x * χ y)
    (us : List (List X)) (a : X) :
    wave χ (box us a) = χ a * (us.map (wave χ)).prod := by
  induction us generalizing a with
  | nil => simp only [box, wave, List.map_cons, List.map_nil, List.prod_nil,
      List.sum_cons, List.sum_nil]; grind
  | cons u us ih =>
    rw [box, distribute χ _ (χ a * (us.map (wave χ)).prod), List.map_cons, List.prod_cons]
    · grind
    · intro x
      rw [ih, h]
      grind

theorem split_product (xs ys : List R) : (xs ++ ys).prod = xs.prod * ys.prod := by
  induction xs with
  | nil => simp only [List.nil_append, List.prod_nil]; grind
  | cons x xs ih => rw [List.cons_append, List.prod_cons, ih, List.prod_cons]; grind

theorem joint [Zero X] (χ : X → R) (h : ∀ x y, χ (x + y) = χ x * χ y)
    (h0 : χ 0 = 1) (us vs : List (List X)) (a : X) :
    wave χ (box (us ++ vs) a) = wave χ (box us a) * wave χ (box vs 0) := by
  rw [tensor χ h, tensor χ h, tensor χ h, List.map_append, split_product, h0]
  grind

theorem zero_axis (χ : X → R) (h : ∀ x y, χ (x + y) = χ x * χ y)
    (us vs : List (List X)) (u : List X) (a : X) (hu : wave χ u = 0) :
    wave χ (box (us ++ u :: vs) a) = 0 := by
  rw [tensor χ h, List.map_append, split_product, List.map_cons, List.prod_cons, hu]
  grind

theorem zero_iff_axis (χ : X → R) (h : ∀ x y, χ (x + y) = χ x * χ y)
    (dom : ∀ x y : R, x*y = 0 → x = 0 ∨ y = 0)
    (us : List (List X)) (a : X) (ha : χ a ≠ 0) :
    wave χ (box us a) = 0 ↔ ∃ u ∈ us, wave χ u = 0 := by
  rw [tensor χ h]
  induction us with
  | nil => simp [Semiring.mul_one, ha]
  | cons u us ih =>
    rw [List.map_cons, List.prod_cons]
    constructor
    · intro hz
      have hh := (dom _ _ hz).resolve_left ha
      rcases dom _ _ hh with hu | hs
      · exact ⟨u, by simp, hu⟩
      · obtain ⟨v,hv,he⟩ := ih.mp (by rw [hs, Semiring.mul_zero])
        exact ⟨v, by simp [hv], he⟩
    · rintro ⟨v,hv,he⟩
      rcases List.mem_cons.mp hv with rfl | hv
      · rw [he]; grind
      · have ht := ih.mpr ⟨v,hv,he⟩
        grind

end Products

section Lines

variable {R : Type} [CommRing R]

def geom (z : R) : Nat → R
  | 0 => 0
  | n+1 => geom z n + z^n

theorem line (χ : Int → R) (h : ∀ x y, χ (x + y) = χ x * χ y)
    (h0 : χ 0 = 1) (d : Int) (n : Nat) :
    wave χ ((List.range n).map (fun i : Nat => (i:Int)*d)) = geom (χ d) n := by
  have hp (m : Nat) : χ ((m:Int)*d) = (χ d)^m := by
    induction m with
    | zero => simp [h0, Semiring.pow_zero]
    | succ m ih => rw [Int.natCast_succ, Int.add_mul, Int.one_mul, h, ih, Semiring.pow_succ]
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.range_succ, List.map_append, wave_append, ih, geom]
    simp only [wave, List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, hp,
      Semiring.add_zero]

theorem geometric (z : R) (n : Nat) :
    (z-1)*geom z n = z^n-1 := by
  induction n with
  | zero => rw [geom, Semiring.pow_zero]; grind
  | succ n ih => rw [geom, Semiring.pow_succ]; grind

theorem trivial_phase (n : Nat) : geom (1:R) n = (n:R) := by
  have hp (m : Nat) : (1:R)^m = 1 := by
    induction m with
    | zero => rw [Semiring.pow_zero]
    | succ m ih => rw [Semiring.pow_succ, ih, Semiring.one_mul]
  induction n with
  | zero => rw [geom, Semiring.natCast_zero]
  | succ n ih => rw [geom, ih, hp, Semiring.natCast_succ]

theorem geometric_zero (z : R) (n : Nat)
    (dom : ∀ x y : R, x*y = 0 → x = 0 ∨ y = 0) (hn : (n:R) ≠ 0) :
    geom z n = 0 ↔ z ≠ 1 ∧ z^n = 1 := by
  have hg := geometric z n
  constructor
  · intro h
    constructor
    · rintro rfl
      rw [trivial_phase] at h
      contradiction
    · grind
  · rintro ⟨hz,hp⟩
    have hh : (z-1)*geom z n = 0 := by grind
    exact (dom _ _ hh).resolve_left (by grind)

theorem consecutive (z : R) (m n : Nat) :
    geom z (m+n) = geom z m + z^m * geom z n := by
  induction n with
  | zero => rw [Nat.add_zero, geom]; grind
  | succ n ih =>
    rw [Nat.add_succ, geom, ih, geom.eq_2 z n, Semiring.pow_add]
    grind

theorem two_radices (z : R) (m n : Nat) :
    geom z (m*n) = geom z m * geom (z^m) n := by
  induction n with
  | zero => rw [Nat.mul_zero, geom, geom]; grind
  | succ n ih =>
    rw [Nat.mul_succ, Nat.add_comm, consecutive, ih]
    have hs : geom (z^m) (n+1) = 1 + z^m * geom (z^m) n := by
      rw [Nat.add_comm, consecutive, geom.eq_2 _ 0, geom, Semiring.pow_zero, Semiring.pow_succ,
        Semiring.pow_zero]
      grind
    rw [hs]
    grind

def ladder (z : R) : List Nat → R
  | [] => 1
  | r :: rs => geom z r * ladder (z^r) rs

theorem mixed_radix (z : R) (rs : List Nat) :
    ladder z rs = geom z rs.prod := by
  induction rs generalizing z with
  | nil =>
    change (1:R) = geom z (Nat.succ 0)
    rw [geom, geom, Semiring.pow_zero]
    grind
  | cons r rs ih => rw [ladder, ih, List.prod_cons, two_radices]

end Lines

section Ternary

/-- Coordinates of a + b ω for a primitive cube root of unity ω. -/
abbrev Pair := Int × Int

def plus (u v : Pair) : Pair := (u.1+v.1, u.2+v.2)

def turn (d : Int) (u : Pair) : Pair :=
  if d%3 = 0 then u
  else if d%3 = 1 then (-u.2, u.1-u.2)
  else (u.2-u.1, -u.1)

def energy (u : Pair) := u.1^2 - u.1*u.2 + u.2^2

theorem turn_plus (d : Int) (u v : Pair) :
    turn d (plus u v) = plus (turn d u) (turn d v) := by
  unfold turn
  split
  · rfl
  · split <;> apply Prod.ext <;> simp only [plus] <;> omega

theorem turn_comp (d e : Int) (u : Pair) :
    turn (d+e) u = turn d (turn e u) := by
  unfold turn
  apply Prod.ext <;> grind

theorem turn_energy (d : Int) (u : Pair) :
    energy (plus u (turn d u)) = (if d%3 = 0 then 4 else 1) * energy u := by
  unfold turn
  split
  · simp only [energy,plus]; grind
  · split <;> simp only [energy,plus] <;> grind

def total3 : List Int → Pair
  | [] => (0,0)
  | x :: xs => plus (turn x (1,0)) (total3 xs)

theorem sum3_append (xs ys : List Int) :
    total3 (xs ++ ys) = plus (total3 xs) (total3 ys) := by
  induction xs with
  | nil => simp [total3,plus]
  | cons x xs ih =>
    rw [List.cons_append, total3, ih, total3]
    apply Prod.ext <;> simp only [plus] <;> omega

def binary (ds : List Int) (a : Int) := box (ds.map (fun d => [0,d])) a

theorem binary_step (d a : Int) (ds : List Int) :
    binary (d::ds) a = binary ds a ++ binary ds (a + d) := by
  simp [binary, box]

theorem binary_size (ds : List Int) (a : Int) : (binary ds a).length = 2^ds.length := by
  induction ds generalizing a with
  | nil => rfl
  | cons d ds ih =>
    rw [binary_step, List.length_append, ih, ih, List.length_cons, Nat.pow_succ]
    omega

theorem translate (ds : List Int) (d a : Int) :
    total3 (binary ds (a+d)) = turn d (total3 (binary ds a)) := by
  induction ds generalizing a with
  | nil =>
    change total3 [a+d] = turn d (total3 [a])
    rw [Int.add_comm, total3, total3, total3, turn_comp, turn_plus]
    have hz : turn d (0,0) = (0,0) := by simp [turn]
    rw [total3, hz]
  | cons e ds ih =>
    rw [binary_step, binary_step, sum3_append, sum3_append,
      show a+d+e = a+e+d by omega, ih, ih, turn_plus]

def silent : List Int → Nat
  | [] => 0
  | d :: ds => if d%3 = 0 then silent ds + 1 else silent ds

theorem ternary_energy (ds : List Int) (a : Int) :
    energy (total3 (binary ds a)) = 4 ^ silent ds := by
  induction ds with
  | nil =>
    change energy (total3 [a]) = (4:Int)^0
    rw [total3, total3]
    unfold turn
    split
    · decide
    · split <;> decide
  | cons d ds ih =>
    rw [binary_step, sum3_append, translate, turn_energy, ih, silent]
    split
    · rw [Int.pow_succ, Int.mul_comm]
    · rw [Int.one_mul]

theorem two_bits :
    total3 (binary [1,2] 0) = (1,0) ∧ total3 [0,1+2] = (2,0) := by
  decide

end Ternary

/-- The nonunit steps 15, 10 and 6 give one complete address modulo 30. -/
theorem mod30 (i j k r : Int)
    (hi : 0 ≤ i ∧ i < 2) (hj : 0 ≤ j ∧ j < 3) (hk : 0 ≤ k ∧ k < 5) :
    (15*i+10*j+6*k) % 30 = r % 30 ↔ i = r%2 ∧ j = r%3 ∧ k = r%5 := by
  omega

section Adjacent

/-- Each exact division and both endpoints for chronological CVC and VAVA. -/
theorem adjacent (s : Int) :
    let x := 7 + 18*s
    (3*(9+24*s) = 4*x-1 ∧ 3*(49+128*s) = 4*(4*(9+24*s)+1)-1) ∧
    (3*(19+48*s) = 2*(4*x+1)-1 ∧ 3*(51+128*s) = 2*(4*(19+48*s)+1)-1) := by
  dsimp
  omega

theorem odd_power (r : Nat) : ∃ k : Int, (3:Int)^r = 2*k+1 := by
  induction r with
  | zero => exact ⟨0,rfl⟩
  | succ r ih =>
    obtain ⟨k,hk⟩ := ih
    refine ⟨3*k+1, ?_⟩
    rw [Int.pow_succ]
    omega

theorem strip_twos (r n : Nat) (x : Int) (h : (3:Int)^r ∣ (2:Int)^n * x) :
    (3:Int)^r ∣ x := by
  induction n with
  | zero => simpa using h
  | succ n ih =>
    apply ih
    obtain ⟨t,ht⟩ := h
    obtain ⟨k,hk⟩ := odd_power r
    rw [Int.pow_succ] at ht
    refine ⟨(k+1)*t - (2:Int)^n*x, ?_⟩
    generalize (3:Int)^r = q at *
    generalize (2:Int)^n = b at *
    grind

theorem inverse_twos (r n : Nat) (y : Int) :
    ∃ x : Int, (3:Int)^r ∣ (2:Int)^n*x - y := by
  induction n with
  | zero => exact ⟨y,by simp⟩
  | succ n ih =>
    obtain ⟨x,t,hx⟩ := ih
    obtain ⟨k,hk⟩ := odd_power r
    refine ⟨(k+1)*x, t+(2:Int)^n*x, ?_⟩
    rw [Int.pow_succ]
    generalize (3:Int)^r = q at *
    generalize (2:Int)^n = b at *
    grind

/-- In odd coordinates (y-1)/2 the switch supplies parity and the
    aligned launch index supplies the whole ternary address. -/
theorem pair_injective (r : Nat) (s t i j : Int)
    (hi : 0 ≤ i ∧ i < 2) (hj : 0 ≤ j ∧ j < 2) :
    (24+64*s+i) % (2*3^r) = (24+64*t+j) % (2*3^r) ↔
      i = j ∧ s % 3^r = t % 3^r := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, Int.emod_eq_emod_iff_emod_sub_eq_zero]
  constructor
  · intro h
    obtain ⟨u,hu⟩ := Int.dvd_of_emod_eq_zero h
    rw [Int.mul_assoc] at hu
    refine ⟨by omega, Int.emod_eq_zero_of_dvd (strip_twos r 5 (s-t) ⟨u,?_⟩)⟩
    change 32*(s-t) = 3^r*u
    omega
  · rintro ⟨he,h⟩
    obtain ⟨u,hu⟩ := Int.dvd_of_emod_eq_zero h
    apply Int.emod_eq_zero_of_dvd
    refine ⟨32*u,?_⟩
    generalize (3:Int)^r = q at *
    grind

theorem pair_surjective (r : Nat) (z : Int) :
    ∃ s i : Int, (0 ≤ i ∧ i < 2) ∧ (24+64*s+i) % (2*3^r) = z % (2*3^r) := by
  obtain ⟨s,t,ht⟩ := inverse_twos r 5 ((z-24)/2)
  change 32*s - (z-24)/2 = (3:Int)^r*t at ht
  refine ⟨s,z%2,by omega,Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    (Int.emod_eq_zero_of_dvd ⟨t,?_⟩)⟩
  rw [Int.mul_assoc]
  omega

end Adjacent

end Primorial.PhaseBoxes

#print axioms Primorial.PhaseBoxes.box_size
#print axioms Primorial.PhaseBoxes.wave_append
#print axioms Primorial.PhaseBoxes.distribute
#print axioms Primorial.PhaseBoxes.tensor
#print axioms Primorial.PhaseBoxes.split_product
#print axioms Primorial.PhaseBoxes.joint
#print axioms Primorial.PhaseBoxes.zero_axis
#print axioms Primorial.PhaseBoxes.zero_iff_axis
#print axioms Primorial.PhaseBoxes.line
#print axioms Primorial.PhaseBoxes.geometric
#print axioms Primorial.PhaseBoxes.trivial_phase
#print axioms Primorial.PhaseBoxes.geometric_zero
#print axioms Primorial.PhaseBoxes.consecutive
#print axioms Primorial.PhaseBoxes.two_radices
#print axioms Primorial.PhaseBoxes.mixed_radix
#print axioms Primorial.PhaseBoxes.turn_plus
#print axioms Primorial.PhaseBoxes.turn_comp
#print axioms Primorial.PhaseBoxes.turn_energy
#print axioms Primorial.PhaseBoxes.sum3_append
#print axioms Primorial.PhaseBoxes.binary_step
#print axioms Primorial.PhaseBoxes.binary_size
#print axioms Primorial.PhaseBoxes.translate
#print axioms Primorial.PhaseBoxes.ternary_energy
#print axioms Primorial.PhaseBoxes.two_bits
#print axioms Primorial.PhaseBoxes.mod30
#print axioms Primorial.PhaseBoxes.adjacent
#print axioms Primorial.PhaseBoxes.odd_power
#print axioms Primorial.PhaseBoxes.strip_twos
#print axioms Primorial.PhaseBoxes.inverse_twos
#print axioms Primorial.PhaseBoxes.pair_injective
#print axioms Primorial.PhaseBoxes.pair_surjective
