import Std

/-! Local finite algebra for weighted exchange boxes. -/
namespace Primorial.PhysicalBoxes

def running (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => running f n + f n

theorem abel (w f : Nat → Int) (n : Nat) :
    running (fun i => (w i - w (i+1))*running f (i+1)) n =
    running (fun i => w i * f i) n - w n * running f n := by
  induction n with
  | zero => simp [running]
  | succ n ih => rw [running, ih, running, running]; grind

theorem complement (q h i : Int) :
    q*(1-i)-(q-h) = -(q*i-h) := by grind

theorem two_axes (w : Nat → Nat → Int) (i j : Nat) :
    (w i j - w (i+1) j) - (w i (j+1) - w (i+1) (j+1)) =
    w i j - w i (j+1) - (w (i+1) j - w (i+1) (j+1)) := by omega

theorem proper_corner (w : Nat → Nat → Int) :
    let c := fun i j => w i j-w (i+1) j-w i (j+1)+w (i+1) (j+1)
    c 0 0 + c 0 1 + c 1 0 + c 1 1 = w 0 0 - w 0 2 - w 2 0 + w 2 2 := by
  dsimp
  omega

theorem subset_sum (q k : Int) :
    k*(q-k)+(q-k)*k = 2*k*(q-k) := by grind

theorem short_side (q h : Int) (lo : 0 < h) (hi : h < q) :
    1 ≤ min h (q-h) ∧ min h (q-h) ≤ h := by omega

theorem one_axis (q k : Int) (h : 1 ≤ k) :
    q-k ≤ q-1 := by omega

theorem product_step (a b r : Int) :
    (1-a)*(1-b) - (1-r) = (r-a-b)+a*b := by grind

theorem dominant (c b t : Int) (hc : 0 < c) (hb : 62*c ≤ 63*b)
    (ht : t = c-b) : 2*t < b ∧ 61*c ≤ 63*(b-t) := by omega

theorem leading (b t a : Int) (h : -2*t ≤ a-2*b) :
    2*(b-t) ≤ a := by omega

theorem other (b t a : Int) (ht : 2*t < b) (h : a ≤ -b+2*t) : a < 0 := by omega

theorem geometric (z : Int) (h : 1 ≤ z) :
    z*z ≥ z := by
  have hh := Int.mul_nonneg (show 0 ≤ z by omega) (show 0 ≤ z-1 by omega)
  grind

theorem retained (kept top cost : Int) (ht : cost ≤ top) (hk : cost ≤ kept) :
    cost ≤ min kept top := by omega

theorem trim (w a l : Int) :
    a - min a l = max 0 (a-l) ∧ a + (w-a) = w := by omega

theorem threshold (w a d : Int) :
    20*a < 7*(w-d) ↔ 7*d < 7*w-20*a := by omega

#print axioms abel
#print axioms complement
#print axioms two_axes
#print axioms proper_corner
#print axioms subset_sum
#print axioms short_side
#print axioms one_axis
#print axioms product_step
#print axioms dominant
#print axioms leading
#print axioms other
#print axioms geometric
#print axioms retained
#print axioms trim
#print axioms threshold

end Primorial.PhysicalBoxes
