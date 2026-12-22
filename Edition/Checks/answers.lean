import Std
namespace Primorial.Edition.Answers

-- With the marked child k, the other six counts sum to n-k.
-- The extra term in the least possible exchange cost is r*(6-r).
theorem seven (n k r : Nat) (old : 36 ≤ n) (size : k ≤ n)
    (rem : r = (n-k)%6) (cap : n + r*(6-r) ≤ 22 + 7*k) :
    3 ≤ k := by
  apply Classical.byContradiction
  intro h
  have hn : n = 36 := by omega
  have hk : k = 2 := by omega
  subst n
  subst k
  subst r
  omega

theorem path (n k l t r : Nat) (five : 186 ≤ 10 + 5*n)
    (size : k ≤ n) (rem : r = (n-k)%6)
    (cap : n + r*(6-r) ≤ 22 + 7*k)
    (three : k ≤ 2 + 3*l) (two : l = 2*t) (final : t ≤ 1) :
    t = 1 := by
  have h := seven n k r (by omega) size rem cap
  omega

-- The two labelled directions intersect in just the claimed 24 places.
def activeTwo (x : Nat) : Bool :=
  (3 ≤ x%105 && x%105 ≤ 14) || (72 ≤ x%105 && x%105 ≤ 83)
def activeFive (x : Nat) : Bool := 24 ≤ x%42
def expected (x : Nat) : Bool :=
  (72 ≤ x && x ≤ 83) || (108 ≤ x && x ≤ 119)
def wheel := List.range 210

example : (wheel.filter activeTwo).length = 48 ∧
    wheel.filter (fun x => activeTwo x && activeFive x) = wheel.filter expected ∧
    (wheel.filter expected).length = 24 := by decide +kernel

-- One lower price at seventeen and the whole guarantee at nineteen.
def keep (n q d : Nat) : Nat := ((q-2)*n + q - 1 - d)/q
example : keep 17 17 88 = 10 ∧ keep 17 17 82 = 11 ∧
    keep (keep (keep (keep (keep (keep 57 19 0) 17 66) 13 78) 7 21) 11 33) 5 6 = 7 :=
  by decide +kernel

end Primorial.Edition.Answers
