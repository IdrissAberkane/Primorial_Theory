import Std

/-!
CH04 · Twisted moments of a complete extension and pair counts for any length.
All polynomial identities have their denominators cleared.
-/

namespace Primorial.Chords

/-- Ordered pairs of positions at a specified signed displacement. -/
def Fibre (L : Nat) (d : Int) :=
  {p : Nat × Nat // p.1 < L ∧ p.2 < L ∧ (p.1:Int) - p.2 = d}

def encode {L : Nat} {d : Int} (p : Fibre L d) : Fin (L - d.natAbs) :=
  ⟨min p.val.1 p.val.2, by
    obtain ⟨ha,hb,hd⟩ := p.property
    omega⟩

def decode {L : Nat} {d : Int} (v : Fin (L - d.natAbs)) : Fibre L d :=
  ⟨(v.val + d.toNat, v.val + (-d).toNat), by
    have hv := v.isLt
    dsimp only
    omega⟩

theorem decode_encode {L : Nat} {d : Int} (p : Fibre L d) : decode (encode p) = p := by
  obtain ⟨ha,hb,hd⟩ := p.property
  apply Subtype.ext
  apply Prod.ext <;> simp only [decode, encode] <;> omega

theorem encode_decode {L : Nat} {d : Int} (v : Fin (L - d.natAbs)) : encode (decode v) = v := by
  apply Fin.ext
  simp only [decode, encode]
  omega

def HasCount (X : Type) (n : Nat) :=
  ∃ f : X → Fin n, ∃ g : Fin n → X, (∀ x, g (f x) = x) ∧ (∀ i, f (g i) = i)

/-- The coefficient of twist t counts solutions of a - b + j = R*t.
    Subtraction in Nat automatically clips negative lengths at zero. -/
def coefficient (R L j : Nat) (t : Int) := L - ((R:Int)*t - j).natAbs

theorem pair_count (R L j : Nat) (t : Int) :
    HasCount (Fibre L ((R:Int)*t - j)) (coefficient R L j t) :=
  ⟨encode, decode, decode_encode, encode_decode⟩

theorem complete_coefficients (R j : Nat) (hj : j ≤ R) :
    coefficient R R j 0 = R-j ∧ coefficient R R j 1 = j := by
  simp only [coefficient, Int.mul_zero, Int.mul_one]
  omega

theorem no_other_twists {R j : Nat} (hj : j ≤ R) {t : Int} (h0 : t ≠ 0) (h1 : t ≠ 1) :
    coefficient R R j t = 0 := by
  unfold coefficient
  have hr : 0 ≤ (R:Int) := by omega
  by_cases ht : t ≤ -1
  · have hh := Int.mul_le_mul_of_nonneg_left ht hr
    rw [Int.mul_neg, Int.mul_one] at hh
    omega
  · have hh := Int.mul_le_mul_of_nonneg_left (show 2 ≤ t by omega) hr
    omega

section Algebra

open Lean.Grind
attribute [local instance] Lean.Grind.Semiring.natCast

variable {A : Type} [CommRing A]

def sigma : Nat → (A → A) → A
  | 0, _ => 0
  | n+1, f => sigma n f + f (n:A)

theorem telescope (n : Nat) (f g : A → A) (hf : ∀ j, f j = g (j+1) - g j) :
    sigma n f = g (n:A) - g 0 := by
  induction n with
  | zero => rw [sigma, Semiring.natCast_zero]; grind
  | succ n ih => rw [sigma, ih, hf, Semiring.natCast_succ]; grind

theorem weighted (n : Nat) :
    6 * sigma n (fun j : A => j*((n:A)-j)) = (n:A) * ((n:A)^2 - 1) := by
  let g (j : A) := j*(j-1)*(3*(n:A)-2*j+1)
  have he (m : Nat) : 6 * sigma m (fun j : A => j*((n:A)-j)) =
      sigma m (fun j : A => 6 * (j*((n:A)-j))) := by
    induction m with
    | zero => simp only [sigma]; grind
    | succ m ih => rw [sigma, sigma, ← ih]; grind
  have hd (j : A) : 6 * (j*((n:A)-j)) = g (j+1) - g j := by
    unfold g
    grind
  rw [he, telescope n _ g hd]
  unfold g
  grind

/-- Squared norm of the chord (r-j) + j*(x+i*y). -/
def chordSq (r j x y : A) := (r-j+j*x)^2 + (j*y)^2

theorem moment_coordinates {n j : Nat} (hj : j ≤ n) (x y : A) :
    (((coefficient n n j 0 : Nat):A) + ((coefficient n n j 1 : Nat):A) * x,
     ((coefficient n n j 1 : Nat):A) * y) =
    ((n:A) - (j:A) + (j:A)*x, (j:A)*y) := by
  obtain ⟨h0,h1⟩ := complete_coefficients n j hj
  rw [h0, h1]
  have he := congrArg (fun m : Nat => (m:A)) (Nat.sub_add_cancel hj)
  simp only [Semiring.natCast_add] at he
  grind

theorem chord_identity (r j x y s : A) (hu : x^2+y^2 = 1) (hs : 1-x = 2*s) :
    chordSq r j x y = r^2 - 4*s*j*(r-j) := by
  unfold chordSq
  grind

theorem collision (n : Nat) (x y s : A) (hu : x^2 + y^2 = 1) (hs : 1-x = 2*s) :
    3 * sigma n (fun j => chordSq (n:A) j x y) =
      3 * (n:A)^3 - 2 * (n:A) * ((n:A)^2-1) * s := by
  have he (m : Nat) : sigma m (fun j => chordSq (n:A) j x y) =
      (m:A) * (n:A)^2 - 4*s*sigma m (fun j : A => j*((n:A)-j)) := by
    induction m with
    | zero => simp only [sigma, Semiring.natCast_zero]; grind
    | succ m ih =>
      rw [sigma, sigma, ih, chord_identity _ _ _ _ s hu hs, Semiring.natCast_succ]
      grind
  rw [he]
  have hw := weighted (A := A) n
  grind


variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedRing A]

