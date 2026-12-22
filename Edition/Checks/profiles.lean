import Std

/-! Sliding counts and a forced zero, followed by exact finite examples. -/
namespace Primorial.Edition.Profiles

def count (f : Nat → Nat) (x : Nat) : Nat → Nat
  | 0 => 0
  | h+1 => count f x h + f (x+h)

theorem slide (f : Nat → Nat) (x h : Nat) :
    count f x h + f (x+h) = count f (x+1) h + f x := by
  induction h with
  | zero => simp [count]
  | succ h ih =>
    simp only [count, show x+1+h = x+(h+1) by omega]
    omega

theorem impossibleEnd (f : Nat → Nat) (x h : Nat) (stop : f (x+h) = 0) :
    count f x h = count f (x+1) h + f x := by
  simpa [stop] using slide f x h

theorem recover (f g : Nat → Nat) (x h : Nat)
    (same : count f x h = count g x h)
    (extra : count f x (h+1) = count g x (h+1)) :
    f (x+h) = g (x+h) := by
  simp only [count] at extra
  omega

theorem hiddenCrossings (a b : Nat) :
    (a-b) + (b-a) + 2 * min a b = a+b := by
  omega

def pass (primes : List Nat) (x : Nat) :=
  if primes.all (fun q => (x*x+q-1)%q != 0) then 1 else 0

def row (qs : List Nat) := [78,84,90].map
  fun x => (count (pass qs) x 13, count (pass qs) (x+1) 13)

theorem wheel :
    row [2,3] = [(3,2),(3,2),(3,2)] ∧
    row [2,3,5] = [(2,1),(1,1),(2,1)] ∧
    row [2,3,5,7] = [(0,0),(0,0),(1,1)] := by decide +kernel

theorem secondProbe :
    pass [2,3,5,7,11] 60 = 1 ∧ pass [2,3,5,7,11] 168 = 1 ∧
    pass [2,3,5,7,11] (60+2*108) = 0 := by decide +kernel

theorem prefixPrices :
    166081 * 211 = 166871 * 210 + 181 ∧
    110722 * 211 = 166871 * 140 + 402 ∧
    88579 * 211 = 166871 * 112 + 617 ∧
    55359 * 211 + 221 = 166871 * 70 := by decide +kernel

def rangeError (n : Nat) (xs : List Nat) : Nat :=
  let e := (List.range (n+1)).map fun j =>
    n * ((xs.filter (· < j)).length + xs.length) - j * xs.length
  e.foldl max 0 - e.foldl min (n*(2*xs.length+1))

theorem tenSites :
    rangeError 10 [0,5] = 8 ∧ rangeError 10 [0,4] = 10 := by decide +kernel

end Primorial.Edition.Profiles
