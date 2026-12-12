import Std

/-!
CH01.THM002. The one-coordinate identity for alternating contrasts.
Index pairs are unordered. Repeated entries retain their multiplicity.
-/

namespace Primorial.Contrasts

def squares (xs : List Int) : Int :=
  (xs.map fun x => x^2).sum

/-- The contribution from all pairs with first entry x and a later entry y. -/
def fromHead (x : Int) (xs : List Int) : Int :=
  (xs.map fun y => (x - y)^2).sum

/-- Sum over all pairs of positions i < j, each used exactly once. -/
def pairEnergy : List Int → Int
  | [] => 0
  | x :: xs => fromHead x xs + pairEnergy xs

theorem from_head (x : Int) (xs : List Int) :
    fromHead x xs =
      (xs.length : Int) * x^2 - 2*x*xs.sum + squares xs := by
  induction xs with
  | nil => simp [fromHead, squares]
  | cons y ys ih =>
    simp only [fromHead, squares, List.map_cons, List.sum_cons,
               List.length_cons, Int.natCast_add, Int.natCast_one] at *
    rw [ih]
    grind

theorem pair_identity (xs : List Int) :
    pairEnergy xs = (xs.length : Int) * squares xs - xs.sum^2 := by
  induction xs with
  | nil => simp [pairEnergy, squares]
  | cons x xs ih =>
    rw [pairEnergy, from_head, ih]
    simp only [squares, List.length_cons, Int.natCast_add, Int.natCast_one,
               List.map_cons, List.sum_cons]
    grind

/-- An item is a column (upper count, lower count) in a two-row table. -/
def contrasts (columns : List (Int × Int)) : List Int :=
  columns.map fun c => c.1 - c.2

/-- Alternating four-corner differences are pair differences of row contrasts. -/
theorem two_rows (columns : List (Int × Int)) :
    pairEnergy (contrasts columns) =
      (columns.length : Int) * squares (contrasts columns) -
      ((columns.map Prod.fst).sum - (columns.map Prod.snd).sum)^2 := by
  have h : (contrasts columns).sum =
      (columns.map Prod.fst).sum - (columns.map Prod.snd).sum := by
    induction columns with
    | nil => simp [contrasts]
    | cons c cs ih =>
      simp only [contrasts, List.map_cons, List.sum_cons] at *
      omega
  rw [pair_identity, h]
  simp only [contrasts, List.length_map]

/-- At p=5, enumerate the interval 6,...,25. Index each parent by the
    offset of its first member from 6, and the children by quotient t. -/
def quotients (a : Nat) : List Nat :=
  (((List.range 20).map (· + 6)).filter fun n => (n - 6) % 5 == a).map
    fun n => (n - 6) / 5

def cell (ts : List Nat) (i j : Nat) : Int :=
  ((ts.filter fun t => t % 2 == i && t % 3 == j).length : Int)

def table (ts : List Nat) : List (Int × Int) :=
  (List.range 3).map fun j => (cell ts 0 j, cell ts 1 j)

theorem legendre_fibres :
    (List.range 5).map quotients = List.replicate 5 [0,1,2,3] := by
  decide

theorem legendre_contrasts :
    let cs := table [0,1,2,3]
    cs = [(1,1),(0,1),(1,0)] ∧
    contrasts cs = [0,-1,1] ∧
    fromHead 0 [-1,1] = 2 ∧ fromHead (-1) [1] = 4 ∧
    pairEnergy (contrasts cs) = 6 := by
  decide

end Primorial.Contrasts

#print axioms Primorial.Contrasts.from_head
#print axioms Primorial.Contrasts.pair_identity
#print axioms Primorial.Contrasts.two_rows
#print axioms Primorial.Contrasts.legendre_fibres
#print axioms Primorial.Contrasts.legendre_contrasts
