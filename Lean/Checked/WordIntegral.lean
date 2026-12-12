import Std

/-! Chapter 12. Chronological composition, ACV waiting types,
    positive comparison and exact phase budgets. -/
namespace Primorial.WordIntegral

variable {α : Type}

def step (K : α → (α → Rat) → Rat) (m : Nat) (f : α → Rat) : α → Rat :=
  match m with
  | 0 => f
  | t+1 => fun x => K x (step K t f)

theorem compose (K : α → (α → Rat) → Rat) (m n : Nat) (f : α → Rat) :
    step K (m+n) f = step K m (step K n f) := by
  induction m with
  | zero => simp [step]
  | succ m ih => simp only [Nat.succ_add, step, ih]

theorem compensated (p d q : Rat) (h : d*p = 1) : (d*q)*p = q := by
  rw [Rat.mul_comm d q, Rat.mul_assoc, h, Rat.mul_one]

theorem defect (miss overlap : Rat) : (1-miss+overlap)-1 = overlap-miss := by grind

theorem excess (a b c d : Rat) :
    a + b + c + d - (b + c + 2*d) = a-d := by grind

theorem packet_split (t : Nat) :
    t = t%3 + 3*(t/3) ∧ t%3 < 3 := by omega

theorem unique_packet (a b m n : Nat) (ha : a<3) (hb : b<3)
    (h : a+3*m = b+3*n) : a=b ∧ m=n := by omega

theorem cost (k v c n₁ n₂ m : Nat) (h : v=n₁+2*n₂+3*m) :
    k+c+2*v = k+c+2*n₁+4*n₂+6*m := by omega

theorem geometric_split (r : Rat) :
    (1-r)*(1+r+r^2) = 1-r^3 := by grind

theorem entropy_cancel (l r p q : Rat) (h : p+3*q=r) :
    p*l + q*(3*l) = r*l := by grind

theorem successor_A (j : Nat) : 2*(3*j)/3=2*j := by omega

theorem successor_C (j : Nat) : (4*(3*j+1)-1)/3=4*j+1 := by omega

theorem successor_blocked (j : Nat) : (4*(4*(3*j+2)-1)-1)/3=16*j+9 := by omega

theorem tail_constants :
    (9615*2500)^20 * 25^19 < (10000*2499)^20 * 24^19 ∧
    (10416*2500)^20 * 25^21 < (10000*2499)^20 * 26^21 := by decide

theorem transfer (a b x y u v M : Rat) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hx : x ≤ u) (hy : y ≤ v) (h : a*u+b*v ≤ M) :
    a*x+b*y ≤ M := by
  have hx' := Rat.mul_le_mul_of_nonneg_left hx ha
  have hy' := Rat.mul_le_mul_of_nonneg_left hy hb
  grind

theorem reset (x y : Rat) (h : 10*x ≤ 11*y) : x ≤ (11/10)*y := by grind

set_option exponentiation.threshold 400 in
theorem dilution :
    11 * (2499*12500)^300 < 10 * (2500*12499)^300 := by decide

theorem last_pair (q v : Nat) (hq : 1 ≤ q) (h : 9*q ≤ v+1) :
    2 + 3*(3*q-1) ≤ v := by omega

theorem budget (n m W : Nat) (hm : 300*m ≤ n) (hw : 20*W ≤ 21*n) :
    50*(W+3*m) ≤ 53*n := by omega

theorem three_aligned (a b : Nat) (h : a%3=b%3) :
    (a+3*(b/3))%3=b%3 := by omega

end Primorial.WordIntegral

#print axioms Primorial.WordIntegral.compose
#print axioms Primorial.WordIntegral.compensated
#print axioms Primorial.WordIntegral.defect
#print axioms Primorial.WordIntegral.excess
#print axioms Primorial.WordIntegral.packet_split
#print axioms Primorial.WordIntegral.unique_packet
#print axioms Primorial.WordIntegral.cost
#print axioms Primorial.WordIntegral.geometric_split
#print axioms Primorial.WordIntegral.entropy_cancel
#print axioms Primorial.WordIntegral.successor_A
#print axioms Primorial.WordIntegral.successor_C
#print axioms Primorial.WordIntegral.successor_blocked
#print axioms Primorial.WordIntegral.tail_constants
#print axioms Primorial.WordIntegral.transfer
#print axioms Primorial.WordIntegral.reset
#print axioms Primorial.WordIntegral.dilution
#print axioms Primorial.WordIntegral.last_pair
#print axioms Primorial.WordIntegral.budget
#print axioms Primorial.WordIntegral.three_aligned
