import Std

/-! CH09.THM015. Recover the exact row even when a prefix itself ends in Vs. -/
namespace Primorial.RowPhases

variable {α : Type} [DecidableEq α]

theorem recover (V : α) (w z : List α) (d e : Nat) (X Y : α)
    (row : w.count V = z.count V)
    (word : (w ++ List.replicate d V) ++ [X] =
            (z ++ List.replicate e V) ++ [Y]) :
    w = z ∧ d = e ∧ X = Y := by
  obtain ⟨eq, last⟩ := List.append_inj word (by
    have := congrArg List.length word
    simp at this ⊢
    omega)
  simp at last
  have h := congrArg (List.count V) eq
  simp [List.count_append, row] at h
  subst e
  exact ⟨List.append_cancel_right eq, rfl, last⟩

theorem window (q B d : Nat) :
    B+1+d ≤ B+3*q ↔ d < 3*q := by omega

def tri : Nat → Nat
  | 0 => 1
  | 1 => 2
  | 2 => 4
  | n+3 => tri (n+2) + tri (n+1) + tri n

theorem row_growth (a : Nat → Nat) (a1 : a 1 = 2) (a2 : a 2 = 6)
    (a3 : a 3 = 18)
    (step : ∀ i, a (i+3) + a (i+2) + a (i+1) ≤ a (i+4)) (B : Nat) :
    2 * tri B ≤ a (B+1) := by
  induction B using Nat.strongRecOn with
  | ind n ih =>
    match n with
    | 0 => simp [tri, a1]
    | 1 => simp [tri, a2]
    | 2 => simp [tri, a3]
    | i+3 =>
      have x := ih (i+2) (by omega)
      have y := ih (i+1) (by omega)
      have z := ih i (by omega)
      rw [tri]
      have := step i
      simp only [Nat.add_assoc, Nat.reduceAdd] at x y ⊢
      omega

theorem strict_gain (h t a n : Nat) (pos : 0 < t)
    (ranked : h ≤ 2*t) (size : 2*t ≤ a) (phase : 2*a ≤ n) :
    2*h ≤ n ∧ h < n := by omega

#print axioms recover
#print axioms window
#print axioms row_growth
#print axioms strict_gain

end Primorial.RowPhases
