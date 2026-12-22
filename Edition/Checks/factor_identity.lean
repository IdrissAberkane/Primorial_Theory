import Std

/-! Algebra of the marked incidence law. A mark is assigned to a site
    before permuting its labels. Each singleton contributes one incidence
    with three equal readings. Each triple contributes three incidences.
    The factor-payoff argument supplies the two inequalities at each mark.
    All identities are kept homogeneous to include empty marks. -/
namespace Primorial.Edition.FactorIdentity

-- Letters within a triple are ordered uniformly by first choosing an
-- incidence, then ordering the two unused labels by a fair coin.
def triples : List (Nat × Nat × Nat) :=
  [(0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)]

example : triples.Nodup ∧ triples.length = 6 ∧
    ((List.range 3).map fun i => (triples.filter (fun t => t.1 == i)).length) =
      [2,2,2] := by decide +kernel

-- Coefficients reconstruct the conditional incidence law. The diagonal
-- contributes one to total mass and nothing to the negative mass.
theorem oneMark (s t a eta v : Rat) (ha : a = s + 3*t)
    (lo : s + 3*t*(1+2*eta) ≤ a*(1+2*v))
    (hi : a*(1+2*v) ≤ s + 3*t*(1+2*eta)) :
    a*v = 3*t*eta := by grind

structure Mark where
  singles : Rat
  triples : Rat
  charge : Rat

def mass (m : Mark) : Rat := m.singles + 3*m.triples

def total (ms : List Mark) : Rat := (ms.map mass).sum
def numTriples (ms : List Mark) : Rat := (ms.map Mark.triples).sum
def charge (ms : List Mark) : Rat :=
  (ms.map fun m => mass m * m.charge).sum

theorem aggregate (ms : List Mark) (eta : Rat)
    (h : ∀ m ∈ ms, mass m * m.charge = 3*m.triples*eta) :
    charge ms = 3*numTriples ms*eta := by
  induction ms with
  | nil => simp [charge, numTriples]
  | cons m ms ih =>
    have step := h m (by simp)
    have rest := ih (fun z hz => h z (by simp [hz]))
    simp only [charge, numTriples, List.map_cons, List.sum_cons] at *
    grind

-- n is the population, a its first incidence count, and t the twins.
-- e is the least negative mass for a separated triple law (naming
-- the extension length separately in the book). The factor e is kept
-- on both sides. No division at zero is used.
theorem conserved (n a t s b e w : Rat) (hn : n = t+s+b)
    (ha : a = s+3*b) (hw : w = 3*b*e) :
    3*t*e = 3*(n-a)*e + 2*w := by grind

-- With e>0 and nonnegative t, strict excess at zero is precisely
-- strict positivity of the same marked quantity.
theorem strict (n a t e w : Rat) (he : 0 < e)
    (ht : 0 ≤ t) (hid : 3*t*e = 3*(n-a)*e+2*w) :
    0 < t ↔ 0 < 3*(n-a)*e+2*w := by
  constructor
  · intro h
    have q := Rat.mul_pos h he
    grind
  · intro h
    by_cases h0 : t = 0
    · grind
    · grind

-- A positive unmarked expression suffices. Equality of marked and
-- unmarked charges is not assumed.
theorem forget (n a t e w u : Rat)
    (hid : 3*t*e = 3*(n-a)*e+2*w) (h : u ≤ w) :
    3*(n-a)*e+2*u ≤ 3*t*e := by grind

-- Deleting all sites struck at one more prime leaves the marked
-- expression invariant. ds and db are the lost singletons and triples.
theorem strike (n a w ds db e : Rat) :
    3*((n-ds-db)-(a-ds-3*db))*e + 2*(w-3*db*e) =
    3*(n-a)*e + 2*w := by grind

-- At A=0 the charge is defined as zero without forming an incidence law.
theorem empty (n t s b : Rat) (hs : 0 ≤ s) (hb : 0 ≤ b)
    (ha : s+3*b = 0) (hn : n = t+s+b) : n = t ∧ b = 0 ∧ s = 0 := by
  grind

end Primorial.Edition.FactorIdentity
