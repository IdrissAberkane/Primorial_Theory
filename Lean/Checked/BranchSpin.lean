import Std

/-! Chapter 12. Arithmetic branches. Cleared affine maps, sign counts,
    composition of binary kernels, sector transitions and cyclic type algebra. -/
namespace Primorial.BranchSpin

theorem power_three_odd (g : Nat) : ∃ t, 3^g = 2*t+1 := by
  induction g with
  | zero => exact ⟨0,rfl⟩
  | succ g ih =>
    obtain ⟨t, h⟩ := ih
    exact ⟨3*t+1, by rw [Nat.pow_succ, h]; omega⟩

theorem sign_excess (t : Nat) :
    (t+1)+t = 2*t+1 ∧ (t+1)-t = 1 := by omega

theorem even_shift (a b : Int) :
    a*b + (-a)*b = 0 := by grind

theorem adjacent_branches (t : Nat) :
    let x := 7+18*t
    let V := fun y : Nat => 4*y+1
    let A := fun y : Nat => (2*y-1)/3
    let C := fun y : Nat => (4*y-1)/3
    C (V (C x)) = 49+128*t ∧ A (V (A (V x))) = 51+128*t := by
  dsimp
  omega

theorem boundary_step (q a b i j : Nat)
    (h₂ : a < (i+1)*q)
    (h₃ : j*q ≤ b) (h₄ : a ≤ b) (h₅ : i < j) :
    ∃ h ≤ b-a, a+h = (i+1)*q := by
  have he : (i+1)*q ≤ j*q := Nat.mul_le_mul_right q h₅
  exact ⟨(i+1)*q-a, by omega, by omega⟩

def same (r : Rat) := (1+r)/2
def flip (r : Rat) := (1-r)/2

theorem two_same (r : Rat) : 2*same r = 1+r := by
  unfold same
  have h := Rat.div_mul_cancel (a := 1+r) (b := 2) (by decide)
  grind

theorem two_flip (r : Rat) : 2*flip r = 1-r := by
  unfold flip
  have h := Rat.div_mul_cancel (a := 1-r) (b := 2) (by decide)
  grind

theorem stationary_sign (r : Rat) :
    same r + flip r = 1 ∧ same r - flip r = r := by
  have a := two_same r
  have b := two_flip r
  grind

theorem compose_sign (r s : Rat) :
    same r * same s + flip r * flip s = same (r*s) := by
  have a := two_same r
  have b := two_same s
  have c := two_flip r
  have d := two_flip s
  have e := two_same (r*s)
  have f := congrArg (fun x : Rat => x * (2*same s)) a
  have g := congrArg (fun x : Rat => x * (2*flip s)) c
  have h := congrArg (fun x : Rat => (1+r) * x) b
  have i := congrArg (fun x : Rat => (1-r) * x) d
  grind

theorem gap_product (r : Rat) (k l : Nat) : r^k*r^l = r^(k+l) := by
  induction l with
  | zero => simp
  | succ l ih =>
    rw [Rat.pow_succ r l, ← Rat.mul_assoc, ih, ← Nat.add_assoc, Rat.pow_succ r (k+l)]

def sector (i j : Nat) : Nat :=
  ([0,1,2,3].filter (fun d => (4*i+d)%3 == j)).length

theorem sector_counts : ∀ i j : Fin 3,
    sector i.val j.val = if i=j then 2 else 1 := by decide

theorem lumped : sector 0 1 = 1 ∧ sector 2 1 = 1 ∧
    sector 1 1 = 2 ∧ sector 1 0 + sector 1 2 = 2 := by decide

theorem stationary_pair (a b : Nat) (h : a = 2*b) :
    3*a+2*b=4*a ∧ a+2*b=4*b := by omega

def middle : Nat → Nat
  | 0 => 1
  | j+1 => middle j + 4^j

theorem middle_lag (j : Nat) : 3*middle j = 4^j+2 := by
  induction j with
  | zero => rfl
  | succ j ih =>
    rw [middle, Nat.pow_succ]
    omega

theorem covariance_num (j : Nat) : 3*middle j - 4^j = 2 := by
  have h := middle_lag j
  omega

theorem cyclic_cells (m k h : Nat) (hk : h ≤ k) (hm : k+h ≤ m) :
    (m-k-h)+h+h+(k-h) = m ∧ h+(k-h) = k := by omega

theorem balance_root (u r : Rat) :
    3*r^2 = (u-r)*(1-u-r) ↔ 2*r^2+r = u*(1-u) := by
  grind

theorem difference (r s : Rat) :
    2*r^2+r-(2*s^2+s)=(r-s)*(1+2*(r+s)) := by grind

theorem stationary_type :
    3*1^2=(2-1)*(6-2-1) ∧ (6-2-1)+1+1+(2-1)=6 := by decide

end Primorial.BranchSpin

#print axioms Primorial.BranchSpin.power_three_odd
#print axioms Primorial.BranchSpin.sign_excess
#print axioms Primorial.BranchSpin.even_shift
#print axioms Primorial.BranchSpin.adjacent_branches
#print axioms Primorial.BranchSpin.boundary_step
#print axioms Primorial.BranchSpin.two_same
#print axioms Primorial.BranchSpin.two_flip
#print axioms Primorial.BranchSpin.stationary_sign
#print axioms Primorial.BranchSpin.compose_sign
#print axioms Primorial.BranchSpin.gap_product
#print axioms Primorial.BranchSpin.sector_counts
#print axioms Primorial.BranchSpin.lumped
#print axioms Primorial.BranchSpin.stationary_pair
#print axioms Primorial.BranchSpin.middle_lag
#print axioms Primorial.BranchSpin.covariance_num
#print axioms Primorial.BranchSpin.cyclic_cells
#print axioms Primorial.BranchSpin.balance_root
#print axioms Primorial.BranchSpin.difference
#print axioms Primorial.BranchSpin.stationary_type
