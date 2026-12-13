import Std

/-! Chapter 13. After clearing denominators the squared norms in the
    finite examples are integers. The identities also allow signed entries.
    The two transforms invert in arbitrary dimension and arbitrary depth. -/
namespace Primorial.NoetherCube

section Energy

variable {X : Type} (sq : X → Int)

/-- An abstract energy-preserving split, for example along one coordinate. -/
structure Cut where
  fixed : X → X
  centred : X → X
  lawful : ∀ v, sq (fixed v) + sq (centred v) = sq v

def sectors : List (Cut sq) → X → List X
  | [], v => [v]
  | c :: cs, v => sectors cs (c.fixed v) ++ sectors cs (c.centred v)

theorem number_of_sectors (cs : List (Cut sq)) (v : X) :
    (sectors sq cs v).length = 2 ^ cs.length := by
  induction cs generalizing v with
  | nil => simp [sectors]
  | cons c cs ih =>
    simp only [sectors, List.length_append, List.length_cons, ih, Nat.pow_succ]
    omega

theorem sector_energy (cs : List (Cut sq)) (v : X) :
    ((sectors sq cs v).map sq).sum = sq v := by
  induction cs generalizing v with
  | nil => simp [sectors]
  | cons c cs ih =>
    rw [sectors, List.map_append, List.sum_append, ih, ih, c.lawful]

def dot (xs : List (Int × Int)) := (xs.map (fun p => p.1 * p.2)).sum

def combined (xs : List (Int × Int)) :=
  (xs.map (fun p => (p.1 + p.2)^2)).sum

def separate (xs : List (Int × Int)) :=
  (xs.map (fun p => p.1^2 + p.2^2)).sum

theorem cross_term (xs : List (Int × Int)) :
    combined xs = separate xs + 2 * dot xs := by
  induction xs with
  | nil => simp [combined, separate, dot]
  | cons a xs ih =>
    unfold combined separate dot at *
    simp only [List.map_cons, List.sum_cons]
    grind

theorem orthogonal_split (xs : List (Int × Int)) (h : dot xs = 0) :
    combined xs = separate xs := by rw [cross_term, h]; simp

end Energy

/-- Scalar values indexed by all subsets of n labelled axes. -/
inductive Cube : Nat → Type
  | tip : Int → Cube 0
  | node {n : Nat} : Cube n → Cube n → Cube (n+1)

namespace Cube

def pairwise (op : Int → Int → Int) : {n : Nat} → Cube n → Cube n → Cube n
  | _, tip a, tip b => tip (op a b)
  | _, node a b, node c d => node (pairwise op a c) (pairwise op b d)

def plus {n : Nat} := @pairwise (· + ·) n
def minus {n : Nat} := @pairwise (· - ·) n

theorem undo_pair {n : Nat} (a b : Cube n) :
    minus (plus a b) b = a := by
  induction a with
  | tip x => cases b; simp [minus, plus, pairwise]
  | node p q ip iq =>
    cases b
    unfold minus plus at *
    simp only [pairwise, ip, iq]

theorem redo_pair {n : Nat} (a b : Cube n) :
    plus (minus a b) b = a := by
  induction a with
  | tip x => cases b; simp [minus, plus, pairwise]
  | node p q ip iq =>
    cases b
    unfold minus plus at *
    simp only [pairwise, ip, iq]

/-- At each axis, the left test omits the axis and sums both energies.
    The right test requires the axis and sees only its active branch. -/
def upper : {n : Nat} → Cube n → Cube n
  | _, tip e => tip e
  | _, node a b => node (plus (upper a) (upper b)) (upper b)

def recover : {n : Nat} → Cube n → Cube n
  | _, tip e => tip e
  | _, node a b => node (recover (minus a b)) (recover b)

theorem recover_upper {n : Nat} (e : Cube n) : recover (upper e) = e := by
  induction e with
  | tip x => rfl
  | node a b ia ib => rw [upper, recover, undo_pair, ia, ib]

theorem upper_recover {n : Nat} (m : Cube n) : upper (recover m) = m := by
  induction n with
  | zero => cases m; rfl
  | succ n ih =>
    cases m with
    | node a b => rw [recover, upper, ih, ih, redo_pair]

