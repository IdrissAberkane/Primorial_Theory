import Std

/-! Chapter 11. Finite first-passage cuts, rational weights, steering and tails.
    The large residue table is checked separately by the Python certificate. -/
namespace Primorial.BandPressure

/-- A finite cut below mass p, with n leaves and individual upper bound U.
    A unary node is allowed where no horizontal child is present. -/
inductive Cut (U : Rat) : Rat → Nat → Prop where
  | leaf {p : Rat} (h : p ≤ U) : Cut U p 1
  | unary {p a : Rat} {m : Nat} (h : p ≤ a) (l : Cut U a m) : Cut U p m
  | fork {p a b : Rat} {m n : Nat} (h : p ≤ a+b) (l : Cut U a m)
      (r : Cut U b n) : Cut U p (m+n)

theorem cut_bound {U p : Rat} {n : Nat} (h : Cut U p n) :
    p ≤ (n:Rat) * U := by
  induction h with
  | leaf h => simpa using h
  | unary h _ ih => exact Rat.le_trans h ih
  | fork h _ _ il ir =>
    rw [Rat.natCast_add, Rat.add_mul]
    grind

theorem split_weight (p a b w : Rat) (h : p ≤ a+b) (hw : 0 ≤ w) :
    w*p ≤ w*a+w*b := by
  rw [← Rat.mul_add]
  exact Rat.mul_le_mul_of_nonneg_left h hw

theorem depth_discount (r : Rat) (h₀ : 0 ≤ r) (h₁ : r ≤ 1) (d n : Nat) :
    r^(d+n) ≤ r^d := by
  induction n with
  | zero => exact Rat.le_refl
  | succ n ih =>
    rw [← Nat.add_assoc, Rat.pow_succ r (d+n)]
    have h := Rat.mul_le_mul_of_nonneg_left h₁ (Rat.pow_nonneg (n:=d+n) h₀)
    rw [Rat.mul_one] at h
    exact Rat.le_trans h ih

def floorTest (n b d : Nat) : Prop :=
  n^10 * d^9 ≤ 1048576^10 * b^9 ∧ 1048576^10 * b^9 < (n+1)^10 * d^9

theorem grid_floors :
    floorTest 301124 1 4 ∧ floorTest 1510365 3 2 ∧ floorTest 809384 3 4 := by
  unfold floorTest
  decide

theorem root_ratio : 252757219 < 291 * 868751 := by decide

theorem row_growth (p fV fX v x w : Rat) (hv : 0 ≤ fV) (hx : 0 ≤ fX)
    (lv : 301124 ≤ 1048576*v) (lx : w ≤ 1048576*x)
    (row : 1001 * 1048576 * p ≤ 1000*(301124*fV + w*fX)) :
    (1001/1000)*p ≤ v*fV + x*fX := by
  have v' := Rat.mul_le_mul_of_nonneg_right lv hv
  have x' := Rat.mul_le_mul_of_nonneg_right lx hx
  grind

theorem minimum_lift (v x fV lo fX : Rat) (h : lo ≤ fX) (hx : 0 ≤ x) :
    v*fV + x*lo ≤ v*fV + x*fX := by
  have h' := Rat.mul_le_mul_of_nonneg_left h hx
  grind

theorem steering_budget (q k v : Nat) (hq : 1 ≤ q) (hk : k = 2 ∨ k = 3)
    (hv : 9*q+1 ≤ v) : 2*(k-1)+3*(3*q-1) ≤ v := by
  omega

theorem power_of_three_budget (r k v : Nat) (hk : k = 2 ∨ k = 3)
    (hv : 9*3^r+1 ≤ v) : 2*(k-1)+3*(3*3^r-1) ≤ v := by
  exact steering_budget (3^r) k v (Nat.pow_pos (by decide)) hk hv

theorem shrink_margin : (32:Nat)^12 < 2*31^12 := by decide

theorem slope_bounds : (2:Nat)^3 < 3^2 ∧ (3:Nat)^5 < 2^8 := by decide

theorem steering_scale (q H : Nat) (hh : 2^(18*q+13) ≤ H) :
    128 ≤ H / 2^(18*q+6) := by
  apply (Nat.le_div_iff_mul_le (by exact Nat.pow_pos (by decide : 0 < 2))).mpr
  rw [Nat.mul_comm, show (128:Nat) = 2^7 from by decide, ← Nat.pow_add]
  exact hh

def block (r : Rat) : Nat → Rat
  | 0 => 0
  | n+1 => block r n + r^n

theorem sum_exponents (r : Rat) (j n : Nat) :
    r^(j+n) = r^j * r^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [← Nat.add_assoc, Rat.pow_succ r (j+n), ih, Rat.pow_succ r n, Rat.mul_assoc]

theorem tail_block (r : Rat) (j n : Nat) :
    (1-r) * (r^j * block r n) = r^j - r^(j+n) := by
  induction n with
  | zero => simp [block, Rat.sub_self]
  | succ n ih =>
    rw [block, ← Nat.add_assoc, Rat.pow_succ r (j+n), sum_exponents r j n]
    rw [sum_exponents r j n] at ih
    grind

theorem separated_bands (n m : Nat) (h : n < m) : 4*2^(2*n) ≤ 2^(2*m) := by
  rw [show (4:Nat) = 2^2 from by decide, ← Nat.pow_add]
  exact Nat.pow_le_pow_right (by decide) (by omega)

end Primorial.BandPressure
#print axioms Primorial.BandPressure.cut_bound
#print axioms Primorial.BandPressure.split_weight
#print axioms Primorial.BandPressure.depth_discount
#print axioms Primorial.BandPressure.grid_floors
#print axioms Primorial.BandPressure.root_ratio
#print axioms Primorial.BandPressure.row_growth
#print axioms Primorial.BandPressure.minimum_lift
#print axioms Primorial.BandPressure.steering_budget
#print axioms Primorial.BandPressure.power_of_three_budget
#print axioms Primorial.BandPressure.shrink_margin
#print axioms Primorial.BandPressure.slope_bounds
#print axioms Primorial.BandPressure.steering_scale
#print axioms Primorial.BandPressure.sum_exponents
#print axioms Primorial.BandPressure.tail_block
#print axioms Primorial.BandPressure.separated_bands
