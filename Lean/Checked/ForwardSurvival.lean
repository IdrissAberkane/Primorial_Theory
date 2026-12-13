import Std

/-! A common-cost ACV packet, exact leaf quotas, binary factors and error bounds. -/
namespace Primorial.ForwardSurvival

def seed (T j : Nat) : Nat := ((8 * 4^T - 2 * 4^(T-(1+3*j))) / 3 + 2) / 6

theorem quota (m t : Nat) (hm : 1 ≤ m) (h : 1 + 3 * (m-1) ≤ t) :
    3*m - 2 ≤ t := by omega

theorem budget (m i : Nat) (hi : i < m) : 1 + 3*i ≤ 3*m-2 := by omega

theorem nine : (List.range 9).map (fun i => seed 25 i % 9) =
    [5,3,1,8,6,4,2,0,7] := by decide

theorem last_trit (x y : Nat) (h : x = 3*y) : x%3 = 0 := by omega

theorem precision (k m r : Nat) (h : k ≤ m) :
    3^(m+r) = (3:Nat)^(k+r) * 3^(m-k) := by
  rw [← Nat.pow_add]; congr 1; omega

theorem full_rows (n p c Q : Nat) (h : n = p * (Q*c)) :
    p * Q ∣ n := by exact ⟨c, by rw [h, Nat.mul_assoc]⟩

def oddRows (k : Nat) : List Nat :=
  (List.range 9).filter (fun i => (seed 25 i)%3 == k)

theorem joint_quota :
    (oddRows 0).map (fun i => (2*(seed 25 i)/3)%3) = [2,1,0] ∧
    (oddRows 1).map (fun i => ((4*(seed 25 i)-1)/3)%3) = [1,2,0] ∧
    (List.range 9).map (fun i => (4*(seed 25 i)-1)%3) =
       [1,2,0,1,2,0,1,2,0] := by decide

theorem two_completions (u b : Int) :
    u*b + u = u*(1+b) := by grind

theorem excess (p q : Int) :
    p*3 + (q-p)*1 = q+2*p := by omega

theorem code_zero (j k t : Nat) (h : k = j ∨ k = j+1) (g : t = 3^j) :
    3^k ≤ 3*t := by
  rcases h with e|e
  · rw [e, g]; omega
  · rw [e, g, Nat.pow_succ, Nat.mul_comm]; omega

theorem signed_sum (a b m u : Int) (h : m = a+b) :
    m-u = (a-u)+b := by omega

theorem seed_identity (x T r : Int) (h : 3*x = 8*T - 2*r) :
    3*(x+2) = 8*T+6-2*r := by omega

theorem product_error (x b m : Int) :
    (m-x)-b = m-(x+b) := by omega

theorem sum_tail (S N : Int) (h : 64*S - S = 64*N-1) : 63*S ≤ 64*N := by omega

theorem ratio_control (a b x y : Int) (h : a ≤ b) (hy : 0 ≤ y) (hx : x = a*y) :
    x ≤ b*y := by rw [hx]; exact Int.mul_le_mul_of_nonneg_right h hy

theorem sign_margin (m j : Int) : (2*j - m)^2 = 4*j^2-4*m*j+m^2 := by grind

theorem half_variance (m j : Int) :
    (2*j - m)^2 = (2*(m-j)-m)^2 := by grind

theorem likelihood_crossing (x a : Int) :
    2*a*x - a^2 = x^2-(x-a)^2 := by grind

theorem separation (j m h : Int) (hh : h ≤ 2*j-m) : m + h ≤ 2*j := by omega

end Primorial.ForwardSurvival

#print axioms Primorial.ForwardSurvival.quota
#print axioms Primorial.ForwardSurvival.budget
#print axioms Primorial.ForwardSurvival.nine
#print axioms Primorial.ForwardSurvival.last_trit
#print axioms Primorial.ForwardSurvival.precision
#print axioms Primorial.ForwardSurvival.full_rows
#print axioms Primorial.ForwardSurvival.joint_quota
#print axioms Primorial.ForwardSurvival.two_completions
#print axioms Primorial.ForwardSurvival.excess
#print axioms Primorial.ForwardSurvival.code_zero
#print axioms Primorial.ForwardSurvival.signed_sum
#print axioms Primorial.ForwardSurvival.seed_identity
#print axioms Primorial.ForwardSurvival.product_error
#print axioms Primorial.ForwardSurvival.sum_tail
#print axioms Primorial.ForwardSurvival.ratio_control
#print axioms Primorial.ForwardSurvival.sign_margin
#print axioms Primorial.ForwardSurvival.half_variance
#print axioms Primorial.ForwardSurvival.likelihood_crossing
#print axioms Primorial.ForwardSurvival.separation
