import Std

/-! CH08.THM012. Integer rigidity of the shifted expenditure recurrence. -/

namespace Primorial.ExpenseBias

theorem ratio (d : Nat → Int) (h : ∀ n, 3 * d (n+2) = d (n+1) + 4 * d n)
    (n : Nat) :
    3 * (d (n+2) + d (n+1)) = 4 * (d (n+1) + d n) := by
  have := h n
  omega

theorem descent (v : Nat → Int) (h : ∀ n, 3 * v (n+1) = 4 * v n)
    (L i : Nat) (bound : (v i).natAbs < L) : v i = 0 := by
  induction L generalizing v with
  | zero => omega
  | succ L ih =>
    let w := fun n => v n / 3
    have hw : ∀ n, 3 * w (n+1) = 4 * w n := by
      intro n
      have := h n
      have next := h (n+1)
      dsimp [w]
      omega
    by_cases hz : v i = 0
    · exact hz
    have hi := h i
    have he := ih w hw (by dsimp [w]; omega)
    dsimp [w] at he
    omega

theorem vanishes (v : Nat → Int) (h : ∀ n, 3 * v (n+1) = 4 * v n)
    (i : Nat) : v i = 0 :=
  descent v h ((v i).natAbs+1) i (Nat.lt_succ_self _)

theorem alternating (d : Nat → Int) (h : ∀ n, 3 * d (n+2) = d (n+1) + 4 * d n)
    (n : Nat) : d (n+1) = -d n := by
  have := vanishes (fun i => d (i+1) + d i) (ratio d h) n
  omega

theorem repeat_six (d : Nat → Int) (h : ∀ n, d (n+1) = -d n)
    (n j : Nat) : d (n+6*j) = d n := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [Nat.mul_succ, ← Nat.add_assoc]
    change d (n + 6*j + 1 + 1 + 1 + 1 + 1 + 1) = d n
    rw [h, h, h, h, h, h, ih]
    omega

theorem linear (T : Nat → Int)
    (h : ∀ n, T (n+7) - T (n+1) = -(T (n+6) - T n)) (n j : Nat) :
    T (n+6*j) = T n + (j : Int) * (T (n+6) - T n) := by
  induction j with
  | zero => simp
  | succ j ih =>
    have step := repeat_six (fun i => T (i+6) - T i) h n j
    rw [Nat.mul_succ, ← Nat.add_assoc, Int.natCast_succ, Int.add_mul, Int.one_mul]
    omega

end Primorial.ExpenseBias

#print axioms Primorial.ExpenseBias.ratio
#print axioms Primorial.ExpenseBias.descent
#print axioms Primorial.ExpenseBias.vanishes
#print axioms Primorial.ExpenseBias.alternating
#print axioms Primorial.ExpenseBias.repeat_six
#print axioms Primorial.ExpenseBias.linear
