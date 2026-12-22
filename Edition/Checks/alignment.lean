import Std

/-! Exact checks on the restricted example. No asymptotic claim is formalized here. -/
namespace Primorial.Edition.Alignment

def sites : List Nat := [168,318,360]
def clocks : List Nat := [11,13,19]

def strike (x t q : Nat) : Bool :=
  x % q == (t+1) % q || (x+1) % q == t % q

def rows (t : Nat) : List (List Nat) :=
  clocks.map fun q => sites.filter fun x => strike x t q

def live (t : Nat) : List Nat :=
  sites.filter fun x => !(clocks.any fun q => strike x t q)

example : sites.all (fun x => [2,3,5,7,17].all (fun q => !(strike x 0 q))) = true :=
  by decide +kernel
example : rows 0 = [[318],[168],[360]] := by decide +kernel
example : rows 13 = [[168],[168],[318]] := by decide +kernel
example : live 0 = [] ∧ live 13 = [360] := by decide +kernel
example : clocks.all (fun q => 3*(q*q-(q-2)*(q-2)) ≤ q*q) = true :=
  by decide +kernel

theorem quota_bound (b n : Nat) (h : b ≤ 8*n) : b / 8 ≤ n := by omega

end Primorial.Edition.Alignment
