import Std

/-! CH08. A coefficient test on finite lists of addresses. The offset convention
is D*y = M*u - d. A prefiltered list keeps its multiplicities and all constraints
other than terminal divisibility, which is tested explicitly here. -/

namespace Primorial.AtlasFibre

def hit (M D u y d : Int) : Bool := decide (D ∣ M*u - d) && (M*u-d)/D == y

def phase (M D u r Q d : Int) : Bool :=
  decide (D ∣ M*u - d) && decide (Q ∣ (M*u-d)/D - r)

theorem exact_at (M D u y d : Int) (hD : D ≠ 0) :
    hit M D u y d = true ↔ d = M*u - D*y := by
  simp only [hit, Bool.and_eq_true, decide_eq_true_eq, beq_iff_eq]
  constructor
  · rintro ⟨⟨t, ht⟩, hy⟩
    rw [ht, Int.mul_ediv_cancel_left _ hD] at hy
    rw [← hy]
    omega
  · intro hd
    rw [show M*u-d = D*y by omega]
    exact ⟨⟨_,rfl⟩, Int.mul_ediv_cancel_left _ hD⟩

theorem phase_at (M D u r Q d : Int) (hD : D ≠ 0) :
    phase M D u r Q d = true ↔ D*Q ∣ M*u - D*r - d := by
  simp only [phase, Bool.and_eq_true, decide_eq_true_eq]
  constructor
  · rintro ⟨⟨t, ht⟩, ⟨s, hs⟩⟩
    rw [ht, Int.mul_ediv_cancel_left _ hD] at hs
    exact ⟨s, by grind⟩
  · rintro ⟨s, hs⟩
    have h : M*u-d = D*(r+Q*s) := by grind
    refine ⟨⟨_,h⟩,s,?_⟩
    rw [h, Int.mul_ediv_cancel_left _ hD]
    omega

theorem fibre_count (L : List Int) (M D u y : Int) (hD : D ≠ 0) :
    (L.filter (hit M D u y)).length = (L.filter (· == M*u - D*y)).length := by
  have he : hit M D u y = fun d => d == M*u - D*y := by
    funext d
    apply Bool.eq_iff_iff.mpr
    simp only [exact_at M D u y d hD, beq_iff_eq]
  rw [he]

theorem phase_count (L : List Int) (M D u r Q : Int) (hD : D ≠ 0) :
    (L.filter (phase M D u r Q)).length =
      (L.filter fun d => decide (D*Q ∣ M*u - D*r - d)).length := by
  have he : phase M D u r Q = fun d => decide (D*Q ∣ M*u - D*r - d) := by
    funext d
    apply Bool.eq_iff_iff.mpr
    simp only [phase_at M D u r Q d hD, decide_eq_true_eq]
  rw [he]

theorem order_change (m d q n c p : Int) :
    (n*d + q*c) - (m*c + p*d) = (n-p)*d - (m-q)*c := by
  grind

/-- ACV and SG from 1. The horizontal coordinate u is 16 for 31 and 14 for 27. -/
theorem bridge :
    let a : Int := 15279860664651229808
    let b : Int := 124940588752555822642
    (2:Int)^4 = 16 ∧ (2:Int)^4-2 = 14 ∧
    2^65-a = 16*3^38 ∧ 2^68-b = 14*3^40 ∧
    b = 8*a + 2*3^38 ∧ 8*16-2 = 9*14 := by
  decide

theorem paired_rails (t : Int) :
    8*(16 + 9*t) - 2 = 9*(14 + 8*t) ∧
    64*(4 + 9*t) - 31 = 9*(25 + 64*t) ∧
    64*(4 + 9*t) - 22 = 9*(26 + 64*t) := by
  omega

/-! Three genuine partial letters. Store words in reverse so a new terminal
letter is a list head. The pair YZ in chronological order is [Z,Y]. -/

inductive Symbol where
  | X | Y | Z
  deriving DecidableEq, Repr

open Symbol

def digit : Symbol → Int
  | X => 3
  | Y => 0
  | Z => 7

def offset : List Symbol → Int
  | [] => 0
  | a :: w => 4 * offset w + 3^w.length * digit a

theorem carrier (a : Symbol) (u y : Int) (hu : 3 ≤ u) (h : 3*y = 4*u - digit a) :
    3 ≤ y := by
  cases a <;> simp only [digit] at h <;> omega

theorem preserving (t : List Symbol) :
    offset (Z :: Y :: t) = offset (X :: X :: t) := by
  simp only [offset, digit, List.length_cons, Int.pow_succ]
  omega

def canonical : List Symbol → Prop
  | [] => True
  | a :: w => (a = Z → w.head? ≠ some Y) ∧ canonical w

def put : Symbol → List Symbol → List Symbol
  | Z, Y :: t => X :: X :: t
  | a, t => a :: t

def normal : List Symbol → List Symbol
  | [] => []
  | a :: w => put a (normal w)

theorem put_length (a : Symbol) (w : List Symbol) : (put a w).length = w.length + 1 := by
  cases w with
  | nil => cases a <;> rfl
  | cons b w => cases a <;> cases b <;> rfl

