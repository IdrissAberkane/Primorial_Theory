import Std

/-! Chapter 23, Part K. Exact finite components of the public-clock construction. -/
namespace Primorial.PublicClocks

-- CH23.LEM012
theorem odd_square (j : Nat) :
    (2*j+1)^2 = 4*j*(j+1)+1 := by grind

theorem telescope (j : Int) :
    4*(j+1)-4*j = 4 := by grind

theorem square_nonneg (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

theorem dual_cancel (s C : Int) (h : s*s ≤ C*s) : s ≤ C ∨ s ≤ 0 := by
  by_cases hs : 0 < s
  · left
    exact Int.le_of_mul_le_mul_right h hs
  · right
    omega

-- CH23.PROP012
theorem split_loss (a b x y : Int) :
    (x*x*b + y*y*a)*(a+b) - (x+y)^2*a*b = (b*x-a*y)^2 := by grind

theorem split_nonneg (a b x y : Int) :
    (x+y)^2*a*b ≤ (x*x*b + y*y*a)*(a+b) := by
  have hp := square_nonneg (b*x-a*y)
  have he := split_loss a b x y
  have hw : (b*x-a*y)^2 = (b*x-a*y)*(b*x-a*y) := by grind
  grind

theorem level_sum (h : Nat) :
    ((List.range h).map (fun i => 2^i)).sum + 1 = (2:Nat)^h := by
  induction h with
  | zero => rfl
  | succ h ih =>
    rw [List.range_succ, List.map_append, List.sum_append, Nat.pow_succ]
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil]
    omega

theorem class_score (yes no : Nat) :
    (yes+no)^2 = (yes^2 + no^2) + 2*yes*no := by grind

-- CH23.THM015
theorem capacity_step (m t h : Nat) (hc : 2^h*t ≤ m) :
    (2^h-1)*t ≤ m := Nat.le_trans (Nat.mul_le_mul_right t (Nat.sub_le _ _)) hc

theorem boundary_step (Q T R L C q : Nat)
    (hr : R*Q ≤ C*T*L) (h : q^2*T ≤ Q) (ht : 0 < T) :
    R*q^2 ≤ C*L := by
  have hm := Nat.le_trans (Nat.mul_le_mul_left R h) hr
  have he : C*T*L = C*L*T := by grind
  rw [← Nat.mul_assoc, he] at hm
  exact Nat.le_of_mul_le_mul_right hm ht

theorem geometric (r : Nat) : 2^r + (2^r-1) = 2^(r+1)-1 := by
  have hp : (0:Nat) < 2^r := by exact Nat.pow_pos (by decide)
  rw [Nat.pow_succ]
  omega

-- CH23.COR013
theorem runs_merge (k u v r d : Nat)
    (h : r*u ≤ (1+2*k)*u + 2*k*v) (hnew : d*u ≤ 2*u + 2*v) :
    (r+d)*u ≤ (1+2*(k+1))*u + 2*(k+1)*v := by
  have hw := Nat.add_le_add h hnew
  rw [Nat.add_mul]
  have he : (1+2*k)*u + 2*k*v + (2*u + 2*v) =
      (1+2*(k+1))*u + 2*(k+1)*v := by grind
  exact he ▸ hw

theorem odd_imbalance (q h : Nat) (hq : q = 2*h+1) :
    2*(h+1) = q+1 := by omega

-- CH23.THM016
theorem tile_cost (full lost budget k s : Nat)
    (hf : full ≤ budget) (hl : lost ≤ 2*s) :
    full + lost*k ≤ budget + 2*s*k :=
  Nat.add_le_add hf (Nat.mul_le_mul_right k hl)

theorem coarse_bound (u : Nat) (hu : 2 ≤ u) :
    4*u^2 ≤ 8*(u^2-u) := by
  have h := Nat.mul_le_mul_right u hu
  rw [Nat.pow_two]
  omega

-- CH23.COR014
theorem stake (p a b : Rat) (h : a+b = 1) :
    p*(2*a)+(1-p)*(2*b) = 1+(2*p-1)*(a-b) := by grind

theorem crossing (N b d : Nat) (h : N*d*d ≤ b) (hd : 0 < d) :
    N ≤ b / (d^2) := by
  apply (Nat.le_div_iff_mul_le (Nat.pow_pos hd)).mpr
  rw [Nat.pow_two, ← Nat.mul_assoc]
  exact h

-- CH23.THM017
theorem interval_bracket (p q outer inner d edge : Int)
    (ho : p ≤ outer+d) (hi : inner-d ≤ p)
    (hu : outer ≤ q+edge) (hl : q-edge ≤ inner) :
    -(d+edge) ≤ p-q ∧ p-q ≤ d+edge := by omega

theorem posterior_tv (m L : Int) :
    m*(L-m) + (L-m)*m = 2*m*(L-m) := by grind

end Primorial.PublicClocks

#print axioms Primorial.PublicClocks.odd_square
#print axioms Primorial.PublicClocks.telescope
#print axioms Primorial.PublicClocks.square_nonneg
#print axioms Primorial.PublicClocks.dual_cancel
#print axioms Primorial.PublicClocks.split_loss
#print axioms Primorial.PublicClocks.split_nonneg
#print axioms Primorial.PublicClocks.level_sum
#print axioms Primorial.PublicClocks.class_score
#print axioms Primorial.PublicClocks.capacity_step
#print axioms Primorial.PublicClocks.boundary_step
#print axioms Primorial.PublicClocks.geometric
#print axioms Primorial.PublicClocks.runs_merge
#print axioms Primorial.PublicClocks.odd_imbalance
#print axioms Primorial.PublicClocks.tile_cost
#print axioms Primorial.PublicClocks.coarse_bound
#print axioms Primorial.PublicClocks.stake
#print axioms Primorial.PublicClocks.crossing
#print axioms Primorial.PublicClocks.interval_bracket
#print axioms Primorial.PublicClocks.posterior_tv
