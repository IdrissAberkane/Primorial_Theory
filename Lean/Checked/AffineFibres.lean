import Std

/-! Arithmetic in modular slices and the integer cost of a missing cell. -/
namespace Primorial.AffineFibres

theorem mode (u j x y : Nat) :
    u*(x+y) + j*(x+5*y) = (u+j)*x + (u+5*j)*y := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.mul_assoc]
  ac_rfl

theorem mode_closes (x y : Nat) :
    (9*(x+y) + 3*(x+5*y)) % 12 = 0 := by omega

theorem mode_obstruction (x y : Nat) :
    (x+5*y) % 4 = (x+y) % 4 := by omega

theorem kernel_difference (x y z w : Nat) (h : (x+y)%12 = (z+w)%12) :
    (x+5*y)%12 = (z+5*w)%12 ↔ y%3 = w%3 := by omega

theorem full_lift (b r : Nat) (h : b%4 = r%4) :
    ∃ x y : Nat, (x+y)%12 = b%12 ∧ (x+5*y)%12 = r%12 := by
  let y := (r%12 + 12 - b%12) / 4
  refine ⟨b%12+12-y, y, ?_, ?_⟩ <;> unfold y <;> omega

theorem prime_square (t : Nat) : (2*t)%4 = 0 ↔ t%2 = 0 := by omega

theorem counts (v : List Nat) (h : v = [1,2,2,1,0]) :
    v.sum = 6 ∧ (v.map (fun x => x*x)).sum = 10 := by
  subst v
  decide

theorem doubled (a b : Nat) :
    (a+b)*(a+b) = a*a + b*b + 2*(a*b) := by
  simp only [Nat.add_mul, Nat.mul_add, Nat.two_mul, Nat.mul_comm b a]
  ac_rfl

theorem joint_excess : 25 * (10+8+17+17+8) = 5 * (3*36+2*81) + 150 := by decide

theorem deficit (m k n e : Nat) (h : m*(n*n) ≤ (m-k)*(e+n*n)) (hk : k ≤ m) :
    k*(n*n) ≤ (m-k)*e := by
  have he : m*(n*n) = (m-k)*(n*n) + k*(n*n) := by
    rw [← Nat.add_mul, Nat.sub_add_cancel hk]
  rw [Nat.mul_add] at h
  omega

theorem one_move (a b : Nat) :
    (a+1)*(a+1) + b*b + 2*b = a*a + (b+1)*(b+1) + 2*a := by
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul, Nat.two_mul]
  ac_rfl

theorem improvement (a b : Nat) (h : b < a) :
    a*a + (b+1)*(b+1) < (a+1)*(a+1) + b*b := by
  have he := one_move a b
  omega

theorem balanced (k q r : Nat) :
    k*(q*q) + r*(2*q+1) = k*(q*q) + r*q + r*q + r := by
  simp only [Nat.mul_add, Nat.mul_one, Nat.two_mul]
  <;> ac_rfl

theorem strict_threshold (a b c : Nat) (ha : b ≤ a) (hc : a < b+2)
    (h : 2*c ≤ a-b) : c = 0 := by omega

theorem threshold_attained : (1*1+2*2+2*2+1*1+0*0) - (4*1+1*4) = 2 := by decide

end Primorial.AffineFibres
#print axioms Primorial.AffineFibres.mode
#print axioms Primorial.AffineFibres.mode_closes
#print axioms Primorial.AffineFibres.mode_obstruction
#print axioms Primorial.AffineFibres.kernel_difference
#print axioms Primorial.AffineFibres.full_lift
#print axioms Primorial.AffineFibres.prime_square
#print axioms Primorial.AffineFibres.counts
#print axioms Primorial.AffineFibres.doubled
#print axioms Primorial.AffineFibres.joint_excess
#print axioms Primorial.AffineFibres.deficit
#print axioms Primorial.AffineFibres.one_move
#print axioms Primorial.AffineFibres.improvement
#print axioms Primorial.AffineFibres.balanced
#print axioms Primorial.AffineFibres.strict_threshold
#print axioms Primorial.AffineFibres.threshold_attained
