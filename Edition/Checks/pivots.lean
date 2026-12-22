import Std

/-! Exact local examples. Here a profile is multiplied by the number of sites
    and a mean or Haar distance by the number of sites times the modulus. -/
namespace Primorial.Edition.Pivots

def survives (tests : List Nat) (x : Nat) : Bool :=
  -- Add a period before subtracting so the formal centre zero is evaluated modulo q.
  tests.all fun q => (x*x+q-1)%q != 0

def centres (tests : List Nat) := (List.range' 73 18).filter (survives tests)

theorem physicalCuts :
    centres [2,3] = [78,84,90] ∧ centres [2,3,5] = [78,90] ∧
    centres [2,3,5,7] = [] := by decide +kernel

def histogram (q : Nat) (sites : List Nat) : List Nat :=
  (List.range q).map fun i => (sites.map fun x => x%q).count i

def profile (w : List Nat) : List Nat :=
  let q := w.length
  (List.range q).map fun t =>
    ((List.range q).map fun x => w[x]! - w[(2*t+q-x)%q]!).sum

def haar (w : List Nat) : Nat :=
  (w.map fun n => w.length*n - w.sum).sum

def stages := [[],[2],[2,3],[2,3,5]].map fun tests => histogram 7 (centres tests)

set_option maxHeartbeats 1500000 in
theorem physicalProfiles :
    stages.map profile =
      [[2,0,2,3,1,1,3],[2,2,2,2,1,0,1],[0,2,3,1,1,3,2],[0,1,2,2,2,2,1]] := by
  decide +kernel

set_option maxHeartbeats 1500000 in
theorem profileMeans :
    stages.map haar = [12,10,12,10] ∧
    stages.map (fun w => (profile w).sum) = stages.map haar := by decide +kernel

def within (w : List Nat) : Nat :=
  let high := fun n => w.length*n > w.sum
  (w.map fun x => ((w.filter fun y => decide (high x) == decide (high y)).map
    fun y => x-y).sum).sum

def sample := [3,2,1,0,4]
example : haar sample = 15 ∧ within sample = 5 ∧
    (profile sample).sum = haar sample + within sample := by decide +kernel

def apModel (q r t : Nat) : Nat :=
  let z := (2*t+q+1-r)%q
  min (min z (q-z)) (min r (q-r))

def arcCheck (q r : Nat) : Bool :=
  profile (histogram q (List.range (q+r))) == (List.range q).map (apModel q r)

set_option maxHeartbeats 1500000 in
example : (List.range 7).all (arcCheck 7) = true := by decide +kernel

def mixed (x : Nat) := [x%2,(x/2)%3,(x/6)%5,(x/30)%7]
def residues (x : Nat) := [x%2,x%3,x%5,x%7]
def seven (x : Nat) := [x/49,(x/7)%7,x%7]

theorem twoCoordinates :
    mixed 78 = [0,0,3,2] ∧ residues 78 = [0,0,3,1] ∧
    mixed 83 = [1,2,3,2] ∧ mixed 84 = [0,0,4,2] ∧
    seven 83 = [1,4,6] ∧ seven 84 = [1,5,0] := by decide +kernel

theorem reconstruct (x : Nat) (hx : x < 210) :
    x = x%2 + 2*((x/2)%3) + 6*((x/6)%5) + 30*((x/30)%7) := by omega

example : (List.range' 9 40).filter (survives [2,3,5]) = [12,18,30,42,48] ∧
    (List.range' 9 40).filter (survives [2,3,5,7]) = [12,18,30,42] := by decide +kernel

example : (List.range 169).filter (survives [2,3,5,7,11,13]) =
    [0,18,30,42,60,72,102,108,138,150] := by decide +kernel

example : 169*9*14 = 117*182 ∧ 154*9*13 = 99*182 ∧
    26*6*9*7 = 54*182 := by decide

end Primorial.Edition.Pivots
