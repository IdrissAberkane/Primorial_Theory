import Std

/-! CH09. Costs of ordered legal choices and the two terminal hits. -/

namespace Primorial.RankedWaits

def first (u : Nat) := if u % 3 = 2 then 1 else 0
def second (u : Nat) := if u % 3 = 1 then 1 else 2
def good (u t : Nat) : Prop := (u+2*t) % 3 ≠ 2

theorem order (u : Nat) :
    first u ≤ 1 ∧ second u ≤ 2 ∧ first u < second u := by
  unfold first second
  split <;> split <;> omega

theorem sorted (u t : Nat) :
    good u t ↔ t % 3 = first u ∨ t % 3 = second u := by
  unfold good first second
  split <;> split <;> omega

theorem charge (u j : Nat) :
    first u + 3*j ≤ 1 + 3*j ∧ second u + 3*j ≤ 2 + 3*j := by
  have := order u
  omega

theorem recover (u j i : Nat) :
    first u + 3*j ≠ second u + 3*i := by
  have := order u
  omega

def tri : Nat → Nat
  | 0 => 1
  | 1 => 2
  | 2 => 4
  | n+3 => tri (n+2) + tri (n+1) + tri n

-- A first choice from the zero packet costs one or two.
-- All nonempty lists with a positive first packet reduce by three.
theorem classify (T : Nat → Nat)
    (a : T 0 = 1) (b : T 1 = 2) (c : T 2 = 4)
    (step : ∀ n, T (n+3) = T (n+2) + T (n+1) + T n) (n : Nat) :
    T n = tri n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    match n with
    | 0 => exact a
    | 1 => exact b
    | 2 => exact c
    | j+3 =>
      rw [step, ih (j+2) (by omega), ih (j+1) (by omega), ih j (by omega)]
      rfl

theorem tri_ten : 2 * tri 10 = 1008 := by decide

theorem tri_growth (n : Nat) : tri (n+1) ≥ tri n := by
  match n with
  | 0 => decide
  | 1 => decide
  | j+2 =>
    rw [tri]
    omega

theorem binary_floor (n : Nat) : 2^n ≤ tri (2*n) := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [Nat.mul_add, Nat.mul_one, Nat.pow_succ]
    have := tri_growth (2*n)
    cases h : 2*n with
    | zero => rw [h] at ih; change _ ≤ 4; rw [h] at this; simp [tri] at ih; omega
    | succ k =>
      rw [h] at ih this
      rw [tri]
      change tri (k+2) ≥ tri (k+1) at this
      omega

def dist (P d t : Nat) := if t ≤ d then d-t else P+d-t

def gap (P d : Nat) := max d (P-d) - 1

theorem first_hit (P d t : Nat) (hd : 0 < d) (hp : d < P) (ht : t < P) :
    min (dist P 0 t) (dist P d t) ≤ gap P d := by
  unfold dist gap
  split <;> split <;> omega

theorem extremizers (P d : Nat) (hd : 0 < d) (hp : d < P) :
    max (min (dist P 0 1) (dist P d 1))
        (min (dist P 0 ((d+1)%P)) (dist P d ((d+1)%P))) = gap P d := by
  have h : (d+1)%P = if d+1 = P then 0 else d+1 := by
    split
    · rename_i h; rw [h, Nat.mod_self]
    · apply Nat.mod_eq_of_lt; omega
  rw [h]
  unfold dist gap
  repeat' split
  all_goals omega

theorem gap_limits (q d : Nat) (hq : 0 < q) (h : 0 < d) (hd : d < 3*q) :
    (3*q-1)/2 ≤ gap (3*q) d ∧ gap (3*q) d ≤ 3*q-2 := by
  unfold gap
  omega

theorem opposite (k : Nat) : gap (6*k+3) (3*k+1) = 3*k+1 := by
  unfold gap
  omega

theorem largest (q : Nat) (hq : 0 < q) : gap (3*q) 1 = 3*q-2 := by
  unfold gap
  omega

theorem adjacent (y : Int) : (4*y - 1) - 2*y = 2*y - 1 := by omega

theorem two_missing (p t : Nat) (hp : 3 ≤ p) (h : t ≤ p-3) :
    t ≠ p-2 ∧ t ≠ p-1 := by omega

theorem one_missing (p a b : Nat) (hp : 3 ≤ p)
    (ha : a < p) (hb : b < p) (hne : a ≠ b) : min a b ≤ p-2 := by omega

theorem cap (v q : Nat) (hq : q > 0) : 1 + v + (3*q-1) = 3*q+v := by omega

theorem bulk (j q a b : Nat) (ha : a ≤ 3*q-1) (hb : b ≤ j) (hq : q > 0) :
    1+b+a ≤ 3*q+j := by omega

end Primorial.RankedWaits

#print axioms Primorial.RankedWaits.order
#print axioms Primorial.RankedWaits.sorted
#print axioms Primorial.RankedWaits.charge
#print axioms Primorial.RankedWaits.recover
#print axioms Primorial.RankedWaits.classify
#print axioms Primorial.RankedWaits.tri_ten
#print axioms Primorial.RankedWaits.tri_growth
#print axioms Primorial.RankedWaits.binary_floor
#print axioms Primorial.RankedWaits.first_hit
#print axioms Primorial.RankedWaits.extremizers
#print axioms Primorial.RankedWaits.gap_limits
#print axioms Primorial.RankedWaits.opposite
#print axioms Primorial.RankedWaits.largest
#print axioms Primorial.RankedWaits.adjacent
#print axioms Primorial.RankedWaits.two_missing
#print axioms Primorial.RankedWaits.one_missing
#print axioms Primorial.RankedWaits.cap
#print axioms Primorial.RankedWaits.bulk
