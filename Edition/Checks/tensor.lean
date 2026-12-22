import Std

/-! Local arithmetic checks for the Euclidian layer. The interval lemmas start
with the two quotient decompositions, not a formalization of the CRT. -/
namespace Primorial.Edition.Tensor

theorem appendDigit (n B q x p q' r : Int)
    (prior : n = B * q + x) (nextDigit : q = p * q' + r) :
    n = (B * p) * q' + (x + B * r) := by grind

theorem wrappedCarry (n n' t w N h r D b a : Int)
    (old : n = D*h + r) (wrap : n' = n+t-w*N)
    (step : t-w*N = D*b + a) :
    n' = D*(h+b+(r+a)/D) + (r+a)%D := by
  have split := Int.emod_add_mul_ediv (r+a) D
  grind

/-- Cleared quotient change identity on the moving base axis. -/
theorem moveBase (n n' p h h' r s carry : Int)
    (old : n = p*h + r) (new : n' = p*h' + (r+s-p*carry)) :
    p*(h'-h) = n'-n-s+p*carry := by grind

theorem edgeError (L D q s hits m e : Int)
    (length : L = q*D + s) (count : hits = q*m + e) :
    D*hits - L*m = D*e - s*m := by grind

theorem extremalEdge (m s D e : Int)
    (es : e ≤ s) (em : e ≤ m) (unionBound : m+s-e ≤ D) (nonneg : 0 ≤ e)
    (pos : 0 < D) :
    -(s*m) ≤ D*e - s*m ∧ -((D-s)*(D-m)) ≤ D*e - s*m ∧
    D*e-s*m ≤ s*(D-m) ∧ D*e-s*m ≤ (D-s)*m := by
  have h0 := Int.mul_nonneg (Int.le_of_lt pos) nonneg
  have h1 := Int.mul_le_mul_of_nonneg_left es (Int.le_of_lt pos)
  have h2 := Int.mul_le_mul_of_nonneg_left em (Int.le_of_lt pos)
  have h3 := Int.mul_le_mul_of_nonneg_left unionBound (Int.le_of_lt pos)
  grind

theorem maximalDefect (s D : Int) : 4*s*(D-s) ≤ D^2 := by
  by_cases h : 0 ≤ D-2*s
  · have hs := Int.mul_nonneg h h
    grind
  · have h1 : 0 ≤ 2*s-D := by omega
    have hs := Int.mul_nonneg h1 h1
    grind

example : (List.range 8).map (fun i => (17+i)%3) = [2,0,1,2,0,1,2,0] := by decide
example : (1+3)/2 % 3 = 2 := by decide

#print axioms wrappedCarry
#print axioms extremalEdge
end Primorial.Edition.Tensor
