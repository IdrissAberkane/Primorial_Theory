import Std

/-! Finite identities for the RMS over prime rows of a translated run. -/
namespace Primorial.WindowRows

theorem determinant (b m A q x y : Int) :
    y*(b*m-A*q) = b*(y*m-x*q)+(b*x-A*y)*q := by grind

theorem nonzeroSpacing (q r m n : Nat) (lt : m*r < n*q) :
    m*r+1 ≤ n*q := by omega

theorem centralWeight (L i : Nat) (lt : i < L) :
    2*L ≤ 2*(2*L-i) := by omega

theorem tailMass (a b k e : Nat) (ha : a ≤ k) (hb : b ≤ k)
    (he : e ≤ a+b) : e ≤ 2*k := by omega

theorem prefixDifference (x y b : Int)
    (hx : -b ≤ x ∧ x ≤ b) (hy : -b ≤ y ∧ y ≤ b) :
    -(2*b) ≤ x-y ∧ x-y ≤ 2*b := by omega

theorem twoSquares (x y : Int) :
    (x+y)^2 + (x-y)^2 = 2*(x^2+y^2) := by grind

theorem dyadicRounding (m K : Nat) (hm : K < 2*m) :
    K/2 < m := by omega

theorem spacing (h q r : Int) :
    h*r-h*q = h*(r-q) := by grind

theorem pairFactor (r : Nat) (hr : 2 ≤ r) :
    (2*r-1)*(r-2)+r = 2*(r-1)^2 := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hr
  rw [Nat.add_sub_cancel_left, show 2+k-1 = k+1 by omega,
      show 2*(2+k)-1 = 2*k+3 by omega]
  grind

theorem divisorFactor (r : Int) :
    r^2-(r-1)^2 = 2*r-1 := by grind

theorem clockStep (q b u A : Int) (hu : b*u = 1+A*q) :
    b*u-A*q = 1 := by omega

theorem groupGap (q r b u v A : Int)
    (hu : b*u = 1+A*q) (hv : b*v = 1+A*r) :
    b*(u*r-v*q) = r-q := by grind

theorem centredRun (L t : Nat) (ht : t < L/2) :
    L/2+t < L ∧ L/2-t < L := by omega

theorem groupExample :
    6*3 = 1+17 ∧ 6*4 = 1+23 ∧ 6*5 = 1+29 ∧
    6*16 = 1+5*19 ∧ 6*26 = 1+5*31 ∧ 3^2+2^2 = (13:Nat) := by decide

end Primorial.WindowRows
#print axioms Primorial.WindowRows.determinant
#print axioms Primorial.WindowRows.nonzeroSpacing
#print axioms Primorial.WindowRows.centralWeight
#print axioms Primorial.WindowRows.tailMass
#print axioms Primorial.WindowRows.prefixDifference
#print axioms Primorial.WindowRows.twoSquares
#print axioms Primorial.WindowRows.dyadicRounding
#print axioms Primorial.WindowRows.spacing
#print axioms Primorial.WindowRows.pairFactor
#print axioms Primorial.WindowRows.divisorFactor
#print axioms Primorial.WindowRows.clockStep
#print axioms Primorial.WindowRows.groupGap
#print axioms Primorial.WindowRows.centredRun
#print axioms Primorial.WindowRows.groupExample
