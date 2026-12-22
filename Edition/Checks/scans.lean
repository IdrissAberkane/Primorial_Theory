import Std

/-! Local finite statements for the several-window argument. -/
namespace Primorial.Edition.Scans

theorem swap (n100 n010 n101 n011 n110 n111 : Int)
    (same : n100+n101+n110+n111 = n010+n011+n110+n111) :
    n100-n010 = -(n101-n011) ∧
    n101-n011 = (n101+n111)-(n011+n111) := by
  omega

theorem twoCharges (a b c s t cap : Nat) (first : a+b ≥ s) (second : b+c ≥ t)
    (bound : b ≤ cap) : a+b+c ≥ s ∧ a+b+c ≥ t ∧ a+b+c+cap ≥ s+t := by
  omega

theorem completionLimit (x y m n : Nat)
    (pairs : x+y ≤ 3) (left : m ≤ 5*x) (right : n ≤ 5*y)
    (cap1 : m ≤ 7) (cap2 : n ≤ 7) : m+n ≤ 12 := by
  omega

theorem massBound (s a j g : Nat)
    (runs : a ≤ g*s + (g-1)*j) (pos : g ≥ 1) :
    a + j ≤ g * (s+j) := by
  rw [Nat.sub_mul, Nat.one_mul] at runs
  rw [Nat.mul_add]
  have h : j ≤ g*j := by
    simpa using Nat.mul_le_mul_right j pos
  omega

def separate (x : Nat) : Bool :=
  let d := min (x%210) (210-x%210)
  12 ≤ d && (d ≤ 24 || 48 ≤ d)

def spacings (n : Nat) : List Nat :=
  (List.range 106).filter fun h =>
    (List.range n).all fun j => separate ((j+1)*h)

set_option maxRecDepth 8192 in
set_option maxHeartbeats 800000 in
example : spacings 7 = [74] := by decide +kernel

-- At fixed mean 24/210 the rounded factorial-moment test is integral.
def possible (n j : Nat) : Prop :=
  let a := (24*n)/210
  n*(n-1)*j + 210*a*(a+1) ≥ 48*n*a

example : possible 8 0 ∧ ¬ possible 9 0 ∧ possible 11 1 ∧ ¬ possible 12 1 ∧
    possible 28 2 ∧ ¬ possible 29 2 := by
  unfold possible
  decide

-- Cross-multiplied constants only. The uniform estimates are analytic inputs.
example : 427*179+23430+137 = 100000 ∧
    2*1680*(100*1000)^2*(2343*427-100*10000)*10000 <
      27*1000*(427*179)^2*(100*10000) := by decide

example : 196875*1000000 < 12*16798711808 ∧
    109375*10000000 < 8*149351047168 ∧
    18-12 = 6 ∧ 10010-8 = 10002 := by decide

end Primorial.Edition.Scans