theorem put_offset (a : Symbol) (w : List Symbol) :
    offset (put a w) = offset (a :: w) := by
  cases w with
  | nil => cases a <;> rfl
  | cons b w => cases a <;> cases b <;> first | rfl | exact (preserving w).symm

theorem put_canonical (a : Symbol) (w : List Symbol) (h : canonical w) :
    canonical (put a w) := by
  cases w with
  | nil => cases a <;> simp [canonical,put]
  | cons b w => cases a <;> cases b <;> simp [canonical,put] at * <;> assumption

theorem normal_length (w : List Symbol) : (normal w).length = w.length := by
  induction w with
  | nil => rfl
  | cons a w ih => rw [normal,put_length,ih,List.length_cons]

theorem normal_offset (w : List Symbol) : offset (normal w) = offset w := by
  induction w with
  | nil => rfl
  | cons a w ih => rw [normal,put_offset,offset,ih,normal_length,offset]

theorem normal_canonical (w : List Symbol) : canonical (normal w) := by
  induction w with
  | nil => trivial
  | cons a w ih => exact put_canonical a _ ih

theorem odd_power (n : Nat) : (3:Int)^n % 4 = 1 ∨ (3:Int)^n % 4 = 3 := by
  induction n with
  | zero => decide
  | succ n ih => rw [Int.pow_succ]; omega

theorem impossible_pair (a b : List Symbol) (len : a.length = b.length)
    (clean : b.head? ≠ some Y) (h : offset a - offset b = 3^b.length) :
    False := by
  cases a with
  | nil =>
    cases b with
    | nil => simp [offset] at h
    | cons => simp at len
  | cons x a =>
    cases b with
    | nil => simp at len
    | cons y b =>
      have ho := odd_power b.length
      simp only [List.length_cons, Nat.succ.injEq] at len
      simp only [offset,len,List.length_cons,Int.pow_succ] at h
      cases x <;> cases y <;> simp [digit] at clean h <;> omega

theorem last_unique (x y : Symbol) (a b : List Symbol)
    (len : a.length = b.length)
    (ca : x = Z → a.head? ≠ some Y) (cb : y = Z → b.head? ≠ some Y)
    (h : offset (x :: a) = offset (y :: b)) : x = y := by
  have ho := odd_power b.length
  simp only [offset,len] at h
  cases x <;> cases y <;> simp [digit] at h ⊢ <;> first
    | omega
    | exact impossible_pair a b len (cb rfl) (by omega)
    | exact impossible_pair b a len.symm (ca rfl) (by rw [len]; omega)

theorem clean_unique (a b : List Symbol) (len : a.length = b.length)
    (ca : canonical a) (cb : canonical b) (h : offset a = offset b) : a = b := by
  induction a generalizing b with
  | nil => cases b <;> simp_all
  | cons x a ih =>
    cases b with
    | nil => simp at len
    | cons y b =>
      simp only [List.length_cons,Nat.succ.injEq] at len
      rw [canonical] at ca cb
      have eq := last_unique x y a b len ca.1 cb.1 h
      subst y
      simp only [offset,len] at h
      exact congrArg (List.cons x) (ih b len ca.2 cb.2 (by omega))

theorem canonical_unique (a b : List Symbol) (len : a.length = b.length) :
    offset a = offset b ↔ normal a = normal b := by
  constructor
  · intro h
    exact clean_unique _ _ (by rw [normal_length,normal_length,len])
      (normal_canonical a) (normal_canonical b)
      (by rw [normal_offset,normal_offset,h])
  · intro h
    rw [← normal_offset a, ← normal_offset b, h]

/-- A direct evaluation, testing the integrality of each intermediate state. -/
def runs : List Symbol → Int → Int → Prop
  | [], u, y => u = y
  | a :: w, u, y => ∃ z, runs w u z ∧ 3*y = 4*z - digit a

theorem stays (w : List Symbol) (u y : Int) (hu : 3 ≤ u) (h : runs w u y) :
    3 ≤ y := by
  induction w generalizing y with
  | nil => rw [runs] at h; omega
  | cons a w ih =>
    obtain ⟨z,hz,hy⟩ := h
    exact carrier a z y (ih z hz) hy

theorem divide_four (n : Nat) (u : Int) (h : (3:Int)^n ∣ 4*u) : (3:Int)^n ∣ u := by
  apply Int.natAbs_dvd_natAbs.mp
  have hh := Int.natAbs_dvd_natAbs.mpr h
  rw [Int.natAbs_mul] at hh
  have hc : ((3:Int)^n).natAbs.Coprime (4:Int).natAbs := by
    rw [Int.natAbs_pow]
    exact Nat.Coprime.pow_left _ (by decide)
  exact hc.dvd_of_dvd_mul_left hh