theorem half_angle_range (x y s : A) (hu : x^2 + y^2 = 1) (hs : 1-x = 2*s) :
    0 ≤ s ∧ s ≤ 1 := by
  have hp : 0 ≤ (1+x)^2 := OrderedRing.sq_nonneg
  have hm : 0 ≤ (1-x)^2 := OrderedRing.sq_nonneg
  have h0 : 0 ≤ y^2 := OrderedRing.sq_nonneg
  grind

theorem cancel_positive {a b c : A} (ha : 0 < a) (h : a*b = a*c) : b = c := by
  have hh : ¬ b < c := by
    intro hlt
    have hm := OrderedRing.mul_lt_mul_of_pos_left hlt ha
    rw [h] at hm
    exact Std.lt_irrefl hm
  have hk : ¬ c < b := by
    intro hlt
    have hm := OrderedRing.mul_lt_mul_of_pos_left hlt ha
    rw [h] at hm
    exact Std.lt_irrefl hm
  grind

/-- If E is the collision sum from Fourier orthogonality, this is its
    exact value and the sharp lower bound after clearing denominators. -/
theorem collision_bound (n : Nat) (hn : 0 < n) (x y s E : A)
    (hu : x^2 + y^2 = 1) (hs : 1-x = 2*s)
    (hp : (n:A)^3 * E = sigma n (fun j => chordSq (n:A) j x y)) :
    3 * (n:A)^2 * E = 3 * (n:A)^2 - 2 * ((n:A)^2-1) * s ∧
    (n:A)^2 + 2 ≤ 3 * (n:A)^2 * E := by
  have h1 : 1 ≤ (n:A) := by
    obtain ⟨k, hk⟩ := Nat.exists_eq_add_of_le hn
    rw [hk, Semiring.natCast_add, Semiring.natCast_one]
    have h0 : 0 ≤ (k:A) := OrderedRing.natCast_nonneg
    grind
  have h0 : 0 < (n:A) := by
    have hh : (0:A) < 1 := OrderedRing.zero_lt_one
    grind
  have he : 3 * (n:A)^2 * E = 3 * (n:A)^2 - 2 * ((n:A)^2-1) * s := by
    apply cancel_positive h0
    have hc := collision n x y s hu hs
    rw [← hp] at hc
    grind
  refine ⟨he, ?_⟩
  have h2 := OrderedRing.mul_nonneg (show 0 ≤ (n:A)-1 by grind) (show 0 ≤ (n:A)+1 by grind)
  have ht := (half_angle_range x y s hu hs).2
  have h3 := OrderedRing.mul_nonneg h2 (show 0 ≤ 1-s by grind)
  grind

end Algebra

end Primorial.Chords

#print axioms Primorial.Chords.decode_encode
#print axioms Primorial.Chords.encode_decode
#print axioms Primorial.Chords.pair_count
#print axioms Primorial.Chords.complete_coefficients
#print axioms Primorial.Chords.no_other_twists
#print axioms Primorial.Chords.telescope
#print axioms Primorial.Chords.weighted
#print axioms Primorial.Chords.moment_coordinates
#print axioms Primorial.Chords.chord_identity
#print axioms Primorial.Chords.collision
#print axioms Primorial.Chords.half_angle_range
#print axioms Primorial.Chords.cancel_positive
#print axioms Primorial.Chords.collision_bound
