import Std

/-! No class on a clock larger than eight can strike twice in the row.
The two shorter clocks are checked on all label pairs. -/
namespace Primorial.Edition.Progressions

def marks (a : Fin 3) (b : Fin 7) (n : Nat) : Nat :=
  ((List.range n).filter (fun i => i % 3 == a.val || i % 7 == b.val)).length

theorem upper : ∀ a : Fin 3, ∀ b : Fin 7, marks a b 8 ≤ 4 := by decide
theorem lower : marks 0 1 7 = 4 := by decide

theorem oneStrike (m i j : Nat) (hm : 8 ≤ m) (hi : i < 8) (hj : j < 8)
    (h : i % m = j % m) : i = j := by
  rwa [Nat.mod_eq_of_lt (by omega : i < m), Nat.mod_eq_of_lt (by omega : j < m)] at h

theorem properTail : 2 * (7 * 31 * 127 * 2047) < 3 * (6 * 30 * 126 * 2046) := by
  decide

end Primorial.Edition.Progressions
