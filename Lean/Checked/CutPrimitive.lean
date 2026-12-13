import Std

/-! Discrete primitives, integer seams, two endpoints and the price of ragged cuts. -/
namespace Primorial.CutPrimitive

def acc (u : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => acc u n + u n

theorem closing (f : Nat → Int) (n : Nat) (hz : acc f (n+1) = 0) :
    acc f 0 - acc f n = f n := by
  rw [acc] at hz
  rw [acc]
  omega

theorem cell_error (q t first last : Int) :
    q*first - t*(first+last) = (q-t)*first - t*last := by grind

theorem range_square (u v m : Int) :
    (v-u)^2 - 4*(v-m)*(m-u) = (2*m-u-v)^2 := by grind

theorem tick_three :
    (2: Int)*(7*3-3*4)-7*3 = -3 := by decide

theorem summation (w p : Nat → Int) (n : Nat) :
    acc (fun i => w i * (p (i+1)-p i)) n =
    w n * p n - w 0 * p 0 + acc (fun i => (w i-w (i+1))*p (i+1)) n := by
  induction n with
  | zero => simp [acc]
  | succ n ih => simp only [acc, ih]; grind

theorem split_cut (u v p q m f : Int) :
    (u+v)*(p-q*m) = v*(p-q*m) + u*(p-q*f) + q*u*(f-m) := by grind

def height (n q : Nat) : Int :=
  let t := n%q
  Int.ofNat (min (t-1) (q-t))

def primes : List Nat := [3,5,7,11,13,17,19]

theorem rectangle :
    (primes.map (height 400)).sum = 14 ∧
    (primes.map (height 465)).sum = 20 ∧
    primes.map (fun q => height 465 q - height 400 q) = [0,0,2,-1,0,-3,8] := by decide

theorem endpoints (x b c h k : Nat) (hx : x ≤ b+c*(h+k)) :
    x-b ≤ 2*c*max h k := by
  have ha := Nat.mul_le_mul_left c (show h+k ≤ 2*max h k by omega)
  rw [← Nat.mul_assoc, Nat.mul_comm c 2] at ha
  omega

theorem rising (u v : Nat) (h : u ≤ v) :
    u + (v-u) + v = 2*v := by omega

def mag (a : Int) := max a (-a)

theorem jump (a b c d : Int) :
    mag ((b+d)-(a+c)) ≤ mag (b-a) + mag (d-c) := by
  unfold mag
  omega

theorem unchanged (a b : Int) : (a-b)+(b-a) = 0 := by omega

theorem witness (x l c : Nat) (h : 4*x ≤ 4*l+c) : 4*(x-l) ≤ c := by omega

#print axioms closing
#print axioms cell_error
#print axioms range_square
#print axioms tick_three
#print axioms summation
#print axioms split_cut
#print axioms rectangle
#print axioms endpoints
#print axioms rising
#print axioms jump
#print axioms unchanged
#print axioms witness

end Primorial.CutPrimitive
