import Std

/-!
CH04 · Row energy for orthogonal extensions (ARC §04, CH01.LEM003).
Finite sums are unnormalised. Complex conjugation enters through three
algebraic laws. The column inner products are hypotheses.
-/

namespace Primorial.Redistribution

open Lean.Grind
attribute [local instance] Lean.Grind.Semiring.natCast

section Sums

variable {R I J : Type} [CommRing R]

def total (is : List I) (f : I → R) := (is.map f).sum

theorem total_cons (i : I) (is : List I) (f : I → R) :
    total (i :: is) f = f i + total is f := by
  simp only [total, List.map_cons, List.sum_cons]

theorem total_eq {is : List I} {f g : I → R} (h : ∀ i ∈ is, f i = g i) :
    total is f = total is g :=
  congrArg List.sum (List.map_congr_left h)

theorem total_zero (is : List I) : total is (fun _ => (0 : R)) = 0 := by
  induction is with
  | nil => rfl
  | cons i is ih => rw [total_cons, ih]; grind

theorem total_add (is : List I) (f g : I → R) :
    total is (fun i => f i + g i) = total is f + total is g := by
  induction is with
  | nil => simp only [total, List.map_nil, List.sum_nil]; grind
  | cons i is ih => rw [total_cons, total_cons, total_cons, ih]; grind

theorem total_mul (is : List I) (f : I → R) (a : R) :
    total is (fun i => f i * a) = total is f * a := by
  induction is with
  | nil => simp only [total, List.map_nil, List.sum_nil]; grind
  | cons i is ih => rw [total_cons, total_cons, ih]; grind

theorem mul_total (is : List I) (a : R) (f : I → R) :
    total is (fun i => a * f i) = a * total is f := by
  induction is with
  | nil => simp only [total, List.map_nil, List.sum_nil]; grind
  | cons i is ih => rw [total_cons, total_cons, ih]; grind

theorem total_swap (is : List I) (js : List J) (f : I → J → R) :
    total is (fun i => total js (f i)) = total js (fun j => total is (fun i => f i j)) := by
  induction is with
  | nil => simp only [total, List.map_nil, List.sum_nil]; exact (total_zero js).symm
  | cons i is ih => simp only [total_cons, ih, total_add]

theorem total_append (is js : List I) (f : I → R) :
    total (is ++ js) f = total is f + total js f := by
  induction is with
  | nil => simp only [List.nil_append, total, List.map_nil, List.sum_nil]; grind
  | cons i is ih => rw [List.cons_append, total_cons, total_cons, ih]; grind

theorem total_constant {is : List I} {f : I → R} {b : R} (h : ∀ i ∈ is, f i = b) :
    total is f = (is.length : R) * b := by
  induction is with
  | nil => simp only [total, List.map_nil, List.sum_nil, List.length_nil, Semiring.natCast_zero]; grind
  | cons i is ih =>
    rw [total_cons, h i (by simp), ih (fun j hj => h j (by simp [hj])),
        List.length_cons, Semiring.natCast_succ]
    grind

theorem total_delta [DecidableEq I] {is : List I} {i : I} (d : is.Nodup) (hi : i ∈ is)
    (a : R) (f : I → R) :
    total is (fun j => (if i = j then a else 0) * f j) = a * f i := by
  induction is with
  | nil => simp at hi
  | cons j is ih =>
    obtain ⟨hj, hd⟩ := List.nodup_cons.mp d
    rw [total_cons]
    rcases List.mem_cons.mp hi with rfl | hi
    · have h : total is (fun k => (if i = k then a else 0) * f k) = 0 := by
        refine Eq.trans (total_eq ?_) (total_zero is)
        intro k hk
        have hn : i ≠ k := fun he => hj (he.symm ▸ hk)
        rw [ite_eq_right hn]
        grind
      rw [h, ite_eq_left rfl]
      grind
    · have hn : i ≠ j := fun he => hj (he ▸ hi)
      rw [ite_eq_right hn, ih hd hi]
      grind

end Sums

section Orthogonality

variable {R I J U V : Type} [CommRing R]

structure Conjugation (R : Type) [CommRing R] where
  bar : R → R
  map_zero : bar 0 = 0
  map_add (z w : R) : bar (z + w) = bar z + bar w
  map_mul (z w : R) : bar (z * w) = bar z * bar w

def normSq (b : Conjugation R) (z : R) := z * b.bar z

theorem bar_total (b : Conjugation R) (is : List I) (f : I → R) :
    b.bar (total is f) = total is (fun i => b.bar (f i)) := by
  induction is with
  | nil => exact b.map_zero
  | cons i is ih => rw [total_cons, total_cons, b.map_add, ih]

variable [DecidableEq I] [DecidableEq U]

/-- A rectangular array with orthogonal columns of common squared norm c. -/
structure Frame (b : Conjugation R) (I J : Type) [DecidableEq I] where
  cols : List I
  rows : List J
  c : R
  K : J → I → R
  distinct : cols.Nodup
  orthogonal : ∀ i ∈ cols, ∀ j ∈ cols,
    total rows (fun k => K k i * b.bar (K k j)) = if i = j then c else 0

