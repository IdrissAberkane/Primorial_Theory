import Std

/-! The two reflections and their charges on the wheel through seven. -/
namespace Primorial.Edition.Finoga

def weights : List Nat := [0,1,0,0,0,0,1]

def loss (t : Nat) : Nat :=
  ((List.range 7).map fun i =>
    let a := weights[i]!
    let b := weights[(2*t + 7 - i)%7]!
    (a-b)+(b-a)).sum

example : (List.range 7).map loss = [0,2,4,4,4,4,2] := by decide +kernel

example : ((List.range 7).map loss).sum = 2*2*5 := by decide +kernel

theorem reflection_product (x a b : Int) :
    2*b - (2*a-x) = x + 2*(b-a) := by omega

theorem telescope (a b c : Int) : (a-b)+(b-c) = a-c := by omega

example : (-5 : Int)+50 = 24+21 ∧ 24+21 = 9*5 := by decide

def twin (x : Nat) : Bool :=
  [2,3,5,7].all fun q => (x+1)%q != 0 && (x+q-1)%q != 0

def thirty (a : Nat) := (List.range 30).any fun j => twin (a+j+1)

set_option maxHeartbeats 800000 in
set_option maxRecDepth 20000 in
example : (List.range 210).all thirty = true := by decide +kernel

end Primorial.Edition.Finoga
