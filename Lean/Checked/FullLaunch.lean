import Std

/-! CH08.COR005. Conditional census when all odd integers in a band occur. -/

namespace Primorial.FullLaunch

def hit (x b : Nat) := if x % 3 = b then 1 else 0

def block (t b : Nat) :=
  hit (8*t+1) b + hit (8*t+3) b + hit (8*t+7) b

def missing (t b : Nat) := hit (8*t+5) b

def count (t b : Nat) : Nat → Nat
  | 0 => 0
  | l+1 => count t b l + block (t+l) b

theorem classes (x : Nat) :
    (x % 2 = 1 ∧ x % 8 ≠ 5) ↔ x % 8 = 1 ∨ x % 8 = 3 ∨ x % 8 = 7 := by
  omega

theorem exchange (t b : Nat) (hb : b < 3) :
    block t b + missing t b = 1 + missing (t+1) b := by
  unfold block missing hit
  have cases : t % 3 = 0 ∨ t % 3 = 1 ∨ t % 3 = 2 := by omega
  rcases cases with ht | ht | ht <;>
    simp only [Nat.add_mod, Nat.mul_mod, ht, Nat.mod_mod] <;>
    (have parts : b = 0 ∨ b = 1 ∨ b = 2 := by omega
     rcases parts with rfl | rfl | rfl <;> decide)

theorem telescope (t b l : Nat) (hb : b < 3) :
    count t b l + missing t b = l + missing (t+l) b := by
  induction l with
  | zero => simp [count]
  | succ l ih =>
    rw [count, ← Nat.add_assoc t l 1]
    have h := exchange (t+l) b hb
    omega

theorem parity (k : Nat) :
    (2^k : Nat) % 3 = if k % 2 = 0 then 1 else 2 := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [Nat.pow_succ]
    split at ih <;> split <;> omega

theorem profile (k : Nat) :
    let m := 2^k
    count m 2 m = m ∧
    (if k % 2 = 0 then count m 0 m = m+1 ∧ count m 1 m + 1 = m
     else count m 0 m + 1 = m ∧ count m 1 m = m+1) := by
  intro m
  have hp : m % 3 = if k % 2 = 0 then 1 else 2 := parity k
  have h0 := telescope m 0 m (by decide)
  have h1 := telescope m 1 m (by decide)
  have h2 := telescope m 2 m (by decide)
  unfold missing hit at h0 h1 h2
  split at hp
  · have g1 : (8*m+5)%3=1 := by omega
    have g2 : (8*(m+m)+5)%3=0 := by omega
    simp [g1, g2] at h0 h1 h2
    split <;> omega
  · have g1 : (8*m+5)%3=0 := by omega
    have g2 : (8*(m+m)+5)%3=1 := by omega
    simp [g1, g2] at h0 h1 h2
    split <;> omega

theorem total (k : Nat) :
    let m := 2^k
    count m 0 m + count m 1 m + count m 2 m = 3*m := by
  have h := profile k
  dsimp only at h ⊢
  split at h <;> omega

theorem obstruction (k : Nat) : ¬ 9 ∣ 3 * (2^k : Nat) := by
  have h := parity k
  split at h <;> omega

end Primorial.FullLaunch

#print axioms Primorial.FullLaunch.classes
#print axioms Primorial.FullLaunch.exchange
#print axioms Primorial.FullLaunch.telescope
#print axioms Primorial.FullLaunch.parity
#print axioms Primorial.FullLaunch.profile
#print axioms Primorial.FullLaunch.total
#print axioms Primorial.FullLaunch.obstruction
