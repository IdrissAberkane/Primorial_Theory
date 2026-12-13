import Std

/-! Integer components of the periodic gap calculation. -/
namespace Primorial.DirectionalGaps

theorem interval_hit (x y L : Int) :
    (y - L < x ∧ x ≤ y) ↔ (0 ≤ y - x ∧ y - x < L) := by omega

theorem last_start (x y z L : Int) (hz : y < z) :
    (y - L < x) ↔ (y < min z (x + L)) := by omega

theorem split_gap (g L : Nat) :
    min g L + (g - L) = g := by omega

theorem visits (x y L M : Int) :
    (y - L < x + M ∧ x + M ≤ y) ↔ (y - M - L < x ∧ x ≤ y - M) := by omega

theorem count_indices (a b k : Int) :
    max 0 (a - (b-k)) = max 0 (k - (b-a)) := by omega

theorem gap_window (x z L : Int) :
    (∃ y : Int, x ≤ y - L ∧ y < z) ↔ L < z - x := by
  constructor
  · rintro ⟨y, h, h'⟩
    omega
  · intro h
    exact ⟨x + L, by omega, by omega⟩

theorem deficit_step (m k : Nat) :
    (k+1-m) - (k-m) = if m ≤ k then 1 else 0 := by
  split <;> omega

theorem layer_cost (z x L : Int) :
    max 0 (z-(x+L)) = max 0 ((z-x)-L) := by omega

theorem lap_shift (x z M : Int) : (z + M) - x = z - x + M := by omega

theorem balanced_bounds (n m q b : Nat)
    (lo : q * b ≤ n) (hi : n < q * (b + 1))
    (hm : q * m < n + q) (hn : n < q * m + q) : b ≤ m ∧ m ≤ b+1 := by
  rw [Nat.mul_add, Nat.mul_one] at hi
  constructor
  · apply Classical.byContradiction
    intro ht
    have H := Nat.mul_le_mul_left q (show m+1 ≤ b by omega)
    rw [Nat.mul_add, Nat.mul_one] at H
    omega
  · apply Classical.byContradiction
    intro ht
    have H := Nat.mul_le_mul_left q (show b+2 ≤ m by omega)
    rw [Nat.mul_add, Nat.mul_succ, Nat.mul_one] at H
    omega

theorem phase_exists (u v q : Int) (h : u - v < q) :
    0 ≤ u - v → v ≤ u ∧ u < v + q := by omega

theorem floor_phase (c t q r : Nat) (hq : 0 < q)
    (h₁ : c*q ≤ t + r) (h₂ : t+r < c*q + q) :
    (t+r)/q = c := by
  apply Nat.le_antisymm
  · apply Nat.le_of_lt_succ
    rw [Nat.div_lt_iff_lt_mul hq, Nat.succ_mul]
    exact h₂
  · exact (Nat.le_div_iff_mul_le hq).mpr h₁

theorem min_growth (s L q : Nat) (h : 1 ≤ L) :
    min q (min q s + (L-1)) = min q (s + L - 1) := by omega

theorem fringe (q m r : Nat) (hm : 2 ≤ m) (hm' : m+2 ≤ q)
    (hr' : r < q) :
    m - ((m-r) + (m-(q-r))) = 1 ↔ r = 1 ∨ r+1 = q := by omega

theorem strict_gain (s L q : Nat) (h : 2 ≤ L) (hs : s + L ≤ q) :
    min q (s+2+(L-2)) > s+(L-1) := by omega

theorem one_short (s q : Nat) (h : s+1 = q) : min q (s+1) = q := by omega

theorem thirteen : (List.range 5).map (fun i => (5*i)%13) = [0,5,10,2,7] := by decide

#print axioms interval_hit
#print axioms last_start
#print axioms split_gap
#print axioms visits
#print axioms count_indices
#print axioms gap_window
#print axioms deficit_step
#print axioms layer_cost
#print axioms lap_shift
#print axioms balanced_bounds
#print axioms phase_exists
#print axioms floor_phase
#print axioms min_growth
#print axioms fringe
#print axioms strict_gain
#print axioms one_short
#print axioms thirteen

end Primorial.DirectionalGaps
