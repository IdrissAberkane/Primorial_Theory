import Std

/-! CH08.THM011. Single-letter launches, binary bands and the least trit. -/

namespace Primorial.PureBands

def ray : Nat → Nat
  | 0 => 1
  | n+1 => 4 * ray n + 1

def c : Nat → Nat
  | 0 => 1
  | j+1 => 64 * c j + 49

def a (j : Nat) := 2 * c j + 1

theorem launches (j : Nat) :
    3 * c j + 1 = 4 * ray (3*j) ∧
    3 * a j + 1 = 2 * ray (3*j+1) := by
  induction j with
  | zero => decide
  | succ j ih =>
    rw [Nat.mul_succ]
    simp only [a, c, ray]
    omega

theorem closed (j : Nat) : 9 * c j + 7 = 16 * 64^j := by
  induction j with
  | zero => decide
  | succ j ih =>
    rw [c, Nat.pow_succ]
    omega

theorem bands (j : Nat) :
    64^j ≤ c j ∧ c j < 2 * 64^j ∧
    2 * 64^j ≤ a j ∧ a j < 4 * 64^j := by
  have h := closed j
  have hp : 0 < 64^j := Nat.pow_pos (by decide)
  unfold a
  omega

theorem colours (j : Nat) :
    c j % 3 = (j+1) % 3 ∧ a j % 3 = (2*j) % 3 := by
  induction j with
  | zero => decide
  | succ j ih =>
    simp only [a, c]
    omega

theorem read_band (j : Nat) :
    (6*j+1) % 18 = 1 → c j % 3 = 1 := by
  have h := colours j
  omega

theorem singletons (first extra error N : Nat)
    (lo : N ≤ 3 * first + error) (hi : 6 * extra ≤ N + error) :
    N ≤ 6 * (first - extra) + 3 * error := by
  omega

end Primorial.PureBands

#print axioms Primorial.PureBands.launches
#print axioms Primorial.PureBands.closed
#print axioms Primorial.PureBands.bands
#print axioms Primorial.PureBands.colours
#print axioms Primorial.PureBands.read_band
#print axioms Primorial.PureBands.singletons
