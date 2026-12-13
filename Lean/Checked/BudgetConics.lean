import Std

/-! CH09.THM013. All identities are polynomial over the integers.
    The input q stands for the squared transverse coordinate, so even
    when the transverse coordinate is irrational the input is integral. -/
namespace Primorial.BudgetConics

theorem cone (k v : Int) :
    (k+v)^2 = (k-v)^2 + 4*k*v := by grind

theorem recover (k v : Int) :
    (k+v)+(k-v) = 2*k ∧ (k+v)-(k-v) = 2*v := by omega

theorem budget_plane (a b k v : Int) :
    (a+b)*(k+v)+(a-b)*(k-v) = 2*(a*k+b*v) := by grind

theorem weighted_section (a b k v : Int) :
    (a*k-b*v)^2 + a*b*(4*k*v) = (a*k+b*v)^2 := by grind

theorem principal_coordinates (a b k v : Int) :
    (a*k+b*v)+(a*k-b*v) = 2*a*k ∧
    (a*k+b*v)-(a*k-b*v) = 2*b*v := by grind

theorem projected (a b k v B D q : Int)
    (hB : B = a*k+b*v) (hD : D = k-v) (hq : q = 4*k*v) :
    4*a*b*D^2 + (a+b)^2*q + 4*B*(a-b)*D = 4*B^2 := by
  rw [hB,hD,hq]
  grind

theorem parabolas (k v : Int) :
    4*k*v = 4*k*(k-(k-v)) ∧ 4*k*v = 4*v*((k-v)+v) := by grind

theorem swap (k v : Int) :
    v+k = k+v ∧ v-k = -(k-v) ∧ 4*v*k = 4*k*v := by grind

theorem orthogonal (k v q : Int) (hq : q = 4*k*v) :
    (4*k)*(-4*v) + 4*q = 0 := by
  rw [hq]
  grind

theorem opposite_charges (k v : Int) :
    (k+v)^2 - 4*k*v = (k-v)^2 := by grind

theorem normals (a b : Int) : (a+b)^2 - (a-b)^2 = 4*a*b := by grind

#print axioms cone
#print axioms recover
#print axioms budget_plane
#print axioms weighted_section
#print axioms principal_coordinates
#print axioms projected
#print axioms parabolas
#print axioms swap
#print axioms orthogonal
#print axioms opposite_charges
#print axioms normals

end Primorial.BudgetConics