theorem runs_iff (w : List Symbol) (u y : Int) :
    runs w u y ↔ 3^w.length*y = 4^w.length*u - offset w := by
  induction w generalizing y with
  | nil => simp [runs,offset,eq_comm]
  | cons a w ih =>
    simp only [runs,ih,offset,List.length_cons,Int.pow_succ]
    constructor
    · rintro ⟨z,hz,hy⟩
      grind
    · intro h
      have hh : (3:Int)^w.length ∣ 4 * (4^w.length*u - offset w) :=
        ⟨3*y + digit a,by grind⟩
      obtain ⟨z,hz⟩ := divide_four _ _ hh
      refine ⟨z,hz.symm,?_⟩
      apply Int.eq_of_mul_eq_mul_left (show (3:Int)^w.length ≠ 0 from
        Int.ne_of_gt (Int.pow_pos (by decide)))
      grind

theorem endpoint_equivalence (a b : List Symbol) (u y : Int)
    (len : a.length = b.length) (h : runs a u y) :
    runs b u y ↔ normal a = normal b := by
  rw [runs_iff,len] at h
  rw [runs_iff, ← canonical_unique a b len]
  omega

/-- On u ≥ 8 all three partial maps are strictly increasing along a path. -/
theorem strict_increase (a : Symbol) (u y : Int) (hu : 8 ≤ u)
    (h : 3*y = 4*u - digit a) : u < y := by
  cases a <;> simp only [digit] at h <;> omega

theorem strict_path (w : List Symbol) (u y : Int) (hu : 8 ≤ u) (h : runs w u y) :
    u + (w.length : Int) ≤ y := by
  induction w generalizing y with
  | nil => simp only [runs] at h; simp [h]
  | cons a w ih =>
    obtain ⟨z,hz,hy⟩ := h
    have := ih z hz
    have := strict_increase a z y (by omega) hy
    simp only [List.length_cons]
    omega

theorem pure_lift (n : Nat) (s : Int) :
    runs (List.replicate n X) (3 + 3^n*s) (3 + 4^n*s) := by
  induction n generalizing s with
  | zero => rfl
  | succ n ih =>
    rw [List.replicate_succ,runs,Int.pow_succ,Int.pow_succ]
    refine ⟨3 + 4^n*(3*s),?_,?_⟩
    · rw [Int.mul_assoc ((3:Int)^n) 3 s]
      exact ih (3*s)
    · simp only [digit]
      grind

theorem pure_fibre (a : List Symbol) (s : Int) :
    runs a (3 + 3^a.length*s) (3 + 4^a.length*s) ↔
      normal (List.replicate a.length X) = normal a := by
  exact endpoint_equivalence _ _ _ _ (by simp) (pure_lift _ _)

def permutations : List (List Symbol) :=
  [[Z,Y,X],[Y,Z,X],[Z,X,Y],[X,Z,Y],[Y,X,Z],[X,Y,Z]]

theorem collision_counts :
    permutations.map offset = [111,132,99,111,148,139] ∧
    permutations.filter (fun w => hit 64 27 30 67 (offset w)) = [[Z,Y,X],[X,Z,Y]] ∧
    normal [Z,Y,X] = [X,X,X] ∧ normal [X,Z,Y] = [X,X,X] := by
  decide

theorem lift_collision (j : Int) :
    4*(30+27*j)-3 = 3*(39+36*j) ∧ 4*(39+36*j) = 3*(52+48*j) ∧
    4*(52+48*j)-7 = 3*(67+64*j) ∧
    4*(30+27*j) = 3*(40+36*j) ∧ 4*(40+36*j)-7 = 3*(51+48*j) ∧
    4*(51+48*j)-3 = 3*(67+64*j) := by
  omega

end Primorial.AtlasFibre

#print axioms Primorial.AtlasFibre.exact_at
#print axioms Primorial.AtlasFibre.phase_at
#print axioms Primorial.AtlasFibre.fibre_count
#print axioms Primorial.AtlasFibre.phase_count
#print axioms Primorial.AtlasFibre.order_change
#print axioms Primorial.AtlasFibre.bridge
#print axioms Primorial.AtlasFibre.paired_rails
#print axioms Primorial.AtlasFibre.carrier
#print axioms Primorial.AtlasFibre.preserving
#print axioms Primorial.AtlasFibre.put_length
#print axioms Primorial.AtlasFibre.put_offset
#print axioms Primorial.AtlasFibre.put_canonical
#print axioms Primorial.AtlasFibre.normal_length
#print axioms Primorial.AtlasFibre.normal_offset
#print axioms Primorial.AtlasFibre.normal_canonical
#print axioms Primorial.AtlasFibre.odd_power
#print axioms Primorial.AtlasFibre.impossible_pair
#print axioms Primorial.AtlasFibre.last_unique
#print axioms Primorial.AtlasFibre.clean_unique
#print axioms Primorial.AtlasFibre.canonical_unique
#print axioms Primorial.AtlasFibre.stays
#print axioms Primorial.AtlasFibre.divide_four
#print axioms Primorial.AtlasFibre.runs_iff
#print axioms Primorial.AtlasFibre.endpoint_equivalence
#print axioms Primorial.AtlasFibre.strict_increase
#print axioms Primorial.AtlasFibre.strict_path
#print axioms Primorial.AtlasFibre.pure_lift
#print axioms Primorial.AtlasFibre.pure_fibre
#print axioms Primorial.AtlasFibre.collision_counts
#print axioms Primorial.AtlasFibre.lift_collision
