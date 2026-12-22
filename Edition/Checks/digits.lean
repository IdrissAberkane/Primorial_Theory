import Std

/-! Arithmetic of Euclidian divisions. The phase graph and the Fourier proof
are separate mathematical arguments. -/
namespace Primorial.Edition.Digits

theorem overlap (g u v a b inter : Int) :
    g * (g*u*v + a*v + b*u + inter) - (g*u+a)*(g*v+b) =
    g * inter - a*b := by grind

theorem phaseTransfer (n t s s' A b : Int) (pos : 0 < A)
    (compatible : s - s' = t + A*b) :
    (n+s)/A = (n+t+s')/A + b := by
  have eq : n+s = n+t+s'+A*b := by omega
  rw [eq, Int.add_mul_ediv_left _ _ (by omega : A ≠ 0)]

theorem matchingDigits (x x' z z' a y y' p k k' : Int)
    (first : x = z + a*y - p*k)
    (second : x' = z' + a*y' - p*k') :
    x-x' - (z-z') = a*(y-y') - p*(k-k') := by grind

/-- Two possible differences after dividing by an odd prime. -/
theorem signedBalance (p h w : Int) :
    (p-h)*w*h - h*w*(p-h) = 0 := by grind

/-- The probability of closure is preserved after multiplication by the
new prime, once the two sums of magnitudes agree. -/
theorem oddMass (p odd evenCost oddCost : Int) (bal : evenCost = oddCost) :
    p*odd - oddCost + evenCost = p*odd := by omega

theorem oddLine (q nPos nNeg mass : Int)
    (fits : nPos+nNeg ≤ 2*q+1)
    (pos : mass ≤ nPos) (neg : mass ≤ nNeg) : 2*mass ≤ 2*q := by omega

def word (n : Nat) := (n/5%2)*15 + (n/2%3)*5 + (n/3%5)
def reading := (List.range 30).map word
def profile := (List.range 30).map (fun i => reading.count i)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1500000 in
theorem thirty :
    profile.count 0 = 10 ∧ profile.count 1 = 10 ∧ profile.count 2 = 10 ∧
    reading.count 0 = 2 ∧ reading.count 1 = 0 := by decide

end Primorial.Edition.Digits
