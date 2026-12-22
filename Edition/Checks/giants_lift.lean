import Std

/-! Integer form of the variation identity and the two pairs of CRT counts. -/
namespace Primorial.Edition.GiantsLift

def magnitude (z : Int) : Int := max z (-z)

theorem swap (m a : Int) :
    magnitude a + magnitude (m-a) = max (magnitude m) (magnitude (m-2*a)) := by
  unfold magnitude
  omega

def allowed (q j : Nat) : List Nat :=
  (List.range q).filter fun u =>
    Nat.gcd (u*(u+2)*(u+j)*(u+j+2)) q == 1

example : allowed 30 12 = [17,29] ∧ allowed 30 18 = [11,29] := by decide +kernel
example : allowed 7 12 = [1,3,4,6] ∧ allowed 7 18 = [2,4,6] := by decide +kernel
set_option maxHeartbeats 2000000 in
example : (allowed 210 12).length = 8 ∧ (allowed 210 18).length = 6 := by
  decide +kernel

theorem next_factor (q : Int) : (q-2)*(q-2) - 4 = q*(q-4) := by
  simp only [Int.sub_mul, Int.mul_sub]
  omega

end Primorial.Edition.GiantsLift
