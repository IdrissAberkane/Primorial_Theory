import Std

/-! Arithmetic components of the scaled prime row and its divisor counts. -/
namespace Primorial.FrontierPrimes


theorem first_margin : 145 < 150 ∧ 31*164 < 150*60 := by decide

theorem small_frequency (x m d : Int) (hm : x ≤ 2*m) (hd : 30*d ≤ x) :
    15*(m+d) ≤ 16*m := by omega

theorem endpoint (n h q u v r s : Int)
    (a : n = q*u+r) (b : n-h = q*v+s) :
    q*(u-v) = h + s-r := by
  rw [Int.mul_sub]
  omega

theorem sieve_square (l m x y : Int) :
    (l*x+m*y)^2 = l^2*x^2 + 2*l*m*x*y + m^2*y^2 := by grind

theorem divisor_swap (a b m n : Int) :
    (a*m+b*n)^2-a^2*m^2-b^2*n^2 = 2*a*b*m*n := by grind

theorem square_majorant (a b : Int) (h : a = 0 ∨ a = 1)
    (g : a = 1 → b = 1) : a ≤ b*b := by
  rcases h with ha|ha
  · rw [ha]
    by_cases h0 : b ≤ 0
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h0 h0
    · exact Int.mul_nonneg (by omega) (by omega)
  · rw [g ha, ha]
    decide

theorem excess_pairs (j : Nat) :
    j-1 ≤ j*(j-1) := by
  cases j with
  | zero => decide
  | succ k =>
    rw [Nat.succ_mul]
    omega

theorem scaled_remainder (h x z w : Nat) (g : z^2*x ≤ h) :
    w*(z^2*x) ≤ w*h := Nat.mul_le_mul_left w g

theorem no_pair (c q r n : Nat) (hc : 1 ≤ c) (h : n < q*r) :
    n < c*(q*r) := by
  have t := Nat.mul_le_mul_right (q*r) hc
  rw [Nat.one_mul] at t
  omega

theorem example_pair :
    9976 = 8*29*43 ∧ 9916 = 4*37*67 ∧ 9964 = 4*47*53 := by decide

theorem labels (a b q r : Int) (h : a*r = b*q) :
    q ∣ a*r := by
  exact ⟨b, by rw [h, Int.mul_comm]⟩

theorem angle_gap (a b q r : Int) (h : a*r ≠ b*q) :
    1 ≤ a*r-b*q ∨ 1 ≤ b*q-a*r := by omega

theorem pair_count (p u k : Nat) (h : u ≤ p) :
    (p-u)*k+u*k = p*k := by
  rw [← Nat.add_mul, Nat.sub_add_cancel h]

theorem shared_angle :
    9973%29 = 26 ∧ 9944%29 = 26 ∧ 9973-9944 = 29 := by decide

end Primorial.FrontierPrimes
#print axioms Primorial.FrontierPrimes.first_margin
#print axioms Primorial.FrontierPrimes.small_frequency
#print axioms Primorial.FrontierPrimes.endpoint
#print axioms Primorial.FrontierPrimes.sieve_square
#print axioms Primorial.FrontierPrimes.divisor_swap
#print axioms Primorial.FrontierPrimes.square_majorant
#print axioms Primorial.FrontierPrimes.excess_pairs
#print axioms Primorial.FrontierPrimes.scaled_remainder
#print axioms Primorial.FrontierPrimes.no_pair
#print axioms Primorial.FrontierPrimes.example_pair
#print axioms Primorial.FrontierPrimes.labels
#print axioms Primorial.FrontierPrimes.angle_gap
#print axioms Primorial.FrontierPrimes.pair_count
#print axioms Primorial.FrontierPrimes.shared_angle
