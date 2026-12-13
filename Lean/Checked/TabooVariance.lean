import Std

/-! Arithmetic and finite comparisons for the translated singleton sieve. -/
namespace Primorial.TabooVariance

theorem localMean (q : Int) :
    q*(q-2)+1 = (q-1)^2 := by grind

theorem localCorrelation (q : Int) :
    (q-1) - 1 = q-2 := by omega

theorem collision (N m : Int) :
    N^2 = (N-m)*(N-m-1)+(2*m+1)*N-m*(m+1) := by grind

theorem excess (N m : Int) :
    0 ≤ (N-m)*(N-m-1) := by
  by_cases h : N ≤ m
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  · exact Int.mul_nonneg (by omega) (by omega)

theorem balanced (N m : Int) :
    (N-m)*(N-m-1) = 0 ↔ N=m ∨ N=m+1 := by
  rw [Int.mul_eq_zero]
  omega

theorem quotient (D m j : Int) :
    D*((2*m+1)*(m*D+j)-D*m*(m+1))-(m*D+j)^2 =
    j*(D-j) := by grind

theorem atom (q x : Int) :
    (q-x)*(q-2+x) = q*(q-2)+2*x-x^2 := by grind

theorem primeCorrection (q : Int) :
    (q-1)*(q-1) - q*(q-2) = 1 := by grind

theorem stopLoss (D L m : Nat) (h : D ≤ L) :
    m*(D-m) ≤ D*L := by
  by_cases hm : m ≤ D
  · exact Nat.mul_le_mul hm (by omega)
  · rw [show D-m = 0 by omega, Nat.mul_zero]
    omega

theorem tailBound (D L : Nat) (h : 2*L ≤ D) :
    D ≤ 2*(D-L) := by omega

theorem halfPeriod (D m j : Nat) (h : D=2*j) :
    D*(2*m+1)=2*(m*D+j) := by grind

theorem moment (q : Int) :
    q+(q-2) = 2*(q-1) := by omega

theorem intervalTilt (x u r : Int)
    (h : u+r-r < x ∧ x < u+r+r) :
    u+1 ≤ x ∧ x ≤ u+2*r := by omega

theorem integrated (a b : Int) :
    b+((2*b+2*b)-2*a)-(b+b) = 3*b-2*a := by omega

theorem varianceAtThirteen :
    (338320 : Nat)*77*432432 = 21145*231231*2304 := by decide

theorem ratioAtThirteen :
    (33 : Nat)*77*768 = 847*2304 := by decide

end Primorial.TabooVariance
#print axioms Primorial.TabooVariance.localMean
#print axioms Primorial.TabooVariance.localCorrelation
#print axioms Primorial.TabooVariance.collision
#print axioms Primorial.TabooVariance.excess
#print axioms Primorial.TabooVariance.balanced
#print axioms Primorial.TabooVariance.quotient
#print axioms Primorial.TabooVariance.atom
#print axioms Primorial.TabooVariance.primeCorrection
#print axioms Primorial.TabooVariance.stopLoss
#print axioms Primorial.TabooVariance.tailBound
#print axioms Primorial.TabooVariance.halfPeriod
#print axioms Primorial.TabooVariance.moment
#print axioms Primorial.TabooVariance.intervalTilt
#print axioms Primorial.TabooVariance.integrated
#print axioms Primorial.TabooVariance.varianceAtThirteen
#print axioms Primorial.TabooVariance.ratioAtThirteen
