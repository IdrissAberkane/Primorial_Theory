import Std

/-! Discrete parts of the sparse reconstruction and minimal-span arguments. -/
namespace Primorial.FrontierRecovery

theorem two_slices (p q t : Nat) (a : 2^t ≤ p) (b : 2^t ≤ q) :
    2^(t+1) ≤ p+q := by rw [Nat.pow_succ]; omega

theorem no_third (p q r t : Nat) (a : 2^t ≤ p) (b : 2^t ≤ q)
    (h : p+q+r = 2^(t+1)) : p=2^t ∧ q=2^t ∧ r=0 := by
  rw [Nat.pow_succ] at h
  omega

theorem half (m n t : Nat) (h : 2*m ≤ n) (k : n < 2^(t+1)) :
    m < 2^t := by rw [Nat.pow_succ] at k; omega

theorem peel (B x e j : Nat) (h : B+e ≤ 2^j*e) (hx : x ≤ e+B) :
    B+x+e ≤ 2^(j+1)*e := by
  rw [Nat.pow_succ, Nat.mul_comm _ 2, Nat.mul_assoc]
  omega

theorem last_site (p n z : Nat) (h : p+z=n ∨ p=n+z) :
    p+n+z ≤ 2*(p+n) := by omega

theorem opposite (a b : Int) (h : a+b=0) : b = -a := by omega

theorem square (a b c d : Nat) (ha : a ≤ 1) (hb : b ≤ 1)
    (hc : c ≤ 1) (hd : d ≤ 1) (h : a+d=b+c) :
    (a=b ∧ c=d) ∨ (a=c ∧ b=d) := by omega

theorem short_lift (a b L Q : Int) (ha : -L ≤ a ∧ a ≤ L)
    (hb : -L ≤ b ∧ b ≤ L) (h : 2*L < Q) (m : Q ∣ a-b) : a=b := by
  by_cases k : a-b > 0
  · have := Int.le_of_dvd k m
    omega
  by_cases j : a-b < 0
  · have := Int.le_of_dvd (show 0 < -(a-b) by omega) (show Q ∣ -(a-b) by obtain ⟨z,hz⟩ := m; exact ⟨-z, by rw [hz, Int.mul_neg]⟩)
    omega
  omega

theorem edge_cost (a b m n : Nat) (ha : 0 < a) (hb : 0 < b)
    (ma : m ∣ a) (nb : n ∣ b) : m+n ≤ a+b :=
  Nat.add_le_add (Nat.le_of_dvd ha ma) (Nat.le_of_dvd hb nb)

theorem three_count (a b c : Nat) :
    1+a+b+c+a*b+a*c+b*c+a*b*c = (1+a)*(1+b)*(1+c) := by grind

theorem numerical_spans : 77+55+35=167 ∧ 2*167 < 385 ∧
    1+4+6+10+4*6+4*10+6*10=145 := by decide

theorem lower_example (n t : Nat) (h : t ≤ n) :
    (n-t)+t=n := Nat.sub_add_cancel h

end Primorial.FrontierRecovery
#print axioms Primorial.FrontierRecovery.two_slices
#print axioms Primorial.FrontierRecovery.no_third
#print axioms Primorial.FrontierRecovery.half
#print axioms Primorial.FrontierRecovery.peel
#print axioms Primorial.FrontierRecovery.last_site
#print axioms Primorial.FrontierRecovery.opposite
#print axioms Primorial.FrontierRecovery.square
#print axioms Primorial.FrontierRecovery.short_lift
#print axioms Primorial.FrontierRecovery.edge_cost
#print axioms Primorial.FrontierRecovery.three_count
#print axioms Primorial.FrontierRecovery.numerical_spans
#print axioms Primorial.FrontierRecovery.lower_example
