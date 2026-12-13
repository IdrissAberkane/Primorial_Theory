import Std

/-! Local algebra of physical X renewal and ternary conditional optimization.
    Variables stand for quantities after clearing common positive denominators. -/
namespace Primorial.RenewalProtection

theorem Vscale (x : Nat) : 3*(4*x+1)+1 = 4*(3*x+1) := by omega

theorem legal_children (i : Nat) :
    (2*(3*i+2)-1)/3=2*i+1 ∧ (4*(3*i+1)-1)/3=4*i+1 := by omega

theorem first_lift (x y z r : Int) :
    x + r*y + r^2*z - r*(y + r*z + r^2*x) = (1-r^3)*x := by grind

theorem kernel_mean (a c d v : Int) (h : 3*d = a+c) :
    0 + c*v + a*v = 3*d*v := by grind

theorem child_example : (2*11-1)/3 = (7 : Nat) ∧ 3*7+1=22 ∧ 3*11+1=34 := by decide

theorem optimum (x y z b e : Int) :
    (b-e)*x + b*y + (b+e)*z = b*(x+y+z)+e*(z-x) := by grind

theorem local_gap (x y z a b c p e : Int) (h : a+b+c = 3*p) :
    p*(x+y+z)+e*(z-x)-(a*x+b*y+c*z) = (a-p+e)*(y-x)+(p+e-c)*(z-y) := by grind

theorem nonnegative (x y z a b c p e : Int) (h : a+b+c = 3*p)
    (lo : p-e ≤ a) (hi : c ≤ p+e) (hx : x ≤ y) (hy : y ≤ z) :
    a*x+b*y+c*z ≤ p*(x+y+z)+e*(z-x) := by
  have h1 := Int.mul_nonneg (show 0 ≤ a-p+e by omega) (show 0 ≤ y-x by omega)
  have h2 := Int.mul_nonneg (show 0 ≤ p+e-c by omega) (show 0 ≤ z-y by omega)
  have h3 := local_gap x y z a b c p e h
  omega

theorem split_example :
    91*0 + 100*1 + 109*3 = (427 : Nat) := by decide

theorem parent_factor (a c p e w : Int) :
    p*(c*w+a*w)+e*(a*w-0) = (p*(a+c)+e*a)*w := by grind

theorem rotation (a b c x y z : Int) :
    (a*x+b*y+c*z)+(a*y+b*z+c*x)+(a*z+b*x+c*y) = (a+b+c)*(x+y+z) := by grind

theorem uniform_part (a b c m x y z : Int) :
    a*x+b*y+c*z = m*(x+y+z)+((a-m)*x+(b-m)*y+(c-m)*z) := by grind

theorem strict_drop (a b t : Int) (h : b < a) (ht : 0 < t) :
    t*b < t*a := by
  have h1 := Int.mul_pos ht (show 0 < a-b by omega)
  rw [Int.mul_sub] at h1
  omega

theorem split_depth (m n : Nat) (hn : 0 < n) :
    m = n*(m/n)+m%n ∧ m%n < n := by
  exact ⟨(Nat.div_add_mod m n).symm,Nat.mod_lt _ hn⟩

def increments (f : Nat → Int) : Nat → Int
  | 0 => 0
  | k+1 => increments f k + (f (k+1) - f k)

theorem telescope (f : Nat → Int) (k : Nat) : increments f k + f 0 = f k := by
  induction k with
  | zero => simp [increments]
  | succ k ih => rw [increments]; omega

theorem excess (a b p e : Int) (hi : a ≤ e)
    (hp : 0 ≤ p) (h : b ≤ a) : p*b ≤ p*e := by
  have h1 := Int.mul_nonneg hp (show 0 ≤ e-b by omega)
  rw [Int.mul_sub] at h1
  omega

def oddParent (x : Nat) :=
  if x%4 = 3 then (3*x+1)/2 else if x%8 = 1 then (3*x+1)/4 else (x-1)/4

def done : Nat → Nat → Nat → Bool
  | 0, x, _ => x == 1
  | fuel+1, x, k =>
    if x == 1 then true
    else if x%8 == 5 then done fuel (oddParent x) k
    else k != 0 && done fuel (oddParent x) (k-1)

set_option maxHeartbeats 1000000 in
set_option maxRecDepth 2000 in
theorem initial_odds : (List.range 1024).all (fun n => done 240 (2*n+1) 65) = true := by
  decide +kernel

theorem budget : 999197*10 + 1002*7 < (9999:Nat)*1000 := by decide

end Primorial.RenewalProtection

#print axioms Primorial.RenewalProtection.Vscale
#print axioms Primorial.RenewalProtection.legal_children
#print axioms Primorial.RenewalProtection.first_lift
#print axioms Primorial.RenewalProtection.kernel_mean
#print axioms Primorial.RenewalProtection.child_example
#print axioms Primorial.RenewalProtection.optimum
#print axioms Primorial.RenewalProtection.local_gap
#print axioms Primorial.RenewalProtection.nonnegative
#print axioms Primorial.RenewalProtection.split_example
#print axioms Primorial.RenewalProtection.parent_factor
#print axioms Primorial.RenewalProtection.rotation
#print axioms Primorial.RenewalProtection.uniform_part
#print axioms Primorial.RenewalProtection.strict_drop
#print axioms Primorial.RenewalProtection.split_depth
#print axioms Primorial.RenewalProtection.telescope
#print axioms Primorial.RenewalProtection.excess
#print axioms Primorial.RenewalProtection.initial_odds
#print axioms Primorial.RenewalProtection.budget
