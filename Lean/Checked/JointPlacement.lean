import Std

/-! Squared norms, resolution chains, incompatible phases, counting, padding and the rail bound. -/
namespace Primorial.JointPlacement

theorem opposite (x y : Int) :
    (x+y)^2+(x-y)^2 = 2*(x^2+y^2) := by grind

theorem pair_bound (a b : Int) :
    (a+b)^2 ≤ 2*(a^2+b^2) := by
  have := Int.sq_nonneg (a-b)
  grind

theorem shift_layer (u v w : Int) :
    (v-u)+(w-v) = w-u := by omega

theorem telescope (a b c d : Int) :
    (b-a)+(c-b)+(d-c) = d-a := by omega

theorem stage (a b c x y : Int) (h₁ : b-a ≤ x) (h₂ : c-b ≤ y) :
    c ≤ a+x+y := by omega

theorem ratio_mean (x y n : Nat) (h : x+y ≤ n+n) :
    x ≤ n ∨ y ≤ n := by omega

theorem conflict (t : Nat) (h₂ : t%2 ≠ 0) (h₃ : t%3 ≠ 0) :
    t%6 = 1 ∨ t%6 = 5 := by omega

theorem costs : 2*14 > 21 ∧ 2*6 ≤ 21 ∧ 2*2 ≤ 21 := by decide

theorem last_prime (p b : Nat) (hp : 0 < p) (h : p*p ≤ p*(b*b)) :
    p ≤ b*b := Nat.le_of_mul_le_mul_left h hp

theorem arc (d : Nat) : d ≤ 6*(2*(d/6)+1) := by omega

theorem alignment (u v m : Int) (h : 2*u ≥ m) (hm : 0 ≤ m) :
    m^2 ≤ 4*(u^2+v^2) := by
  have := Int.mul_self_le_mul_self hm h
  have := Int.sq_nonneg v
  grind

theorem scaling (m a b : Int) :
    m^2*(a^2+b^2) = (m*a)^2+(m*b)^2 := by grind

theorem quarter (q j : Int) : 4*j*(q-j) ≤ q^2 := by
  have := Int.sq_nonneg (q-2*j)
  grind

theorem rail_square (w n j q : Int) :
    w^2*(j*(q-j)*n^2) = (w*n)^2*j*(q-j) := by grind

theorem half_turn : 16*15*15 = 60^2 ∧ 8*60 = 2*(16*15) := by decide

#print axioms opposite
#print axioms pair_bound
#print axioms shift_layer
#print axioms telescope
#print axioms stage
#print axioms ratio_mean
#print axioms conflict
#print axioms costs
#print axioms last_prime
#print axioms arc
#print axioms alignment
#print axioms scaling
#print axioms quarter
#print axioms rail_square
#print axioms half_turn

end Primorial.JointPlacement
