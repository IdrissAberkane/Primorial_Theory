import Std

/-! Integer polynomial identities behind the repeated transfer and box averages. -/
namespace Primorial.WaveVolume

def value (x : Int) : List Int → Int
  | [] => 0
  | a :: l => a + x * value x l

def diff : Int → List Int → List Int
  | b, [] => [b]
  | b, a :: l => (b-a) :: diff a l

theorem transfer (x b : Int) (l : List Int) :
    value x (diff b l) = b + (x-1)*value x l := by
  induction l generalizing b with
  | nil => simp [diff, value]
  | cons a l ih => simp only [diff, value, ih]; grind

def times : Nat → List Int → List Int
  | 0, l => l
  | r+1, l => diff 0 (times r l)

theorem repeated (x : Int) (r : Nat) (l : List Int) :
    value x (times r l) = (x-1)^r * value x l := by
  induction r with
  | zero => simp [times]
  | succ r ih => rw [times, transfer, ih, Int.pow_succ]; grind

theorem shifted (N n i R : Nat) (hn : N ≤ n) (hi : i ≤ R) :
    N ≤ n+i ∧ n+i ≤ n+R := by omega

def total (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => total f n + f n

theorem abel (a p : Nat → Int) (n : Nat) :
    total (fun i => a i * (p (i+1)-p i)) n =
    a n * p n - a 0 * p 0 + total (fun i => (a i-a (i+1))*p (i+1)) n := by
  induction n with
  | zero => simp [total]
  | succ n ih => simp only [total, ih]; grind

theorem geometric (x : Int) (L : Nat) :
    (x-1)*total (fun i => x^i) L = x^L-1 := by
  induction L with
  | zero => simp [total]
  | succ L ih => rw [total, Int.mul_add, ih, Int.pow_succ]; grind

theorem box_power (x : Int) (L r : Nat) :
    (x-1)^r * (total (fun i => x^i) L)^r = (x^L-1)^r := by
  rw [← Int.mul_pow, geometric]

theorem four : times 4 [1] = [1,-4,6,-4,1] := by decide

theorem band (h m : Nat) : 2*h < 2*m+1 ↔ h ≤ m := by omega

theorem correction (q Q r : Nat) (hq : q ≤ Q) :
    q^(r+1) ≤ q * Q^r := by
  rw [Nat.pow_succ, Nat.mul_comm]
  exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hq r)

theorem discretization (k q a b : Int) :
    k*a-q*b = k*(a-b) + (k-q)*b := by grind

theorem atom : (5710+4080+2595+2197)*57122 = 7291*(4*13^4 : Nat) := by decide

#print axioms transfer
#print axioms repeated
#print axioms shifted
#print axioms abel
#print axioms geometric
#print axioms box_power
#print axioms four
#print axioms band
#print axioms correction
#print axioms discretization
#print axioms atom

end Primorial.WaveVolume
