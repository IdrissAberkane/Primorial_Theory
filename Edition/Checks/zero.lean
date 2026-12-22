import Std

/-! Integer identities, the depth obstruction and the smallest trace certificate. -/
namespace Primorial.Edition.Zero

theorem charges (d : Int) (h : d = 0 ∨ d = 1 ∨ d = 3) :
    (d-1)*(d-3) = if d = 0 then 3 else 0 := by
  rcases h with h | h | h <;> subst d <;> decide

theorem split (twins single triple : Nat) :
    2*(2*twins + single) + (single + 3*triple) =
    twins + 3*(twins + single + triple) := by omega

theorem cancellation (degree : Int) :
    degree*(degree-1)-3*degree+4 = (degree-2)*(degree-2) := by
  simp only [Int.sub_mul, Int.mul_sub]
  omega

def rows : List (List Nat) :=
  [[],[1,2],[1,3],[1,4],[2,3],[2,4],[3,4],[1,2,3,4]]

def score (p : List Nat) : Int :=
  ((rows.filter fun r => r.all fun q => !(p.contains q)).map fun r =>
    let d := Int.ofNat r.length
    (d-1)*(d-3)).sum

example : [[],[1],[2],[3],[4],[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]].map score =
    [0,0,0,0,0,2,2,2,2,2,2] := by decide +kernel

def tracePair : Nat → Nat × Nat
  | 0 => (2,5)
  | j+1 => let (a,b) := tracePair j
           (b, (5*b + 191 - a)%191)

example : 5^96 % 193 = 192 ∧ (tracePair 48).1 = 0 ∧ (2^6-1)^2 > 193 := by
  decide +kernel

end Primorial.Edition.Zero
