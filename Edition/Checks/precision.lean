import Std

/-! Exact integer identities behind the finite 37 example.
    The asymptotic and analytic estimates are proved separately. -/
namespace Primorial.Edition.Precision

theorem arcPolynomial (x : Int) :
    (1-3*x)^2*(4-3*x) = 4-27*x*(1-x)^2 := by grind

theorem radialMargin : 72*257^5 < 80*256^5 ∧
    2*256*4 + 80*5*4 < 3*5*256 := by decide

def menu : List Nat := [2,3,5,7,11,13,17,19,23,29,31,37]
def leftCount (n : Nat) : Nat :=
  (menu.filter fun q => 2*(n%q) < q).length
def counts := (List.range' 38 1332).map leftCount
def hist := (List.range 13).map fun h => counts.count h

set_option maxRecDepth 30000 in
set_option maxHeartbeats 3000000 in
theorem interval37 :
    hist = [0,0,7,40,106,205,311,270,228,104,49,10,2] := by decide +kernel

def filterSix (a b c d e f g : Int) : Int :=
  a - 3*b + 5*c - 6*d + 5*e - 3*f + g

theorem obstruction :
    filterSix hist[3]! hist[4]! hist[5]! hist[6]! hist[7]! hist[8]! hist[9]! = -349 := by
  rw [interval37]
  decide

end Primorial.Edition.Precision
