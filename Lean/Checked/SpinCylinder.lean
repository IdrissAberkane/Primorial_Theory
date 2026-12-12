import Std

/-! Chapter 12. Integer progression and bit arithmetic, finite product
    expansions and the finite support obstruction for the temporal spins. -/
namespace Primorial.SpinCylinder

theorem affine_A (a b c d t : Nat) (ha : 2*a = 3*c+1) (hb : 2*b = 3*d) :
    2*(a+b*t) = 3*(c+d*t)+1 := by grind

theorem affine_C (a b c d t : Nat) (ha : 4*a = 3*c+1) (hb : 4*b = 3*d) :
    4*(a+b*t) = 3*(c+d*t)+1 := by grind

theorem affine_V (a b t : Nat) :
    4*(a+b*t)+1 = (4*a+1)+(4*b)*t := by grind

theorem gap_X (a b c d m : Nat) (h : a < b) (ha : m*a = 3*c+1)
    (hb : m*b = 3*d) : c < d := by
  have hh := Nat.mul_le_mul_left m (Nat.le_of_lt h)
  omega

theorem gap_V (a b : Nat) (h : a < b) : 4*a+1 < 4*b := by omega

theorem cylinder_AV (t : Nat) :
    2*(5+6*t) = 3*(3+4*t)+1 ∧ 4*(3+4*t)+1 = 13+16*t := by omega

theorem geometric_step (s l r : Nat) (hs : s + 6*l = 8*r) :
    3*s + 2*(4*r) + 6*(3*l) = 8*(4*r) := by omega

def total (xs : List Nat) (w : Nat → Int) : Int := (xs.map w).sum

theorem factor (xs : List Nat) (w : Nat → Int) (z : Int) :
    total xs (fun x => w x * z) = total xs w * z := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    unfold total at *
    simp only [List.map_cons, List.sum_cons, ih, Int.add_mul]

theorem tensor (xs ys : List Nat) (w v : Nat → Int) :
    total xs (fun x => total ys (fun y => w x * v y)) = total xs w * total ys v := by
  have h (x : Nat) : total ys (fun y => w x * v y) = w x * total ys v := by
    conv => lhs; arg 2; ext y; rw [Int.mul_comm]
    rw [factor, Int.mul_comm]
  rw [funext h]
  exact factor xs w (total ys v)

theorem weighted_margin (a b z : Int) : a*z+b*z=(a+b)*z := by grind

theorem residue_pair : 9%5=4 ∧ 9%7=2 ∧ 5+6*9=59 ∧ 3+4*9=39 ∧ 13+16*9=157 :=
  by decide

theorem distinct_slots (c r d s : Nat) (h : c+r ≤ d) (i j : Nat)
    (hi : i < r) (_hj : j < s) : c+i < d+j := by omega

theorem flip (a m : Nat) : (a + (2*m+1))%2 = 1 - a%2 := by omega

theorem unchanged (a m : Nat) : (a + 2*m)%2 = a%2 := by omega

theorem cancel (p z : Int) : p*z+(-p)*z=0 := by grind

theorem common_parity (a b : Int) :
    ((a+1)-a)*((b+1)-b)+(a-(a+1))*(b-(b+1))=2 := by grind

theorem collision (a b c d j k : Int) (ha : a+b*j=0) (hc : c+d*j=0)
    (hk : k=a*d-b*c) : k=0 := by grind

theorem product_error (x y : Int) :
    (1+x)*(1+y)-1=x+y+x*y := by grind

theorem conditional_error (c d h q : Int) :
    d*c-(q-h)=(d*c-q)+h := by grind

theorem support_defect (p s a b : Nat) (h : a+b=p) (hs : a ≤ s) :
    p-s ≤ b := by omega

theorem split_period (n q r : Int) :
    r*((n+1)*q - (n*q+r)) = r*(q-r) := by grind

end Primorial.SpinCylinder

#print axioms Primorial.SpinCylinder.affine_A
#print axioms Primorial.SpinCylinder.affine_C
#print axioms Primorial.SpinCylinder.affine_V
#print axioms Primorial.SpinCylinder.gap_X
#print axioms Primorial.SpinCylinder.gap_V
#print axioms Primorial.SpinCylinder.cylinder_AV
#print axioms Primorial.SpinCylinder.geometric_step
#print axioms Primorial.SpinCylinder.factor
#print axioms Primorial.SpinCylinder.tensor
#print axioms Primorial.SpinCylinder.weighted_margin
#print axioms Primorial.SpinCylinder.residue_pair
#print axioms Primorial.SpinCylinder.distinct_slots
#print axioms Primorial.SpinCylinder.flip
#print axioms Primorial.SpinCylinder.unchanged
#print axioms Primorial.SpinCylinder.cancel
#print axioms Primorial.SpinCylinder.common_parity
#print axioms Primorial.SpinCylinder.collision
#print axioms Primorial.SpinCylinder.product_error
#print axioms Primorial.SpinCylinder.conditional_error
#print axioms Primorial.SpinCylinder.support_defect
#print axioms Primorial.SpinCylinder.split_period
