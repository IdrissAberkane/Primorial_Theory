import Std

/-! Integer identities used by the finite FINOGA tests. The norm estimates
    and the asymptotic statements are proved in the chapter. -/
namespace Primorial.Edition.Transport

-- The two-draw mirror weights (-1, 4, -1) divided by two,
-- with the middle binomial column scaled by four.
example : [-4 + 4*1, 4*2, 4*1 - 4] = ([0,8,0] : List Int) := by decide

theorem cubicPrice (t : Int) :
    4*(2*t-1)^3 - 3*(2*t-1) =
    -(1-t)^3 + 15*t*(1-t)^2 - 15*t^2*(1-t) + t^3 := by
  grind

-- n is k+1. Both denominators have been cleared.
def insertTwice (n b c t f d e : Int) :=
  n*(n+1)*f + n*(c-t)*d + (b-t)*((n+1)*d - d + (c-t)*e)

theorem order (n b c t f d e : Int) :
    insertTwice n b c t f d e = insertTwice n c b t f d e := by
  unfold insertTwice
  grind

def leftCount (n : Nat) : Nat :=
  ([2,3,5].filter fun q => 2*(n%q) < q).length

def histogram (start width : Nat) : List Nat :=
  (List.range 4).map fun h =>
    ((List.range' start width).filter fun n => leftCount n == h).length

set_option maxRecDepth 9000 in
example : histogram 26 24 = [1,9,9,5] ∧ histogram 50 72 = [6,18,34,14] := by
  decide +kernel

example : (53 + 120 + 136 + 69)*6 = 7*324 := by decide

def passes (y q : Nat) := (y*y) % q != 1
example : ([36,90,120,210,246,456].filter fun y => passes y 5 && passes y 7)
    = [210] := by decide +kernel

-- The two positive upper prices at each step are normalized here
-- with common denominator 18. Their coordinatewise minimum sums to 15.
example : 3 + 23 > 18 ∧ 18 + 12 > 18 ∧ min 3 18 + min 23 12 < 18 := by decide

end Primorial.Edition.Transport
