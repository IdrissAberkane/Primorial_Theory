import Std
namespace Primorial.Edition.Fold

-- Subtracting r in the reduced digit wraps on exactly the test event.
theorem wrap (q r z : Int) (hr : 0 < r) (lt : r < q) (lo : 0 ≤ z) (hi : z < q) :
    let y := if z < r then z-r+q else z-r
    0 ≤ y ∧ y < q ∧ y-z = (if z < r then q else 0) - r := by
  dsimp
  split <;> omega

theorem odd_reading (z m : Int) : (2*m-z)-m = -(z-m) := by omega

-- Complementary prefixes have opposite parity on every odd path.
theorem prefixes (s i : Nat) (odd : s % 2 = 1) (hi : i < s) :
    (s-i) % 2 ≠ i % 2 := by omega

-- Edge summation by parts for the two marked vertices on the seven-clock.
theorem seven (a b c d e f g : Int) :
    7*(b+f)-2*(a+b+c+d+e+f+g) =
    -2*(a-b)+3*(b-c)+(c-d)-(d-e)-3*(e-f)+2*(f-g) := by omega

example : 7*((1:Int)+0)-2*(1+1+1+1+0+0+1) = -3 := by decide

def count (q t : Nat) (xs : List Nat) : Nat :=
  (xs.filter fun x => x%q == t).length
def cost (q t : Nat) (xs : List Nat) : Nat :=
  ((List.range q).map fun x => count q x xs - count q ((2*t+q-x)%q) xs).sum
def pass (q : Nat) (xs : List Nat) : List Nat :=
  xs.filter fun x => x%q != 1 && x%q != q-1
def first := ((List.range 18).map fun i => 18 + 6*i)
def second := pass 7 first
def third := pass 11 second
def pair (q : Nat) (xs : List Nat) := (cost q (q-2) xs, cost q 2 xs)
set_option maxHeartbeats 1600000
example : [pair 7 first, pair 11 second, pair 5 third] = [(2,1),(3,2),(0,1)] := by
  decide +kernel
example : (pass 5 third).length = 7 := by decide +kernel

theorem guarantee (a b c : Int)
    (x : 7*a ≥ 90-9) (y : 11*b ≥ 9*a-25) (z : 5*c ≥ 3*b-2) :
    a ≥ 12 ∧ b ≥ 8 ∧ c ≥ 5 := by omega
end Primorial.Edition.Fold
