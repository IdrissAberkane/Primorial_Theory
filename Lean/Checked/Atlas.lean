import Std

/-!
CH03 · The Diophantine atlas.  ARC §11, GEN.P18 and the CH01 affine laws.
All equations use integers. Execution tests the intermediate integer equations.
Carrier restrictions, pruning and address costs belong to the chosen arithmetic.
-/

namespace Primorial.Atlas

/-- An affine letter or composite, written D y = M x - d. -/
structure Aff where
  M : Int
  d : Int
  D : Int

def maps (a : Aff) (x y : Int) : Prop := a.D * y = a.M * x - a.d

/-- First a, then b. -/
def chain (a b : Aff) : Aff :=
  ⟨b.M * a.M, b.M * a.d + a.D * b.d, a.D * b.D⟩

def aggregate : List Aff → Aff
  | [] => ⟨1, 0, 1⟩
  | a :: w => chain a (aggregate w)

def runs : List Aff → Int → Int → Prop
  | [], x, y => x = y
  | a :: w, x, y => ∃ z, maps a x z ∧ runs w z y

/-- A sufficient condition for recovering every intermediate integer. -/
def separated : List Aff → Prop
  | [] => True
  | a :: w => a.D ≠ 0 ∧ a.D.natAbs.Coprime (aggregate w).M.natAbs ∧ separated w

theorem chain_sound (a b : Aff) (x z y : Int)
    (ha : maps a x z) (hb : maps b z y) : maps (chain a b) x y := by
  simp only [maps, chain] at *
  grind

theorem chain_split (a b : Aff) (x y : Int) (hd : a.D ≠ 0)
    (hu : a.D.natAbs.Coprime b.M.natAbs) (h : maps (chain a b) x y) :
    ∃ z, maps a x z ∧ maps b z y := by
  simp only [maps, chain] at *
  have div : a.D ∣ b.M * (a.M * x - a.d) := ⟨b.D * y + b.d, by grind⟩
  have dv : a.D ∣ a.M * x - a.d := by
    apply Int.natAbs_dvd_natAbs.mp
    have hh := Int.natAbs_dvd_natAbs.mpr div
    rw [Int.natAbs_mul] at hh
    exact hu.dvd_of_dvd_mul_left hh
  obtain ⟨z, hz⟩ := dv
  refine ⟨z, hz.symm, Int.eq_of_mul_eq_mul_left hd ?_⟩
  grind

theorem word_sound (w : List Aff) (x y : Int) (h : runs w x y) :
    maps (aggregate w) x y := by
  induction w generalizing x with
  | nil => simp only [runs] at h; simp [maps, aggregate, h]
  | cons a w ih =>
    obtain ⟨z, ha, hw⟩ := h
    exact chain_sound a (aggregate w) x z y ha (ih z hw)

theorem word_iff (w : List Aff) (x y : Int) (hs : separated w) :
    runs w x y ↔ maps (aggregate w) x y := by
  refine ⟨word_sound w x y, ?_⟩
  induction w generalizing x with
  | nil => simp [runs, maps, aggregate, eq_comm]
  | cons a w ih =>
    obtain ⟨hd, hu, hw⟩ := hs
    intro h
    obtain ⟨z, ha, hb⟩ := chain_split a (aggregate w) x y hd hu h
    exact ⟨z, ha, ih z hw hb⟩

/-- A final integral value can conceal an illegal half-integer prefix. -/
theorem hidden_half :
    let w : List Aff := [⟨1, 0, 2⟩, ⟨2, 0, 1⟩]
    maps (aggregate w) 1 1 ∧ ¬ runs w 1 1 := by
  simp [maps, aggregate, chain, runs]
  omega

def rooted (a : Aff) (u : Int) := a.D * u = a.M - a.d

def delta (a b : Aff) := (a.M - a.d) * b.D - (b.M - b.d) * a.D

theorem rooted_iff (a : Aff) (u : Int) : rooted a u ↔ maps a 1 u := by
  simp [rooted, maps]

theorem determinant (a b : Aff) (u v : Int) (ha : rooted a u) (hb : rooted b v) :
    delta a b = a.D * b.D * (u - v) := by
  unfold rooted at ha hb
  unfold delta
  grind

theorem same_endpoint (a b : Aff) (u v : Int) (ha : rooted a u) (hb : rooted b v)
    (da : a.D ≠ 0) (db : b.D ≠ 0) : delta a b = 0 ↔ u = v := by
  rw [determinant a b u v ha hb]
  constructor
  · intro h
    have hs := Int.eq_of_mul_eq_mul_left (Int.mul_ne_zero da db)
      (show a.D * b.D * (u - v) = a.D * b.D * 0 by simpa using h)
    omega
  · intro h
    simp [h]

/-- An anchor with a known integer endpoint suffices. -/
theorem anchor (a b : Aff) (u : Int) (ha : rooted a u) (da : a.D ≠ 0) :
    delta a b = 0 ↔ rooted b u := by
  unfold rooted at *
  unfold delta
  constructor
  · intro h
    apply Int.eq_of_mul_eq_mul_left da
    grind
  · intro h
    grind

