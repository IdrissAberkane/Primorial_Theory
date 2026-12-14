import Std

/-! Finite identities for Chapter 25, Part II. -/
namespace Primorial.PairedWindows

theorem midpoint (n m b : Nat) (hs : n + m = 2*b) (ho : n ≤ m) :
    n = b - (b - n) ∧ m = b + (b - n) := by omega

theorem goldbachAtFifteen :
    ((List.range 9).filter fun d =>
      Nat.gcd ((15-d)*(15+d)) 30 == 1) = [2,4,8] := by decide

theorem boundedCore (core edge total C : Nat)
    (h : total = core + edge) (hc : total ≤ C) :
    core ≤ C ∧ (total = 0 ↔ core = 0 ∧ edge = 0) := by omega

theorem sophieAtSeven :
    ((List.range' 8 17).filter fun n =>
      Nat.gcd (n*(2*n+1)) 210 == 1) = [11,23] := by decide

theorem forcedInterior (n j r : Nat) (h : r < n + j)
    (hd : r ∣ n + j) : ∃ k, 1 < k ∧ n + j = r*k := by
  obtain ⟨k, hk⟩ := hd
  refine ⟨k, ?_, hk⟩
  apply Nat.lt_of_mul_lt_mul_left (a := r)
  simpa [← hk] using h

theorem gapSix (t : Nat) :
    let n := 73 + 2310*t
    2 ∣ n+1 ∧ 3 ∣ n+2 ∧ 2 ∣ n+3 ∧ 7 ∣ n+4 ∧ 2 ∣ n+5 := by
  dsimp
  omega

theorem laneCount (a b w : Int) (hw : 0 < w) :
    b-a-w < w*(b/w - a/w) ∧ w*(b/w - a/w) < b-a+w := by
  rw [Int.mul_sub]
  have f (x : Int) := And.intro (@Int.lt_mul_ediv_self_add x w hw)
    (@Int.mul_ediv_self_le x w (by omega))
  have := f a; have := f b; omega

theorem unequalVoids :
    let v := fun f : Nat → Nat => (List.range 210).countP fun a =>
      (List.range 13).all fun j => Nat.gcd (f (a+j)) 210 != 1
    v (fun n => n*(n+2)) = 44 ∧
    v (fun n => n*(2*n+1)) = 42 := by decide +kernel

theorem shiftedVoid (base next e l r k : Nat) (hb : base = e+l)
    (hn : next = e+r) (hr : r ≤ k) (hz : base = 0) : next ≤ k := by
  omega

theorem collisionAverage (q : Int) :
    (q-1)^2 = q*(q-2) + 1 := by grind

end Primorial.PairedWindows
#print axioms Primorial.PairedWindows.midpoint
#print axioms Primorial.PairedWindows.goldbachAtFifteen
#print axioms Primorial.PairedWindows.boundedCore
#print axioms Primorial.PairedWindows.sophieAtSeven
#print axioms Primorial.PairedWindows.forcedInterior
#print axioms Primorial.PairedWindows.gapSix
#print axioms Primorial.PairedWindows.laneCount
#print axioms Primorial.PairedWindows.unequalVoids
#print axioms Primorial.PairedWindows.shiftedVoid
#print axioms Primorial.PairedWindows.collisionAverage
