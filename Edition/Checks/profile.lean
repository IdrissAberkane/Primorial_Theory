import Std
namespace Primorial.Edition.Profile

-- Twice the two coordinates of the inverse map.
theorem inverse (b d k : Int) :
    let x := b-d-k
    let y := b+d+k
    x+y = 2*b ∧ y-x = 2*(d+k) := by
  dsimp
  omega

-- One admissible intervening short-interval exponent and the remaining power of X.
example : (7:Rat)/12 < 71/120 ∧ (71:Rat)/120 < 3/5 ∧
    1 - (5:Rat)/4 * (1+71/120)/2 = 1/192 := by decide +kernel

-- At X = 12 the cutoffs are 4,4,5,5,5,5. The two endpoints may have opposite signs.
def core (b k : Nat) : Nat :=
  let m := if b ≤ 8 then 6 else 30
  let z := if b ≤ 8 then 4 else 5
  ((List.range (b-z)).filter fun d =>
    Nat.gcd ((b+30-d-k)*(b+d+k)) m == 1).length

def block (k : Nat) : Nat := ([7,8,9,10,11,12].map fun b => core b k).sum

set_option maxHeartbeats 3200000
example : ((List.range 30).map block).sum = 139 := by decide +kernel
example : [2,8,14,20,26].map block = [4,6,3,5,6] := by decide +kernel

def bit (k : Nat) : Bool := 3000 * block k < 99*139
example : [2,8,14,20,26].map bit = [true,false,true,false,false] := by decide +kernel

end Primorial.Edition.Profile