end Cube

def norm2 (xs : List Int) := (xs.map (fun x => x*x)).sum

def row (x : Int) (ys : List Int) := (ys.map (fun y => (x-y)^2)).sum

def across (xs ys : List Int) := (xs.map (fun x => row x ys)).sum

theorem row_energy (x : Int) (ys : List Int) :
    row x ys = ys.length * x*x + norm2 ys - 2*x*ys.sum := by
  induction ys with
  | nil => simp [row, norm2]
  | cons a ys ih =>
    unfold row norm2 at *
    simp only [List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add,
               Int.natCast_one]
    grind

theorem ordered_pairs (xs ys : List Int) :
    across xs ys = ys.length * norm2 xs + xs.length * norm2 ys - 2*xs.sum*ys.sum := by
  induction xs with
  | nil => simp [across, norm2]
  | cons a xs ih =>
    unfold across at *
    simp only [List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add,
               Int.natCast_one]
    rw [ih, row_energy]
    unfold norm2
    simp only [List.map_cons, List.sum_cons]
    grind

theorem all_shifts (xs : List Int) :
    across xs xs = 2 * (xs.length * norm2 xs - xs.sum^2) := by
  rw [ordered_pairs]
  grind

theorem triangle (a b : Int) : (a+b).natAbs ≤ a.natAbs + b.natAbs := by omega

theorem tv_telescope (xs : List Int) :
    xs.sum.natAbs ≤ (xs.map Int.natAbs).sum := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    rw [List.sum_cons, List.map_cons, List.sum_cons]
    exact Nat.le_trans (triangle x xs.sum) (Nat.add_le_add_left ih _)

theorem counted_orders (xs : List (Int × Int)) (lo hi : Int)
    (bounds : ∀ p ∈ xs, lo * p.2 ≤ p.1 * p.2 ∧ p.1 * p.2 ≤ hi * p.2) :
    lo * (xs.map Prod.snd).sum ≤ dot xs ∧ dot xs ≤ hi * (xs.map Prod.snd).sum := by
  induction xs with
  | nil => simp [dot]
  | cons a xs ih =>
    have t := bounds a (by simp)
    have h := ih (fun p hp => bounds p (by simp [hp]))
    unfold dot at *
    simp only [List.map_cons, List.sum_cons, Int.mul_add]
    omega

/-- A chain of conductors. The first entry is the trivial character. -/
def tails : List Int → List Int
  | [] => []
  | a :: xs => (a + xs.sum) :: tails xs

def layers : List Int → List Int
  | [] => []
  | [a] => [a]
  | a :: b :: xs => (a-b) :: layers (b :: xs)

theorem exact_layers (es : List Int) : layers (tails es) = es := by
  induction es with
  | nil => rfl
  | cons e es ih =>
    cases es with
    | nil => simp [tails, layers]
    | cons a xs =>
      rw [tails, tails, layers]
      rw [tails] at ih
      rw [ih, List.sum_cons, Int.add_sub_cancel]

theorem three_prime_energy : 2*2*4*15 = 8*30 := by decide
theorem two_depths : layers [4,2] = [2,2] := by decide

end Primorial.NoetherCube

#print axioms Primorial.NoetherCube.number_of_sectors
#print axioms Primorial.NoetherCube.sector_energy
#print axioms Primorial.NoetherCube.cross_term
#print axioms Primorial.NoetherCube.orthogonal_split
#print axioms Primorial.NoetherCube.Cube.undo_pair
#print axioms Primorial.NoetherCube.Cube.redo_pair
#print axioms Primorial.NoetherCube.Cube.recover_upper
#print axioms Primorial.NoetherCube.Cube.upper_recover
#print axioms Primorial.NoetherCube.row_energy
#print axioms Primorial.NoetherCube.ordered_pairs
#print axioms Primorial.NoetherCube.all_shifts
#print axioms Primorial.NoetherCube.triangle
#print axioms Primorial.NoetherCube.tv_telescope
#print axioms Primorial.NoetherCube.counted_orders
#print axioms Primorial.NoetherCube.exact_layers
#print axioms Primorial.NoetherCube.three_prime_energy
#print axioms Primorial.NoetherCube.two_depths
