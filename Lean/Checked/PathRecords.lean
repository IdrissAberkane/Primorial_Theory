import Std

/-! Chapter 12. Bridge rankings, conditional distance bounds and cyclic Markov counts. -/
namespace Primorial.PathRecords

def choose : Nat → Nat → Nat
 | _, 0 => 1
 | 0, _+1 => 0
 | n+1, k+1 => choose n k + choose n (k+1)

def ways (x : Nat) : Nat := choose 2 x * choose 6 (2-x)
def numerator (x : Nat) : Nat := x^x * (2-x)^(2-x) * (2-x)^(2-x) * (4+x)^(4+x)

theorem split_ranks :
    (ways 0, ways 1, ways 2) = (15, 12, 1) ∧
    3125 * numerator 0 = 4096 * numerator 1 ∧
    numerator 1 < numerator 0 ∧ numerator 0 < numerator 2 := by
  decide +kernel

theorem distance_counts (p a j d : Nat) (hj : j ≤ p) (ha : j ≤ a)
    (hd : d = (p-j)+(a-j)) : d+2*j = p+a := by omega

theorem range_budget (n k : Nat) (h : 2*k ≤ n) :
    4*k*(n-k+1) ≤ n*(n+2) := by
  obtain ⟨t, ht⟩ := Nat.exists_eq_add_of_le h
  subst n
  rw [show 2*k+t-k=k+t by omega]
  have he : (2*k+t)*(2*k+t+2) = 4*k*(k+t+1)+t*t+2*t := by grind
  omega

theorem cut_correction (m k h : Rat) :
    8*(m-k-h) + 12*h + 12*h + 6*(k-h) = 8*m - 2*k + 10*h := by grind

end Primorial.PathRecords
#print axioms Primorial.PathRecords.split_ranks
#print axioms Primorial.PathRecords.distance_counts
#print axioms Primorial.PathRecords.range_budget
#print axioms Primorial.PathRecords.cut_correction
