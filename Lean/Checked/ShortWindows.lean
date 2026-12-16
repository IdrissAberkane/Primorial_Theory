import Std

namespace Primorial.ShortWindows

theorem displaced (s r : Nat) :
    s - (s-r) = min s r := by omega

def liftStarts (prev : List Nat) (m q : Nat) : List Nat :=
  (prev.flatMap fun a => (List.range q).map fun i => a + m*i).filter fun t =>
    (List.range (q*q-14)).all fun j =>
      (t+j+14) % q != 0 || Nat.gcd (t+j+14) m != 1

def ties : List Nat :=
  [(1,2), (2,3), (6,5), (30,7), (210,11), (2310,13)].foldl
    (fun starts mq => liftStarts starts mq.1 mq.2) [0]

set_option maxHeartbeats 4000000 in
set_option maxRecDepth 8192 in
theorem unique_tie : ties = [0] := by decide +kernel

theorem mixed_row (b c d : Int) (hb : 0 < b)
    (hc : c = b ∨ c = b+1) (hd : d = b ∨ d = b+1)
    (h : b*d = (b+1)*c) : c = b ∧ d = b+1 := by
  rcases hc with rfl | rfl <;> rcases hd with rfl | rfl <;> grind

theorem cap (j c q a : Int) (h : 0 ≤ a)
    (x : a ≤ j) (y : a ≤ c) (z : j+c-a ≤ q) :
    max 0 (j+c-q) ≤ a ∧ a ≤ min j c := by omega

theorem strides :
    Nat.lcm 2 3 = 6 ∧ 27 / Nat.gcd 27 (Nat.lcm 2 3) = 9 := by decide

theorem leaf_gain (z a b : Nat) (ha : a < z) (hb : z ≤ b) :
    min (a+1) z + min b z = min a z + min (b+1) z + 1 := by omega

end Primorial.ShortWindows

#print axioms Primorial.ShortWindows.displaced
#print axioms Primorial.ShortWindows.unique_tie
#print axioms Primorial.ShortWindows.mixed_row
#print axioms Primorial.ShortWindows.cap
#print axioms Primorial.ShortWindows.strides
#print axioms Primorial.ShortWindows.leaf_gain
