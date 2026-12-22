import Std

/-! Exact checks for the three physical rows, degree-eight coefficients,
    one ordered-prefix expectation and the last rational rate comparison. -/
namespace Primorial.Edition.Wide

def primes : List Nat := [2,3,5,7,11,13,17,19]
def votes (n : Nat) : List Nat :=
  primes.map fun q => if 2*(n%q) < q then 1 else 0

def rows := [30,31,32].map votes

theorem physical :
    rows = [[1,1,1,1,0,1,0,0],[0,1,1,1,0,1,0,0],[1,0,1,0,0,1,0,0]] ∧
    rows.map List.sum = [5,4,3] := by decide +kernel

-- The two current outcomes have conditional weights x-s and N-(x-s).
theorem nextFactor (N x s z : Int) :
    (x-s)*(N+s-z) + (N-(x-s))*(s-z) = N*(x-z) := by grind

def choose (n k : Nat) : Nat :=
  if k ≤ n then
    (List.range k).foldl (fun c i => c*(n-i)/(i+1)) 1
  else 0

-- Bernstein coefficient of T_r(2t-1) at index h, multiplied by choose 8 h.
def coeff (r h : Nat) : Int :=
  ((List.range (r+1)).map fun j =>
    if j ≤ h then
      (-1:Int)^(r-j) * (choose (2*r) (2*j) : Int) * (choose (8-r) (h-j) : Int)
    else 0).sum

def corrected (h : Nat) := -coeff 8 h - 30*coeff 6 h

-- The centred polynomial is Q(x)=1-x²/2. Check all nine coefficients.
theorem allCoefficients :
    (List.range 9).all (fun h =>
      2*corrected h == (2-(2*(h : Int)-8)^2)*coeff 8 h) = true := by
  decide +kernel

theorem prices :
    (coeff 8 3 = -143*(choose 8 3 : Int)) ∧
    (7*coeff 8 4 = 1287*(choose 8 4 : Int)) ∧
    (coeff 8 5 = -143*(choose 8 5 : Int)) ∧
    (corrected 3 = 143*(choose 8 3 : Int)) ∧
    (7*corrected 4 = 1287*(choose 8 4 : Int)) ∧
    (corrected 5 = 143*(choose 8 5 : Int)) := by decide +kernel

-- The first comparison uses arbitrary nonnegative integer weights.
theorem uniformFloor (a b c : Nat) :
    7*143*(a+b+c) ≤ 7*143*a+1287*b+7*143*c := by omega

example : 18*143*7 = 14*1287 ∧
    (18*143*7+14*1287)*8 = 1287*32*7 ∧
    5*248 < 1287 := by decide

-- Degree-six partial sum of exp(41/25), denominator 720*25^6.
example : 200*720*25^6 <
    39*(720*25^6 + 720*41*25^5 + 360*41^2*25^4 + 120*41^3*25^3 +
        30*41^4*25^2 + 6*41^5*25 + 41^6) := by decide

example : 665*100 = 195*264 + 820 + 142*100 ∧ 142*50 > 7*1000 := by decide

end Primorial.Edition.Wide
