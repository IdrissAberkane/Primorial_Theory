import Std

/-! Arithmetic pieces of the opening-tree colouring. The averaging argument is
    in the manuscript. Equalities of proportions below use cleared denominators. -/
namespace Primorial.GraftColour

theorem host (x : Int) : (3 ∣ 29*x+9) ↔ (3 ∣ x) := by omega

theorem drop {x y : Int} (h : 3*y=32*x+9) :
    3*(29*y+9)=32*(29*x+9) := by omega

theorem returnA {x y : Int} (h : 3*y=32*x+9) :
    3 ∣ y ↔ 9 ∣ x := by omega

theorem returnV (x : Int) : (64*x+21) % 9 = (x+3) % 9 := by omega

theorem lift_to_A {x y : Int} (h : 3*y=2*x-1) :
    y % 3=2 ↔ x % 9=8 := by omega

theorem stop_sign {x h : Int} (q : 29*x+9=h) : x % 3 = (-h) % 3 := by omega

theorem level_mass (t : Int) : (2*t)*3*(3*t)=2*((3*t)^2) := by
  grind

theorem geometric_step (t : Int) : 3*(t-1)+2=3*t-1 := by omega

theorem correlation (t : Int) : 3*(t-1)-1=3*t-4 := by omega

theorem mismatch (t : Int) : 3*t-(3*t-4)=2*2 := by omega

end Primorial.GraftColour
#print axioms Primorial.GraftColour.host
#print axioms Primorial.GraftColour.drop
#print axioms Primorial.GraftColour.returnA
#print axioms Primorial.GraftColour.returnV
#print axioms Primorial.GraftColour.lift_to_A
#print axioms Primorial.GraftColour.stop_sign
#print axioms Primorial.GraftColour.level_mass
#print axioms Primorial.GraftColour.geometric_step
#print axioms Primorial.GraftColour.correlation
#print axioms Primorial.GraftColour.mismatch
