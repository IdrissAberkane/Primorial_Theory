import Std

/-! Exact finite checks for the opening window of Book IX. -/
namespace Primorial.ThirtyPlaces

def good (n : Nat) : Bool :=
  n % 2 == 1 && n % 3 == 2 && n % 5 != 0 && n % 5 != 3 &&
  n % 7 != 0 && n % 7 != 5

def survivors : List Nat := (List.range 210).filter good

theorem fifteen :
    survivors =
    [11,17,29,41,59,71,101,107,137,149,167,179,191,197,209] := by
  decide +kernel

theorem firstMoment (x y : Nat)
    (windows : 36+x+y = 210)
    (visits : 36+2*x+3*y = 15*30) :
    x = 108 ∧ y = 66 := by omega

theorem possibleDifferences :
    [6,12,18,24].filter (fun n : Nat => n % 7 == 0) = [] ∧
    [6,12,18,24].filter (fun n : Nat => n % 7 == 2 || n % 7 == 5) = [12] := by
  decide +kernel

end Primorial.ThirtyPlaces

#print axioms Primorial.ThirtyPlaces.fifteen
#print axioms Primorial.ThirtyPlaces.firstMoment
#print axioms Primorial.ThirtyPlaces.possibleDifferences
