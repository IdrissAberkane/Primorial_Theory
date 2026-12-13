import Std

/-! Integer identities after clearing denominators in the binary sampling argument. -/
namespace Primorial.FinitePrices

theorem price_shift (K A j s : Int) :
    K*(A-s)-A*(K-j) = j*A-K*s := by grind

theorem covariance (K A : Int) :
    K*A*(A-1) - (K-1)*A*A = -A*(K-A) := by grind

theorem sum_variance (K j v : Int) :
    j*(K-1)*v - j*(j-1)*v = j*(K-j)*v := by grind

theorem impossible_extension (K v : Int) (hK : 2 ≤ K) (hv : 0 < v) :
    (K+1)*(K-1)*v - (K+1)*((K+1)-1)*v < 0 := by
  rw [sum_variance]
  have h : 0 < (K+1)*v := Int.mul_pos (by omega) hv
  grind

theorem chi_square (a b t : Int) :
    a*(a-b)*(t-b) + (t-a)*(b-a)*b = t*(a-b)^2 := by grind

theorem middle_pair (K i : Int) :
    (K-2*i)^2 - (K-2*i)*(K-2*i-1) = K-2*i := by grind

theorem away_from_middle (a i : Int) :
    a+i = (a-i+1)+(2*i-1) := by omega

theorem central_fraction (r : Nat) :
    2*r+1 ≤ 7*(2*(r/4)+1) := by omega

end Primorial.FinitePrices

#print axioms Primorial.FinitePrices.price_shift
#print axioms Primorial.FinitePrices.covariance
#print axioms Primorial.FinitePrices.sum_variance
#print axioms Primorial.FinitePrices.impossible_extension
#print axioms Primorial.FinitePrices.chi_square
#print axioms Primorial.FinitePrices.middle_pair
#print axioms Primorial.FinitePrices.away_from_middle
#print axioms Primorial.FinitePrices.central_fraction
