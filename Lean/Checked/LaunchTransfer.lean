import Std

/-! CH08.THM013. Signed VC and VCA choices at two extra bits. -/

namespace Primorial.LaunchTransfer

def x (j : Int) := 9*j+3
def y (j : Int) := 48*j+17
def z (j : Int) := 32*j+11

theorem legal (j : Int) :
    3 * y j + 1 = 4 * (4 * x j + 1) ∧ 3 * z j + 1 = 2 * y j := by
  unfold x y z
  omega

theorem disjoint (j k : Int) : y j ≠ z k := by
  unfold y z
  omega

theorem injective (j k : Int) (h : y j = y k ∨ z j = z k) : j = k := by
  unfold y z at h
  omega

def band (L a : Int) := (L ≤ a ∧ a < 2*L) ∨ (L ≤ -a ∧ -a < 2*L)

theorem two_bits (j L : Int) (hL : 1 ≤ L) (hx : band L (x j)) :
    band (4*L) (y j) ∨ band (4*L) (z j) := by
  unfold band x at hx
  unfold band y z
  omega

theorem fraction (t b : Nat) (h : t ≤ 9*b) : t+b ≤ 10*b := by omega

end Primorial.LaunchTransfer

#print axioms Primorial.LaunchTransfer.legal
#print axioms Primorial.LaunchTransfer.disjoint
#print axioms Primorial.LaunchTransfer.injective
#print axioms Primorial.LaunchTransfer.two_bits
#print axioms Primorial.LaunchTransfer.fraction