theorem rooted_family (ws : List (List Aff)) (a : Aff) (u : Int)
    (ha : rooted a u) (da : a.D ≠ 0) (hs : ∀ w ∈ ws, separated w) :
    (∀ w ∈ ws, runs w 1 u) ↔ (∀ w ∈ ws, delta a (aggregate w) = 0) := by
  simp only [anchor a _ u ha da, rooted_iff]
  exact ⟨fun h w hw => word_sound w 1 u (h w hw),
    fun h w hw => (word_iff w 1 u (hs w hw)).mpr (h w hw)⟩

/-- A residue of an output with some integral parent. -/
def cylinder (a : Aff) (u : Int) := a.M ∣ a.D * u + a.d

theorem cylinder_iff (a : Aff) (u : Int) :
    cylinder a u ↔ ∃ x, maps a x u := by
  unfold cylinder maps
  constructor
  · rintro ⟨x, hx⟩
    exact ⟨x, by omega⟩
  · rintro ⟨x, hx⟩
    exact ⟨x, by omega⟩

theorem ancestry_class (a : Aff) (u r : Int)
    (hu : a.M.natAbs.Coprime a.D.natAbs) (hr : cylinder a r) :
    cylinder a u ↔ a.M ∣ u - r := by
  unfold cylinder at *
  constructor
  · intro h
    have hd := Int.dvd_sub h hr
    rw [show a.D * u + a.d - (a.D * r + a.d) = a.D * (u - r) by grind] at hd
    have hh := Int.natAbs_dvd_natAbs.mpr hd
    rw [Int.natAbs_mul] at hh
    exact Int.natAbs_dvd_natAbs.mp (hu.dvd_of_dvd_mul_left hh)
  · rintro ⟨k, hk⟩
    obtain ⟨s, hs⟩ := hr
    exact ⟨s + a.D * k, by grind⟩

/-- The Euclidean algorithm gives integer coefficients. -/
theorem bezout (m n : Nat) :
    ∃ s t : Int, (m.gcd n : Int) = m * s + n * t := by
  by_cases hm : m = 0
  · exact ⟨0, 1, by simp [hm]⟩
  · obtain ⟨s, t, h⟩ := bezout (n % m) m
    refine ⟨t - (n : Int) / m * s, s, ?_⟩
    rw [Nat.gcd_rec, h, Int.natCast_emod]
    have hd := Int.emod_add_mul_ediv (n : Int) m
    grind
termination_by m
decreasing_by exact Nat.mod_lt _ (Nat.pos_of_ne_zero hm)

/-- Pairwise compatibility, allowing shared factors in the moduli. -/
theorem pair_crt (m n r s : Int) :
    (∃ u, m ∣ u - r ∧ n ∣ u - s) ↔ (m.gcd n : Int) ∣ r - s := by
  constructor
  · rintro ⟨u, hm, hn⟩
    rw [show r - s = (u - s) - (u - r) by omega]
    exact Int.dvd_sub (Int.dvd_trans (Int.gcd_dvd_right m n) hn)
      (Int.dvd_trans (Int.gcd_dvd_left m n) hm)
  · rintro ⟨k, hk⟩
    obtain ⟨p, q, h⟩ := bezout m.natAbs n.natAbs
    unfold Int.gcd at hk
    rw [h] at hk
    refine ⟨r - (m.natAbs : Int) * p * k, Int.natAbs_dvd.mp ?_, Int.natAbs_dvd.mp ?_⟩
    · exact ⟨-p * k, by grind⟩
    · exact ⟨q * k, by grind⟩

theorem ancestry_pair (a b : Aff) (r s : Int) (ha : cylinder a r) (hb : cylinder b s)
    (ua : a.M.natAbs.Coprime a.D.natAbs) (ub : b.M.natAbs.Coprime b.D.natAbs) :
    (∃ u, cylinder a u ∧ cylinder b u) ↔ (a.M.gcd b.M : Int) ∣ r - s := by
  simp only [ancestry_class a _ r ua ha, ancestry_class b _ s ub hb]
  exact pair_crt a.M b.M r s

/-- A congruence proves equality when the absolute difference is small enough. -/
theorem modular_separation (a b : Aff) (u v m : Int) (ha : rooted a u) (hb : rooted b v)
    (da : a.D ≠ 0) (db : b.D ≠ 0) (bound : (delta a b).natAbs < m.natAbs) :
    m ∣ delta a b ↔ u = v := by
  rw [← same_endpoint a b u v ha hb da db]
  exact ⟨fun h => Int.eq_zero_of_dvd_of_natAbs_lt_natAbs h bound,
    fun h => by rw [h]; exact Int.dvd_zero _⟩

#print axioms chain_sound
#print axioms chain_split
#print axioms word_sound
#print axioms word_iff
#print axioms hidden_half
#print axioms rooted_iff
#print axioms determinant
#print axioms same_endpoint
#print axioms anchor
#print axioms rooted_family
#print axioms cylinder_iff
#print axioms ancestry_class
#print axioms bezout
#print axioms pair_crt
#print axioms ancestry_pair
#print axioms modular_separation

end Primorial.Atlas
