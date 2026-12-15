import Std

/-! CH11.PROP008 and CH11.THM010. A positive internal wait and finite
binary self-information sums. Scores are in units of 2⁻ᵐ bits. -/
namespace Primorial.SuffixEntropy

theorem strict_budget (q k v : Nat) (hq : 1 ≤ q) (hk : k = 2 ∨ k = 3)
    (hv : 9*q+3 ≤ v) : 3*(k-1)+3*(3*q-1) ≤ v := by
  omega

def score : Nat → Nat
  | 0 => 0
  | m+1 => 2 * score m + (m+1)

theorem score_sum (m : Nat) : score m + (m+2) = 2 * 2^m := by
  induction m with
  | zero => decide
  | succ m ih =>
    rw [score, Nat.pow_succ]
    omega

theorem capped_entropy (m : Nat) : score m + m + 2 = 2 * 2^m := by
  have h := score_sum m
  omega

theorem block_cost (v c : Nat) : 2^(1+2*v+c) = 2^(1+c) * 4^v := by
  rw [show 4 = 2^(2:Nat) by decide, ← Nat.pow_mul, ← Nat.pow_add]
  congr 1
  omega

end Primorial.SuffixEntropy

#print axioms Primorial.SuffixEntropy.strict_budget
#print axioms Primorial.SuffixEntropy.score_sum
#print axioms Primorial.SuffixEntropy.capped_entropy
#print axioms Primorial.SuffixEntropy.block_cost
