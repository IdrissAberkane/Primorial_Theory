import Std

/-! Chapter 23 E. Integer components of the physical order test. -/
namespace Primorial.MasterWeights

theorem height (y n : Nat) :
    3*(y+2*n)+1 = (3*y+1)+6*n := by omega

theorem center (q a b A B : Int) :
    q*(a+b)-(A+B) = (q*a-A)+(q*b-B) := by grind

theorem moment_two (q a b A B : Int) (h : q*a=A) :
    q*(2*b+a)-(2*B+A) = 2*(q*b-B) := by grind

theorem checked_mass (Q r N v : Nat) (h : N = Q^r*v) : Q^r ∣ N :=
  ⟨v,h⟩

theorem product_step (Q a b r k u v : Nat)
    (ha : a = Q^r*u) (hb : b = Q^k*v) :
    a*b = Q^(r+k)*(u*v) := by
  rw [ha,hb,Nat.pow_add]
  grind

theorem next_order (Q r b N : Nat) (h : ¬ Q^(r+1) ∣ N)
    (hb : N = Q^r*b) : ¬ Q ∣ b := by
  rintro ⟨k,hk⟩
  apply h
  exact ⟨k,by rw [hb,hk,Nat.pow_succ,Nat.mul_assoc]⟩

theorem span (Q r B D : Nat) (h : D = r*(Q-1)+B) :
    r*(Q-1) ≤ D := by omega

theorem odd_pairs (m : Nat) :
    (2*m+1)^2 = 8*(m*(m+1)/2)+1 := by
  have t : 2*(m*(m+1)/2) = m*(m+1) := by
    rcases Nat.mod_two_eq_zero_or_one m with e|e
    · have h : m*(m+1) % 2 = 0 := by rw [Nat.mul_mod,e]; simp
      omega
    · have e' : (m+1) % 2 = 0 := by omega
      have h : m*(m+1) % 2 = 0 := by rw [Nat.mul_mod,e']; simp
      omega
  have u : (2*m+1)^2 = 4*(m*(m+1))+1 := by grind
  omega

theorem median_pair (a b c : Int) :
    b-a ≤ max (c-a) (a-c) + max (c-b) (b-c) := by omega

theorem reserve (a L u x : Nat) (h : x = a+L*u) :
    L ∣ x-a := by
  exact ⟨u,by omega⟩

theorem two_drops (a b c d : Int) :
    (a-b)-(c-d) = a-(b+c)+d := by omega

theorem extra_bits (T d q S : Nat) (h : 2*T = 4*d+(q-1)*S) :
    2*(T-2*d) = (q-1)*S := by omega

theorem assigned_mass (Q r A N : Nat) (h : N = Q^r*A) :
    A*Q^r = N := by rw [h,Nat.mul_comm]

theorem cost_example :
    2*2+(3-1)*(9+3) = 28 ∧ 2*(28-4) = 48 ∧ 2*28+2 = 58 := by decide

end Primorial.MasterWeights
#print axioms Primorial.MasterWeights.height
#print axioms Primorial.MasterWeights.center
#print axioms Primorial.MasterWeights.moment_two
#print axioms Primorial.MasterWeights.checked_mass
#print axioms Primorial.MasterWeights.product_step
#print axioms Primorial.MasterWeights.next_order
#print axioms Primorial.MasterWeights.span
#print axioms Primorial.MasterWeights.odd_pairs
#print axioms Primorial.MasterWeights.median_pair
#print axioms Primorial.MasterWeights.reserve
#print axioms Primorial.MasterWeights.two_drops
#print axioms Primorial.MasterWeights.extra_bits
#print axioms Primorial.MasterWeights.assigned_mass
#print axioms Primorial.MasterWeights.cost_example