variable {b : Conjugation R} (A : Frame b I J)

def transform (f : I → R) (k : J) := total A.cols (fun i => A.K k i * f i)

theorem one_column (f : I → R) {i : I} (hi : i ∈ A.cols) :
    total A.rows (fun k => A.K k i * b.bar (transform A f k)) = A.c * b.bar (f i) := by
  let t (k : J) (j : I) := (A.K k i * b.bar (A.K k j)) * b.bar (f j)
  calc
    _ = total A.rows (fun k => total A.cols (t k)) := by
      apply total_eq
      intro k _
      rw [transform, bar_total, ← mul_total]
      apply total_eq
      intro j _
      unfold t
      rw [b.map_mul]
      grind
    _ = total A.cols (fun j => total A.rows (fun k => t k j)) := total_swap _ _ t
    _ = total A.cols (fun j => (if i = j then A.c else 0) * b.bar (f j)) := by
      apply total_eq
      intro j hj
      unfold t
      rw [total_mul, A.orthogonal i hi j hj]
    _ = _ := total_delta A.distinct hi A.c (fun j => b.bar (f j))

theorem parseval (f : I → R) :
    total A.rows (fun k => normSq b (transform A f k)) =
    A.c * total A.cols (fun i => normSq b (f i)) := by
  let t (k : J) (i : I) := (A.K k i * b.bar (transform A f k)) * f i
  calc
    _ = total A.rows (fun k => total A.cols (t k)) := by
      apply total_eq
      intro k _
      unfold normSq
      rw [transform, ← total_mul]
      apply total_eq
      intro i _
      unfold t transform
      grind
    _ = total A.cols (fun i => total A.rows (fun k => t k i)) := total_swap _ _ t
    _ = _ := by
      rw [← mul_total]
      apply total_eq
      intro i hi
      unfold t normSq
      rw [total_mul, one_column A f hi]
      grind

/-- Two independent extensions give the product scaling. -/
theorem tensor_parseval (B : Frame b U V) (f : I → U → R) :
    total A.rows (fun k => total B.rows (fun l =>
      normSq b (transform B (fun u => transform A (fun i => f i u) k) l))) =
      (A.c * B.c) * total A.cols (fun i => total B.cols (fun u => normSq b (f i u))) := by
  simp only [parseval, mul_total]
  rw [total_swap A.rows B.cols (fun k u => normSq b (transform A (fun i => f i u) k))]
  simp only [parseval, mul_total]
  rw [total_swap B.cols A.cols (fun u i => normSq b (f i u))]
  grind

/-- Short and long fibres may have different phases. Only their energies
    within each class enter the output sum. -/
theorem two_lengths (f : I → R) {short long : List I} {p q : R}
    (hs : A.cols = short ++ long)
    (hp : ∀ i ∈ short, normSq b (f i) = p) (hq : ∀ i ∈ long, normSq b (f i) = q) :
    total A.rows (fun k => normSq b (transform A f k)) =
      A.c * ((short.length : R) * p + (long.length : R) * q) := by
  rw [parseval, hs, total_append, total_constant hp, total_constant hq]

theorem complete (f : I → R) {p : R} (hp : ∀ i ∈ A.cols, normSq b (f i) = p)
    (hc : A.c = (A.cols.length : R)) :
    total A.rows (fun k => normSq b (transform A f k)) = A.c^2 * p := by
  rw [parseval, total_constant hp, ← hc]
  grind

end Orthogonality

section Boundary

variable {R : Type} [CommRing R]

/-- Apply the exact length weights to unnormalised fibre energies. -/
def splitEnergy (r : Nat) (f : Nat → R) (L : Nat) :=
  (r:R) * (((r:R) - ((L%r : Nat):R)) * f (L/r) + ((L%r : Nat):R) * f (L/r+1))

theorem row_split {I J : Type} [DecidableEq I] {b : Conjugation R} (A : Frame b I J)
    (f : I → R) (p : Nat → R) {r L : Nat} {short long : List I}
    (hc : A.c = (r:R)) (hs : A.cols = short ++ long)
    (hn : short.length + long.length = r) (hj : long.length = L%r)
    (hp : ∀ i ∈ short, normSq b (f i) = p (L/r))
    (hq : ∀ i ∈ long, normSq b (f i) = p (L/r+1)) :
    total A.rows (fun k => normSq b (transform A f k)) = splitEnergy r p L := by
  have he := congrArg (fun n : Nat => (n:R)) hn
  simp only [Semiring.natCast_add, hj] at he
  rw [two_lengths A f hs hp hq, hc, hj, splitEnergy]
  grind

theorem split_at {r m j : Nat} (hr : 0 < r) (hj : j ≤ r) (f : Nat → R) :
    splitEnergy r f (r*m + j) = (r:R) * (((r:R)-(j:R)) * f m + (j:R) * f (m+1)) := by
  unfold splitEnergy
  rcases Nat.eq_or_lt_of_le hj with h | h
  · subst j
    rw [Nat.mul_add_div hr, Nat.mul_add_mod, Nat.div_self hr, Nat.mod_self,
        Semiring.natCast_zero]
    grind
  · rw [Nat.mul_add_div hr, Nat.mul_add_mod, Nat.div_eq_of_lt h, Nat.mod_eq_of_lt h,
        Nat.add_zero]

