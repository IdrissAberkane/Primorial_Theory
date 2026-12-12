import Std

/-! CH10 (45)–(48). Entropy arithmetic after clearing denominators.
The integer row index s equals k-2. Reversing the row gives the counts
of placements with a specified initial V wait. -/

namespace Primorial.CensusEntropy

def mass : List Nat → Nat
 | [] => 0
 | a :: xs => a + mass xs

def weight (q : Nat) : List Nat → Nat
 | [] => 1
 | a :: xs => (q*a)^a * weight q xs

theorem scale (q : Nat) (xs : List Nat) :
    weight q xs = q^(mass xs) * weight 1 xs := by
  induction xs with
  | nil => simp [weight, mass]
  | cons a xs ih =>
    rw [weight, weight, Nat.one_mul, Nat.mul_pow, ih, mass, Nat.pow_add]
    simp only [Nat.mul_assoc, Nat.mul_left_comm]

theorem balance (q : Nat) (xs : List Nat) :
    weight q xs * (mass xs)^(mass xs) =
      q^(mass xs) * weight (mass xs) xs := by
  rw [scale q xs, scale (mass xs) xs]
  simp only [Nat.mul_comm, Nat.mul_left_comm]

theorem one_wait : mass [2,2,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1] = 24 ∧
    weight 1 [2,2,2,2,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1] = 2^8 := by decide

def total (f : Nat → Nat) : Nat → Nat
 | 0 => 0
 | n+1 => total f n + f n

def row : Nat → Nat → Nat
 | 0, _ => 1
 | s+1, n => total (row s) (n+1)

def level (s : Nat) : Nat → Nat
 | 0 => 0
 | m+1 => row s m

theorem level_step (s m : Nat) :
    level (s+1) (m+1) = level (s+1) m + level s (m+1) := by
  cases m with
  | zero => rfl
  | succ m => simp only [level, row, total]

theorem positive (s m : Nat) : 0 < level s (m+1) := by
  induction s with
  | zero => exact Nat.zero_lt_one
  | succ s ih => rw [level_step]; omega

theorem decreasing (s m : Nat) : level s (m-1) ≤ level s m := by
  cases m with
  | zero => exact Nat.le_refl _
  | succ m =>
    rw [Nat.succ_sub_one]
    cases s with
    | zero => cases m <;> simp [level,row]
    | succ s => rw [level_step]; omega

theorem strict (s m : Nat) : level (s+1) m < level (s+1) (m+1) := by
  rw [level_step]
  exact Nat.lt_add_of_pos_right (positive s m)

theorem convex (s m : Nat) :
    2 * level (s+1) (m-1) ≤ level (s+1) m + level (s+1) (m-2) := by
  cases m with
  | zero => simp [level]
  | succ m =>
    cases m with
    | zero => simp [level]
    | succ m =>
      have h := decreasing s (m+1+1)
      simp only [Nat.succ_sub_one] at *
      rw [show m+1+1-2 = m by omega,level_step s (m+1),level_step s m]
      omega

def wheel (s m n : Nat) := total (fun i => level s (m-3*i)) n

theorem wheel_dec (s m n : Nat) : wheel s (m-1) n ≤ wheel s m n := by
  induction n with
  | zero => exact Nat.le_refl _
  | succ n ih =>
    have h := decreasing s (m-3*n)
    rw [show m-3*n-1 = m-1-3*n by omega] at h
    exact Nat.add_le_add ih h

theorem wheel_strict (s v n : Nat) :
    wheel (s+1) v (n+1) < wheel (s+1) (v+1) (n+1) := by
  induction n with
  | zero => exact Nat.add_lt_add_left (strict s v) 0
  | succ n ih =>
    have h := decreasing (s+1) (v+1-3*(n+1))
    rw [show v+1-3*(n+1)-1 = v-3*(n+1) by omega] at h
    exact Nat.add_lt_add_of_lt_of_le ih h

theorem wheel_convex (s m n : Nat) :
    2 * wheel (s+1) (m-1) n ≤ wheel (s+1) m n + wheel (s+1) (m-2) n := by
  induction n with
  | zero => exact Nat.le_refl 0
  | succ n ih =>
    have h := convex s (m-3*n)
    rw [show m-3*n-1 = m-1-3*n by omega, show m-3*n-2 = m-2-3*n by omega] at h
    unfold wheel at *
    rw [total, total, total]
    omega

theorem trit (s v n : Nat) :
    let a := wheel (s+1) (v+1) (n+1)
    let b := wheel (s+1) v (n+1)
    let c := wheel (s+1) (v-1) (n+1)
    3*(a+c) ≥ 2*(a+b+c) ∧ 3*(a+b) > 2*(a+b+c) ∧ 3*(b+c) < 2*(a+b+c) := by
  have ha := wheel_strict s v n
  have hb := wheel_dec (s+1) v (n+1)
  have hc := wheel_convex s (v+1) (n+1)
  rw [Nat.succ_sub_one,show v+1-2 = v-1 by omega] at hc
  dsimp only
  omega

theorem limit_fifth : (37+42+7 : Nat) = 86 ∧ 86 - 3*7 = 65 ∧ 3*86 = 258 := by decide

end Primorial.CensusEntropy
#print axioms Primorial.CensusEntropy.scale
#print axioms Primorial.CensusEntropy.balance
#print axioms Primorial.CensusEntropy.one_wait
#print axioms Primorial.CensusEntropy.level_step
#print axioms Primorial.CensusEntropy.positive
#print axioms Primorial.CensusEntropy.decreasing
#print axioms Primorial.CensusEntropy.strict
#print axioms Primorial.CensusEntropy.convex
#print axioms Primorial.CensusEntropy.wheel_dec
#print axioms Primorial.CensusEntropy.wheel_strict
#print axioms Primorial.CensusEntropy.wheel_convex
#print axioms Primorial.CensusEntropy.trit
#print axioms Primorial.CensusEntropy.limit_fifth
