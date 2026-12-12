import Std

/-!
CH01. Denominator-cleared conservation on one fibre of arbitrary size.
All counts in the quadratic and boundary identities are signed integers.
For entropy we track the coefficient of each formal logarithm separately.
-/

namespace Primorial.Refinement

/-- New prime and deeper digit use exactly the same unique child address. -/
theorem unique_child (D r n : Nat) (hD : 0 < D) (hr : 0 < r) :
    ∃ j, j < r ∧ n % (D*r) = n % D + j*D ∧
      ∀ k, n % (D*r) = n % D + k*D → k = j := by
  have hj : n % (D*r) = n % D + (n / D % r)*D := by
    rw [Nat.mod_mul, Nat.mul_comm D (n / D % r)]
  refine ⟨n / D % r, Nat.mod_lt _ hr, hj, ?_⟩
  intro k hk
  exact Nat.eq_of_mul_eq_mul_right hD (Nat.add_left_cancel (hk.symm.trans hj))

/-- Projection preserves multiplicities for any finite list of observations. -/
theorem projected_count (D r a : Nat) (xs : List Nat) :
    ((xs.map (· % (D*r))).map (· % D)).count a =
      (xs.map (· % D)).count a := by
  simp [List.map_map, Function.comp_def, Nat.mod_mul_right_mod]

/-- Every integer-valued test on a path sees only its two endpoints. -/
theorem signed_boundary (f : Nat → Int) (L : Nat) :
    ((List.range L).map fun t => f (t + 1) - f t).sum = f L - f 0 := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [List.range_succ, List.map_append, List.sum_append, ih]
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil]
    omega

def affine (a b : Int) (xs : List Int) : List Int :=
  xs.map fun x => a*x + b

def squares (xs : List Int) : Int :=
  (xs.map fun x => x*x).sum

theorem affine_sum (a b : Int) (xs : List Int) :
    (affine a b xs).sum = a * xs.sum + b * xs.length := by
  induction xs with
  | nil => simp [affine]
  | cons x xs ih =>
    simp only [affine, List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add,
               Int.natCast_one] at *
    rw [ih]
    grind

theorem affine_squares (a b : Int) (xs : List Int) :
    squares (affine a b xs) =
      a*a*squares xs + 2*a*b*xs.sum + b*b*xs.length := by
  induction xs with
  | nil => simp [squares, affine]
  | cons x xs ih =>
    simp only [squares, affine, List.map_cons, List.sum_cons, List.length_cons,
               Int.natCast_add, Int.natCast_one] at *
    rw [ih]
    grind

/-- Child charge Dr x − L is the inherited charge plus a centred increment. -/
theorem charge_point (D r L N x : Int) :
    D*r*x - L = (D*N - L) + D*(r*x - N) := by
  grind

/-- Scaled signed charges add to r times the scaled parent charge. -/
theorem charge_sum (D L : Int) (xs : List Int) :
    (affine (D * xs.length) (-L) xs).sum =
      (xs.length : Int) * (D * xs.sum - L) := by
  rw [affine_sum]
  grind

/-- The sum of squared child charges is inherited energy plus new energy. -/
theorem energy_split (D L : Int) (xs : List Int) :
    squares (affine (D * xs.length) (-L) xs) =
      (xs.length : Int) * (D * xs.sum - L)^2 +
      D^2 * squares (affine xs.length (-xs.sum) xs) := by
  rw [affine_squares, affine_squares]
  grind

/-- Each pair records (mass after a symmetry, mass before). -/
def defect (pairs : List (Int × Int)) : List Int :=
  pairs.map fun p => p.1 - p.2

theorem defect_sum (pairs : List (Int × Int)) :
    (defect pairs).sum = (pairs.map Prod.fst).sum - (pairs.map Prod.snd).sum := by
  induction pairs with
  | nil => simp [defect]
  | cons p pairs ih =>
    simp only [defect, List.map_cons, List.sum_cons] at *
    omega

/-- The same orthogonal split holds for signed symmetry defects. -/
theorem symmetry_split (pairs : List (Int × Int)) :
    let r : Int := pairs.length
    let B := (pairs.map Prod.fst).sum - (pairs.map Prod.snd).sum
    r^2 * squares (defect pairs) =
      r * B^2 + squares (affine r (-B) (defect pairs)) := by
  dsimp only
  rw [affine_squares, defect_sum]
  have h : (defect pairs).length = pairs.length := by simp [defect]
  rw [h]
  grind

/-- If s of r cells have m+1 and the others have m, the two squared
    residuals have aggregate r s (r-s) after clearing denominators. -/
theorem interval_increment (r m s : Int) :
    s * (r*(m+1) - (r*m + s))^2 + (r-s) * (r*m - (r*m + s))^2 =
      r*s*(r-s) := by
  grind

/-- Unnormalised entropy with a formal integer-valued table for log. -/
def information (f : Nat → Int) (W : Nat) (xs : List Nat) : Int :=
  (xs.map fun (x : Nat) => (x : Int) * (f W - f x)).sum

theorem change_base (f : Nat → Int) (W N : Nat) (xs : List Nat) :
    information f W xs =
      (xs.sum : Int) * (f W - f N) + information f N xs := by
  induction xs with
  | nil => simp [information]
  | cons x xs ih =>
    simp only [information, List.map_cons, List.sum_cons, Int.natCast_add] at *
    rw [ih]
    grind

/-- For each k, take f to be the indicator of k. This proves equality of
    the coefficients of log k in the entropy chain rule. -/
theorem entropy_split (f : Nat → Int) (W : Nat) (xs : List Nat) :
    information f W xs =
      (xs.sum : Int) * (f W - f xs.sum) + information f xs.sum xs :=
  change_base f W xs.sum xs

def bins (L D r a : Nat) : List Int :=
  (List.range r).map fun j =>
    ((List.range L).filter fun n => n % (D*r) == a + j*D).length

/-- The interval [0,5) split from modulo 2 to modulo 4. -/
theorem interval_fibres :
    bins 5 2 2 0 = [2,1] ∧ bins 5 2 2 1 = [1,1] ∧
    squares (affine 4 (-5) (bins 5 2 2 0)) = 10 ∧
    squares (affine 4 (-5) (bins 5 2 2 1)) = 2 := by
  decide

end Primorial.Refinement

#print axioms Primorial.Refinement.unique_child
#print axioms Primorial.Refinement.projected_count
#print axioms Primorial.Refinement.signed_boundary
#print axioms Primorial.Refinement.affine_sum
#print axioms Primorial.Refinement.affine_squares
#print axioms Primorial.Refinement.charge_point
#print axioms Primorial.Refinement.charge_sum
#print axioms Primorial.Refinement.energy_split
#print axioms Primorial.Refinement.defect_sum
#print axioms Primorial.Refinement.symmetry_split
#print axioms Primorial.Refinement.interval_increment
#print axioms Primorial.Refinement.change_base
#print axioms Primorial.Refinement.entropy_split
#print axioms Primorial.Refinement.interval_fibres
