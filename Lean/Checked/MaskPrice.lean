import Std

/-! Chapter 18, Part A. Directed changes, signed folding and binary masks. -/
namespace Primorial.MaskPrice

def mag (a : Int) := if a < 0 then -a else a

def fall (x y : Int) := max (x-y) 0

def descent (x y : Int) : Int := if x > y then 1 else 0

theorem collect (x y : Int) : descent x y * (x-y) = fall x y := by
  unfold descent fall
  split <;> simp <;> omega

theorem half_jump (x y : Int) :
    2 * fall x y = mag (x-y) + x-y := by
  unfold fall mag
  split <;> omega

theorem bit_diff (x y u v : Int) :
    mag (descent x y - descent u v) ≤ 1 := by
  unfold mag descent
  split <;> split <;> split <;> decide

theorem abel (x y p q : Int) :
    (p-q)*x = p*(x-y) + p*y - q*x := by grind

theorem centre (p lo hi : Int) (hp : lo ≤ p ∧ p ≤ hi) :
    mag (2*p-lo-hi) ≤ hi-lo := by unfold mag; split <;> omega

theorem signed_grid (q hits w N ticks : Int) :
    q*(hits-w) = (q*hits-N*ticks) + (N*ticks-q*w) := by grind

theorem run (m q r : Int) :
    q*(m+1)-(m*q+r) = q-r ∧ q*m-(m*q+r) = -r := by grind

theorem intersect (x d a b : Int) (h : mag x ≤ a) (k : mag (x-d) ≤ b) :
    max (-a) (d-b) ≤ x ∧ x ≤ min a (d+b) := by
  unfold mag at *
  split at h <;> split at k <;> omega

theorem folded :
    ([30,31,32,38,39].map (fun n : Nat => n%5)) = [0,1,2,3,4] := by decide

theorem clip (x y : Int) (t : Int) :
    mag (min t (max 0 x) - min t (max 0 y)) ≤ mag (x-y) := by
  unfold mag
  split <;> split <;> omega

def starts (x y : Nat) : Nat → Nat
  | 0 => 0
  | t+1 => starts x y t + if x ≤ t ∧ t < y then 1 else 0

theorem starts_count (x y n : Nat) :
    starts x y n = min n y - min n x := by
  induction n with
  | zero => simp [starts]
  | succ n ih =>
    rw [starts, ih]
    split <;> omega

theorem layer (x y n : Nat) (hx : x ≤ n) (hy : y ≤ n) :
    starts x y n + starts y x n = y-x + (x-y) := by
  rw [starts_count, starts_count, Nat.min_eq_right hx, Nat.min_eq_right hy]

def step (a : Nat) (cost : Nat × Nat) (r : Nat) : Nat × Nat :=
  (r + min cost.1 cost.2, (1-r) + min (cost.1+a) cost.2)

theorem hole :
    ([1,1,1,0,1,1,1].foldl (step 2) (0,10)) = (4,3) := by decide

theorem hole_cap (full gap : Int) (h : mag full ≤ 2) (g : mag gap ≤ 1) :
    mag (full-gap) ≤ 3 := by
  unfold mag at *
  split at h <;> split at g <;> split <;> omega

theorem witness (s t d b : Int) (h : mag (s-t) ≤ d) (k : mag t ≤ b) :
    max (mag s - d) 0 ≤ b := by
  unfold mag at *
  split at h <;> split at k <;> split <;> omega

theorem one_budget (loss runs price : Nat) (h : loss + runs ≤ price) :
    loss ≤ price ∧ runs ≤ price := by omega

theorem scale (loss runs c : Nat) :
    loss + c*runs ≤ (1+c)*(loss+runs) := by
  rw [Nat.add_mul, Nat.one_mul, Nat.mul_add]
  omega

end Primorial.MaskPrice
#print axioms Primorial.MaskPrice.collect
#print axioms Primorial.MaskPrice.half_jump
#print axioms Primorial.MaskPrice.bit_diff
#print axioms Primorial.MaskPrice.abel
#print axioms Primorial.MaskPrice.centre
#print axioms Primorial.MaskPrice.signed_grid
#print axioms Primorial.MaskPrice.run
#print axioms Primorial.MaskPrice.intersect
#print axioms Primorial.MaskPrice.folded
#print axioms Primorial.MaskPrice.clip
#print axioms Primorial.MaskPrice.starts_count
#print axioms Primorial.MaskPrice.layer
#print axioms Primorial.MaskPrice.hole
#print axioms Primorial.MaskPrice.hole_cap
#print axioms Primorial.MaskPrice.witness
#print axioms Primorial.MaskPrice.one_budget
#print axioms Primorial.MaskPrice.scale
