import Std

/-! Chapter 13. Signed trit charges, finite periodic differences and
    the arithmetic of the missing-population window test. -/
namespace Primorial.ShellCharge

theorem single_bonus (q : Int) :
    3*(q+1) - (3*q+1) = 2 ∧ 3*q - (3*q+1) = -1 := by omega

theorem double_debit (q : Int) :
    3*(q+1) - (3*q+2) = 1 ∧ 3*q - (3*q+2) = -2 := by omega

theorem charge (n a b c : Int) :
    3*(n+a) - ((n+a)+(n+b)+(n+c)) = 3*a - (a+b+c) := by omega

theorem sibling_energy (a b c : Int) :
    3*(a*a + b*b + c*c) - (a+b+c)^2 =
      (b-a)^2 + (c-b)^2 + (a-c)^2 := by grind

theorem orthogonal (t a b c : Int) (h : a+b+c=0) :
    (t+a)^2 + (t+b)^2 + (t+c)^2 = 3*t^2 + a^2+b^2+c^2 := by grind

theorem root_slope (k : Int) :
    (3*k)^2*((1: Int)^2+0^2+(-1)^2) = 9*(2*k^2) := by grind

theorem affine_lifts (x b j n : Int) :
    b*(x+3*j*n)-1 = (b*x-1)+3*(b*j)*n := by grind

theorem nonzero_solution {α : Type} (V : α → α) (h g : α → Rat)
    (step : ∀ a, h a - h (V a) = g a) (a : α) (ha : g a ≠ 0) :
    ∃ b, h b ≠ 0 := by
  by_cases z : h a = 0
  · exact ⟨V a, fun w => ha (by rw [← step a, z, w, Rat.sub_self])⟩
  · exact ⟨a,z⟩

theorem period_sum (f : Nat → Int) (v n : Nat) :
    ((List.range n).map fun i => f (v+i+1) - f (v+i)).sum =
      f (v+n)-f v := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [List.range_succ, List.map_append, List.sum_append, ih]
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil, Nat.add_succ, Nat.add_zero]
    omega

theorem cycle_zero (f : Nat → Int) (v n : Nat) (hp : f (v+n) = f v) :
    ((List.range n).map fun i => f (v+i+1) - f (v+i)).sum = 0 := by
  rw [period_sum,hp,Int.sub_self]

theorem aa_period (v : Nat) :
    (v+9)/3 = v/3+3 ∧ (v+9)%3 = v%3 := by omega

theorem window_sizes (n : Nat) : n/2 + (n+3)/4 + (n+1)/4 = n := by omega

theorem window_step (A C T U D : Int) (h : D = A+C+T) :
    3*D = U + 3*T + (3*A+3*C-U) := by omega

theorem complement (n m a : Int) :
    3*(n-a)-(3*n-m) = -(3*a-m) := by omega

theorem mixed_norm (r : Rat) :
    (1-r*r)^2 - (1-r*r)*(r-r*r) + (r-r*r)^2 = (1-r)^2*(1+r+r*r) := by
  grind

theorem triple_weights (wa wc c b a : Rat) :
    (wa+wc)*(a+b+c) + wa*(3*a-(a+b+c)) + wc*(3*c-(a+b+c)) =
      3*(wa*a + wc*c) := by grind

theorem high_triple (j : Nat) (hj : 20 ≤ j) :
    (18*j+16)*250 ≤ (12*j+10)*376 ∧
    (18*j+16)*484 ≤ (24*j+4)*376 := by omega

theorem strict_roots :
    (376:Nat)^9*1000^8 < 250^9*1583^8 ∧
    (376:Nat)^9*1000^8 < 484^9*753^8 ∧
    (1:Nat)^9*1000^8 < 4^9*211^8 ∧
    1583+753 < (3:Nat)*(1000-211-10) := by decide

def hit : Nat → Nat → Bool
  | 0, u => u == 1
  | t+1, u => if u == 1 then true else
      if u%2 == 0 then hit t (3*u/2)
      else if u%4 == 1 then hit t ((3*u+1)/4)
      else hit t ((u+1)/4)

def depth : Nat → Nat → Nat
  | 0, _ => 0
  | t+1, u => if u == 1 then 0 else
      if u%2 == 0 then 1 + depth t (3*u/2)
      else if u%4 == 1 then 1 + depth t ((3*u+1)/4)
      else depth t ((u+1)/4)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1500000 in
theorem initial_odds : ((List.range 60).all fun i =>
    hit 100 (i+1) && decide (depth 100 (i+1) ≤ 42)) = true ∧
    depth 100 49 = 42 := by decide

theorem signed_test (u f : Int) (hu : 0 ≤ u) (h : u ≤ 100*f) (hf : f ≤ 0) :
    u = 0 := by omega

#print axioms single_bonus
#print axioms double_debit
#print axioms charge
#print axioms sibling_energy
#print axioms orthogonal
#print axioms root_slope
#print axioms affine_lifts
#print axioms nonzero_solution
#print axioms period_sum
#print axioms cycle_zero
#print axioms aa_period
#print axioms window_sizes
#print axioms window_step
#print axioms complement
#print axioms mixed_norm
#print axioms triple_weights
#print axioms high_triple
#print axioms strict_roots
#print axioms initial_odds
#print axioms signed_test

end Primorial.ShellCharge
