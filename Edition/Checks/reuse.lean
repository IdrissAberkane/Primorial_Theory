import Std

/-! Degree identities use cleared denominators. The analytic estimates are proved in prose. -/
namespace Primorial.Edition.Reuse

theorem atom (d : Nat) (hd : d = 0 ∨ d = 1 ∨ d = 3) :
    3 + d*d = 4*d + (if d = 0 then 3 else 0) := by
  rcases hd with h | h | h <;> subst d <;> decide

theorem correction (n₀ n₁ n₃ : Nat) :
    3*(n₀+n₁+n₃) + 2*(3*n₃) = 3*n₀ + 3*(n₁+3*n₃) := by omega

def primes : List Nat := [2,3,5,7,11,13,17,19,23]
def labels (x : Nat) : List Nat := primes.filter fun q => (x+1)%q == 0
def sites : List Nat :=
  ((List.range' 5 84).map (fun i => 6*i)).filter fun x =>
    primes.all (fun q => (x-1)%q != 0 && (x+1)%(q*q) != 0) &&
    !(primes.any fun q => primes.any fun r => q*r == x+1)
def degree (n : Nat) : Nat := (sites.filter fun x => (labels x).length == n).length

example : labels 384 = [5,7,11] := by decide +kernel
set_option maxRecDepth 8000 in
example : sites.length = 36 := by decide +kernel
set_option maxRecDepth 8000 in
example : [0,1,3].map degree = [21,14,1] := by decide +kernel
set_option maxRecDepth 8000 in
example : (sites.filter fun x => (x+1)%5 != 0).length = 29 := by decide +kernel

end Primorial.Edition.Reuse
