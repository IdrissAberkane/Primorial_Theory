import Std

/-! Marginal projection for an arbitrary pair of finite reply laws.
    The two columns of xs give unnormalized masses for μ and ν.
    Divide both sums by twice the product of the column totals. -/
namespace Primorial.Edition.BiasedReplies

abbrev Pair := Nat × Nat

def gap (x y : Nat) := (x-y)+(y-x)

def row (x : Pair) (xs : List Pair) :=
  (xs.map fun y => gap (x.1*y.2) (x.2*y.1)).sum

def center (x : Pair) (xs : List Pair) :=
  gap (x.1*(xs.map Prod.snd).sum) (x.2*(xs.map Prod.fst).sum)

theorem projection (x : Pair) (xs : List Pair) :
    center x xs ≤ row x xs := by
  induction xs with
  | nil => simp [center, row, gap]
  | cons y ys ih =>
    simp only [center, row, gap, List.map_cons, List.sum_cons, Nat.mul_add] at *
    omega

theorem total (xs ys : List Pair) :
    (ys.map fun x => center x xs).sum ≤ (ys.map fun x => row x xs).sum := by
  induction ys with
  | nil => simp
  | cons y ys ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add (projection y xs) ih

-- First read the negative square at three. A zero there selects five
-- next. Otherwise read seven before five. Each list entry is one root.
def roots := (List.range 105).filter fun u =>
  [19,20,21].all fun j => Nat.gcd (u*u+j) 105 > 1

def answer (q u : Nat) := (q-u*u%q)%q

def cost (q : Nat) (us : List Nat) : Nat :=
  let counts := (List.range q).map fun a =>
    ((us.filter fun u => answer q u == a).length,
     ((List.range q).filter fun v => answer q v == a).length)
  (105/q)^2 * (counts.map fun x => row x counts).sum

def branch (a q r : Nat) : Nat :=
  let xs := roots.filter fun u => answer 3 u == a
  cost q xs + ((List.range q).map fun b =>
    cost r (xs.filter fun u => answer q u == b)).sum

-- With weights 3/q, clearing 2*18*105² yields three times the sum.
set_option maxHeartbeats 1500000 in
example : roots.length = 18 ∧
    3*(cost 3 roots + branch 0 5 7 + branch 2 7 5)*1225 =
      717*(2*18*105^2) := by decide +kernel

-- At a small exchange budget B, I > 4B and e-1 < 2 give I-(e-1)B > 2B.
theorem charge (i b t : Rat) (h : 4*b < i) (hb : 0 ≤ b) (ht : t ≤ 2) :
    2*b < i-t*b := by
  have z := Rat.mul_nonneg (show 0 ≤ 2-t by grind) hb
  grind

end Primorial.Edition.BiasedReplies