theorem full_blocks {r : Nat} (hr : 0 < r) (m : Nat) (f : Nat → R) :
    splitEnergy r f (r*m) = (r:R)^2 * f m := by
  have he := split_at (m := m) hr (Nat.zero_le r) f
  rw [Nat.add_zero, Semiring.natCast_zero] at he
  rw [he]
  grind

/-- Two incomplete splits agree with a single split at the product radix,
    including the carry k+1 = s. -/
theorem product_split {r s : Nat} (hr : 0 < r) (hs : 0 < s) (f : Nat → R) (L : Nat) :
    splitEnergy r (splitEnergy s f) L = splitEnergy (r*s) f L := by
  let j := L % r
  let k := (L/r) % s
  let m := (L/r)/s
  have hj : j < r := Nat.mod_lt _ hr
  have hk : k < s := Nat.mod_lt _ hs
  have he : L = r*(s*m+k) + j := by
    unfold m k j
    rw [Nat.div_add_mod, Nat.div_add_mod]
  have hw : r*(s*m+k) + j = (r*s)*m + (r*k+j) := by grind
  have hd : r*k+j ≤ r*s := by
    have hh := Nat.mul_le_mul_left r (Nat.succ_le_of_lt hk)
    rw [Nat.mul_succ] at hh
    omega
  rw [he, split_at hr (Nat.le_of_lt hj), split_at hs (Nat.le_of_lt hk),
      Nat.add_assoc (s*m) k 1, split_at hs (Nat.succ_le_of_lt hk),
      hw, split_at (Nat.mul_pos hr hs) hd]
  simp only [Semiring.natCast_mul, Semiring.natCast_add]
  grind

end Boundary

/-- Exact numerator of the trivial-character row energy. -/
theorem length_identity (r m j : Nat) (hj : j ≤ r) :
    r * ((r-j)*m^2 + j*(m+1)^2) = (r*m+j)^2 + j*(r-j) := by
  have hh : r = r-j+j := by omega
  generalize he : r-j = d at *
  rw [hh]
  grind

theorem incomplete {r : Nat} (hr : 0 < r) (L : Nat) :
    let m := L / r
    let j := L % r
    r * ((r-j)*m^2 + j*(m+1)^2) = L^2 + j*(r-j) := by
  have he := length_identity r (L/r) (L%r) (Nat.le_of_lt (Nat.mod_lt _ hr))
  rw [Nat.div_add_mod] at he
  exact he

theorem quarter (r j : Nat) (hj : j ≤ r) : 4*j*(r-j) ≤ r^2 := by
  obtain ⟨d,hd⟩ := Nat.exists_eq_add_of_le hj
  rw [hd, Nat.add_sub_cancel_left]
  have h := Int.sq_nonneg ((j:Int) - (d:Int))
  have hh : ((j:Int) - (d:Int))^2 = (↑((j+d)^2) : Int) - ↑(4*j*d) := by
    simp [Int.natCast_pow]
    grind
  rw [hh] at h
  omega

theorem boundary_bound {r : Nat} (hr : 0 < r) (L : Nat) :
    let m := L / r
    let j := L % r
    4 * (r * ((r-j)*m^2 + j*(m+1)^2)) ≤ 4*L^2 + r^2 := by
  dsimp only
  rw [incomplete hr L, Nat.mul_add, ← Nat.mul_assoc 4 (L%r)]
  exact Nat.add_le_add_left (quarter r (L%r) (Nat.le_of_lt (Nat.mod_lt _ hr))) _

end Primorial.Redistribution

#print axioms Primorial.Redistribution.total_cons
#print axioms Primorial.Redistribution.total_eq
#print axioms Primorial.Redistribution.total_zero
#print axioms Primorial.Redistribution.total_add
#print axioms Primorial.Redistribution.total_mul
#print axioms Primorial.Redistribution.mul_total
#print axioms Primorial.Redistribution.total_swap
#print axioms Primorial.Redistribution.total_append
#print axioms Primorial.Redistribution.total_constant
#print axioms Primorial.Redistribution.total_delta
#print axioms Primorial.Redistribution.bar_total
#print axioms Primorial.Redistribution.one_column
#print axioms Primorial.Redistribution.parseval
#print axioms Primorial.Redistribution.tensor_parseval
#print axioms Primorial.Redistribution.two_lengths
#print axioms Primorial.Redistribution.complete
#print axioms Primorial.Redistribution.row_split
#print axioms Primorial.Redistribution.split_at
#print axioms Primorial.Redistribution.full_blocks
#print axioms Primorial.Redistribution.product_split
#print axioms Primorial.Redistribution.length_identity
#print axioms Primorial.Redistribution.incomplete
#print axioms Primorial.Redistribution.quarter
#print axioms Primorial.Redistribution.boundary_bound
