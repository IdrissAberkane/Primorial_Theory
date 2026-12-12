import Std

/-! CH11.THM010. Counting the waits and controlling the central coefficient. -/

namespace Primorial.RenewalRatio

/-- Pascal's binomial coefficient with n bars and d stars. -/
def pascal : Nat → Nat → Nat
  | 0, _ => 1
  | _+1, 0 => 1
  | n+1, d+1 => pascal n (d+1) + pascal (n+1) d

/-- Ways of dividing d waits among n+1 slots, by the total in the first n. -/
def ways : Nat → Nat → Nat
  | 0, _ => 1
  | n+1, d => ((List.range (d+1)).map (ways n)).sum

theorem stars_bars (n d : Nat) : ways n d = pascal n d := by
  induction n generalizing d with
  | zero => simp [ways, pascal]
  | succ n ih =>
    induction d with
    | zero =>
      rw [ways, pascal]
      change (ways n 0 + 0) = 1
      rw [ih]
      cases n <;> simp [pascal]
    | succ d id =>
      rw [ways] at id
      rw [ways, List.range_succ, List.map_append, List.sum_append, id, pascal]
      simp [ih, Nat.add_comm]

theorem step (n d : Nat) :
    pascal (n+1) (d+1) = pascal n (d+1) + pascal (n+1) d := by rw [pascal]

theorem symmetric (n d : Nat) : pascal n d = pascal d n := by
  induction n generalizing d with
  | zero => cases d <;> simp [pascal]
  | succ n ih =>
    induction d with
    | zero => simp [pascal]
    | succ d id =>
      rw [step n d, step d n, ih, id, Nat.add_comm]

theorem adjacent (n d : Nat) :
    (d+1)*pascal n (d+1) = (n+d+1)*pascal n d := by
  induction n generalizing d with
  | zero => simp [pascal]
  | succ n ih =>
    induction d with
    | zero =>
      have h := ih 0
      have h0 : pascal n 0 = 1 := by cases n <;> simp [pascal]
      rw [h0] at h
      rw [step n 0, show pascal (n+1) 0 = 1 by rw [pascal]]
      omega
    | succ d id =>
      rw [step n (d+1), Nat.mul_add, ih, step n d]
      rw [step n d] at id
      simp only [Nat.add_mul, Nat.mul_add, Nat.one_mul] at id ⊢
      omega

theorem next_slot (n d : Nat) :
    (n+1)*pascal (n+1) d = (n+d+1)*pascal n d := by
  rw [symmetric (n+1) d, adjacent, symmetric d n, Nat.add_comm d n]

theorem diagonal (n : Nat) :
    pascal (n+1) (n+1) = 2*pascal n (n+1) := by
  rw [step, symmetric (n+1) n]
  omega

theorem central_bound (n : Nat) :
    4^n ≤ (n+1)*pascal n (n+1) := by
  induction n with
  | zero => simp [pascal]
  | succ n ih =>
    rw [Nat.pow_succ, adjacent, diagonal]
    simp only [Nat.add_mul, Nat.one_mul, Nat.mul_left_comm n 2] at ih ⊢
    omega

theorem mass_wait (n d : Nat) :
    2*(d+1)*pascal n (d+1)*2^(n+d+1) =
      (n+d+1)*pascal n d*2^(n+d+2) := by
  rw [Nat.mul_assoc 2, adjacent, Nat.pow_succ 2 (n+d+1)]
  rw [Nat.mul_assoc, Nat.mul_comm 2, Nat.mul_assoc]

theorem mass_slot (n d : Nat) :
    2*(n+1)*pascal (n+1) d*2^(n+d+1) =
      (n+d+1)*pascal n d*2^(n+d+2) := by
  rw [Nat.mul_assoc 2, next_slot, Nat.pow_succ 2 (n+d+1)]
  rw [Nat.mul_assoc, Nat.mul_comm 2, Nat.mul_assoc]

end Primorial.RenewalRatio

#print axioms Primorial.RenewalRatio.stars_bars
#print axioms Primorial.RenewalRatio.step
#print axioms Primorial.RenewalRatio.symmetric
#print axioms Primorial.RenewalRatio.adjacent
#print axioms Primorial.RenewalRatio.next_slot
#print axioms Primorial.RenewalRatio.diagonal
#print axioms Primorial.RenewalRatio.central_bound
#print axioms Primorial.RenewalRatio.mass_wait
#print axioms Primorial.RenewalRatio.mass_slot
