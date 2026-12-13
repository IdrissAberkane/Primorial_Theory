import Std

/-! Arithmetic components of the SG complexity of an ACV address. -/
namespace Primorial.FrontierRigidity

theorem affine_cut (D e n a b k c : Int)
    (h : D*b=e*a-c) (g : D*k=e*(a+D*n)-c) (hp : 0 < D) :
    k-1=(b-1)+e*n := by
  apply Int.eq_of_mul_eq_mul_left (show D ≠ 0 by omega)
  grind

theorem vertical_lift (D M a n B : Int)
    (h : 3*D*B=(M-1)*(3*a-1)) :
    3*(a+D*(M*n+B))-1=M*(3*(a+D*n)-1) := by grind

theorem block_bounds (D a : Nat) (h : 1 ≤ a) (j : a ≤ D) :
    1 ≤ 3*a-1 ∧ 3*a-1 < 3*D := by omega

theorem transitions (r : Nat) :
    3*(3^r : Int)+(-1)^(r+1) =
    2*(3^r : Int)+(3^r-(-1)^r) := by rw [Int.pow_succ]; grind

theorem binary_block : ((4^3-1)*8)/9 = 56 ∧ 56*2+1=113 := by decide

theorem pump_bound (t p r j : Nat) (h : t=p*j+r) (k : r < p) (e : 1 ≤ j) :
    p ≤ p+r ∧ p+r < 2*p ∧ t=(p+r)+p*(j-1) := by
  obtain ⟨i,hi⟩ := Nat.exists_eq_add_of_le e
  rw [hi, Nat.mul_add, Nat.mul_one] at h
  rw [show j-1=i by omega]
  omega

theorem run_invariant (R T J p n : Int) :
    p*(R+n*J)-J*(T+n*p) = p*R-J*T := by grind

theorem binary_ceiling (v k R : Nat) (h : R ≤ 2*v+2*k) (e : v < 3*k) :
    R ≤ 8*k := by omega

theorem one_horizontal (v a b j : Nat)
    (ha : a=1+3*j) (hv : v=a+b) :
    1+6*j+2*b=2*v-1 ∧ 1+2*j+2*b=2*v-1-4*j := by omega

theorem slack (n t v k : Nat) (h : t ≤ 3*k) (g : n+3*k ≤ v) :
    n+t ≤ v := by omega

theorem rounding (n d t u : Int)
    (h : n ≤ u) (j : u < n+3*d) (p : 0 ≤ t) (q : t ≤ 3*d) :
    -3*d ≤ n+t-u ∧ n+t-u ≤ 3*d := by omega

theorem simplex_gap (v k : Int) : (v+3*k)-(v-3*k) = 6*k := by omega

theorem scaled_sum (n x y : Int) (h : 2*x=n+y) :
    2*(x*n)-n*n=n*y := by grind

theorem mean_identity (n d : Int) (h : 6*n=3*d-2*n) : 8*n=3*d := by omega

theorem variance_identity (n d : Int) (h : 36*n=9*d+4*n) : 32*n=9*d := by omega

end Primorial.FrontierRigidity
#print axioms Primorial.FrontierRigidity.affine_cut
#print axioms Primorial.FrontierRigidity.vertical_lift
#print axioms Primorial.FrontierRigidity.block_bounds
#print axioms Primorial.FrontierRigidity.transitions
#print axioms Primorial.FrontierRigidity.binary_block
#print axioms Primorial.FrontierRigidity.pump_bound
#print axioms Primorial.FrontierRigidity.run_invariant
#print axioms Primorial.FrontierRigidity.binary_ceiling
#print axioms Primorial.FrontierRigidity.one_horizontal
#print axioms Primorial.FrontierRigidity.slack
#print axioms Primorial.FrontierRigidity.rounding
#print axioms Primorial.FrontierRigidity.simplex_gap
#print axioms Primorial.FrontierRigidity.scaled_sum
#print axioms Primorial.FrontierRigidity.mean_identity
#print axioms Primorial.FrontierRigidity.variance_identity
