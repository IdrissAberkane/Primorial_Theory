import Std

/-! Explicit arithmetic for a dyadic split of the physical-height simplex.
All divisions in this file are Euclidean divisions of natural numbers. -/

namespace Primorial.MixingRadius

structure Gap where
  packets : Nat
  first : Nat
  least : first ≤ 2

def spend : List Gap → Nat
  | [] => 0
  | x :: xs => 3*x.packets + x.first + spend xs

def base : List Gap → Nat
  | [] => 0
  | x :: xs => 3*x.packets + base xs

theorem boxes (xs : List Gap) :
    base xs ≤ spend xs ∧ spend xs ≤ base xs + 2*xs.length := by
  induction xs with
  | nil => simp [base, spend]
  | cons x xs ih =>
    rw [base, spend, List.length_cons]
    have := x.least
    omega

theorem split (xs ys : List Gap) : spend (xs ++ ys) = spend xs + spend ys := by
  induction xs with
  | nil => simp [spend]
  | cons x xs ih => rw [List.cons_append, spend, spend, ih, Nat.add_assoc (3*x.packets+x.first)]

/-- The box uses step three on each nonterminal gap. -/
theorem inside (xs : List Gap) (tail T : Nat)
    (h : base xs + tail + 2*xs.length ≤ T) : spend xs + tail ≤ T := by
  have := boxes xs
  omega

theorem outside (xs : List Gap) (tail T : Nat)
    (h : 2*(spend xs + tail) ≤ 2*T + xs.length + 1) :
    base xs + tail + 3*xs.length + 1 ≤ T + 4*(xs.length+1) := by
  have := boxes xs
  omega

theorem half (d : Nat) :
    d / 2 + (d+1) / 2 = d ∧ d ≤ 2*((d+1)/2) ∧ 2*(d/2) ≤ d := by omega

def remaining (d n : Nat) : Nat :=
  match n with
  | 0 => d
  | i + 1 => (remaining d i + 1)/2

theorem rounds (n d : Nat) (hd : d ≤ 2^n) : remaining d n ≤ 1 := by
  induction n generalizing d with
  | zero => simpa [remaining] using hd
  | succ n ih =>
    have step : ∀ i, remaining d (i+1) = remaining ((d+1)/2) i := by
      intro i
      induction i with
      | zero => rfl
      | succ i hyp =>
        change (remaining d (i+1)+1)/2 = (remaining ((d+1)/2) i + 1)/2
        rw [hyp]
    rw [step]
    rw [Nat.pow_succ] at hd
    exact ih _ (by omega)

theorem backwards (d : Nat) : 2*((d+1)/2-1) ≤ d-1 := by omega

/-- Cleared comparison for the enlarged and inscribed simplex radii. -/
theorem distortion (T d a : Nat) (ha : 14 ≤ a) (ht : a*d ≤ T) :
    6*a*d ≤ 7*(T-2*d) := by
  have := Nat.mul_le_mul_right d ha
  rw [Nat.mul_assoc]
  omega

theorem relative_loss (T d A B : Nat) (h : A ≤ B) (lead : 20*B*d ≤ A*T) :
    4*B*d + 4*(2*B + A)*d ≤ A*T := by
  have cmp := Nat.mul_le_mul_right d h
  rw [Nat.mul_assoc 20 B d] at lead
  rw [Nat.mul_assoc 4 B d, Nat.mul_assoc 4 (2*B + A) d, Nat.add_mul, Nat.mul_assoc 2 B d]
  omega

theorem final_depth (a d : Nat) (ha : 4 ∣ a) (hd : a/4 < d) :
    a ≤ 4*(d-1) := by omega

theorem tail_charge (p r : Nat) :
    64*p*p + 16*r*r ≤ (8*p+4*r)^2 := by
  rw [Nat.pow_two, Nat.add_mul, Nat.mul_add, Nat.mul_add]
  have a : 8*p*(8*p) = 64*p*p := by
    change 8*p*(8*p) = 8*8*p*p
    ac_rfl
  have b : 4*r*(4*r) = 16*r*r := by
    change 4*r*(4*r) = 4*4*r*r
    ac_rfl
  omega

/-- Good groups cost ≤ 6q/(4a). Allow one bad mass of 1/a² per round. -/
theorem mixture (a D q : Nat) (hd : 2*D ≤ a) (hq : 1 ≤ q) :
    6*q*a + 4*D ≤ 8*q*a := by
  have := Nat.mul_le_mul_right a hq
  rw [Nat.mul_assoc, Nat.mul_assoc 8 q a]
  omega

theorem radius (a K k H : Nat) (hk : k ≤ K) (h : 2+K+4*a*(K+1) ≤ H) :
    2+k+4*a*(k+1) ≤ H := by
  have : 4*a*(k+1) ≤ 4*a*(K+1) := Nat.mul_le_mul_left (4*a) (Nat.succ_le_succ hk)
  omega

/-- A cell is at least half the uniform share under the stronger reserve. -/
theorem per_phase (a q N c : Nat) (ha : 12*q ≤ a) (hp : 0 < a)
    (h : a*N ≤ a*(q*c) + 6*q*N) : N ≤ 2*(q*c) := by
  have cap := Nat.mul_le_mul_right N ha
  have fin : a*N ≤ a*(2*(q*c)) := by
    rw [← Nat.mul_assoc, Nat.mul_comm a 2, Nat.mul_assoc]
    rw [Nat.mul_assoc 12 q N] at cap
    rw [Nat.mul_assoc 6 q N] at h
    omega
  exact Nat.le_of_mul_le_mul_left fin hp

#print axioms boxes
#print axioms split
#print axioms inside
#print axioms outside
#print axioms half
#print axioms rounds
#print axioms backwards
#print axioms distortion
#print axioms relative_loss
#print axioms final_depth
#print axioms tail_charge
#print axioms mixture
#print axioms radius
#print axioms per_phase

end Primorial.MixingRadius
