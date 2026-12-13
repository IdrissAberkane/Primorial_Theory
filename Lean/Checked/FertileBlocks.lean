import Std

/-! Integer calculations for joint packets at equal multiplier height. -/
namespace Primorial.FertileBlocks

theorem suffix_slack (m h b : Nat) (hw : h+b ≤ m) : b+2*(m-h) ≤ 3*(m-h) := by omega

theorem growth (m : Nat) : 1 + m ≤ 3^m := by
  induction m with
  | zero => decide
  | succ m ih => rw [Nat.pow_succ]; omega

theorem reserve (a m h b : Nat) (ha : 3 ≤ a) (hw : h+b ≤ m) :
    b+2*(m-h)+a ≤ a*3^(m-h) := by
  have ht := Nat.mul_le_mul_right (m-h) ha
  have hl := Nat.mul_le_mul_left a (growth (m-h))
  rw [Nat.mul_add, Nat.mul_one] at hl
  omega

theorem last_setting (s i q : Nat) (hs : s ≤ 2) (hi : i < q) :
    s+3*i ≤ 3*q-1 := by omega

theorem undo (w j n : Nat) (h : n = w+3*j) : (n-w)/3 = j := by omega

theorem suffix_count (m g h c v : Int) (he : h+c+2*v = m) :
    m+g-h = g+c+2*v := by omega

theorem ratio_step (g c t : Int) :
    (g+c+1)*(t-c) - (g+c+2)*(t-c-1) = g+2*c+2-t := by grind

theorem splits (a b k : Nat) (h : k ≤ a+b) :
    min k a + (k-min k a) = k ∧ k-min k a ≤ b := by omega

theorem label_quota (m n a b k : Nat) :
    (2*k ≤ m ∧ 2*k ≤ n ∧ k ≤ a ∧ k ≤ b) ↔
    k ≤ min (min (m/2) (n/2)) (min a b) := by omega

theorem central (g t c : Int) (hg : 16 ≤ g) (ht : 7*g ≤ 16*t) (hc : 32*c ≤ g) :
    13*g ≤ 32*(t-c) ∧ 3*(t-c) ≥ g+c+1 := by omega

theorem ratio_price (g : Int) : 13*32*(g*g) - 20^2*g^2 = 16*g^2 := by grind

theorem sign_count (m : Nat) : m-1 ≤ 2*(m/2) := by omega

theorem geometric (d n : Int) (h : 29*d ≤ 32*n) :
    29*(32*n+3*d) ≤ 32*(32*n) := by omega

theorem concentration (a b : Int) (ha : 29*a ≤ 32*b) : 29*a ≤ 2*(16*b) := by omega

theorem passport : (40 : Nat)*3 = 120 ∧ 94*3-120 = 162 ∧ 2^3 = 8 := by decide

#print axioms suffix_slack
#print axioms growth
#print axioms reserve
#print axioms last_setting
#print axioms undo
#print axioms suffix_count
#print axioms ratio_step
#print axioms splits
#print axioms label_quota
#print axioms central
#print axioms ratio_price
#print axioms sign_count
#print axioms geometric
#print axioms concentration
#print axioms passport

end Primorial.FertileBlocks
