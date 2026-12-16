import Std

namespace Primorial.VolumeCooperation

theorem ticks (g k : Int) :
    k*g - ((k-1)*g+1) = g-1 := by
  grind

theorem last_row (b j u : Int) :
    (u-j)*b + (b-u)*j = (b-j)*u := by
  grind

theorem adjacent (j : Int) :
    64*(7+18*j)-7 = 9*(49+128*j) ∧
    64*(7+18*j)+11 = 9*(51+128*j) := by
  omega

theorem orientation (a c v : Nat) :
    (a+2*c+2*v)%2 = a%2 := by
  omega

theorem weighted_square (u v x y : Int) :
    (u+v)*(u*x*x+v*y*y) - (u*x+v*y)^2 = u*v*(x-y)^2 := by
  grind

end Primorial.VolumeCooperation

#print axioms Primorial.VolumeCooperation.ticks
#print axioms Primorial.VolumeCooperation.last_row
#print axioms Primorial.VolumeCooperation.adjacent
#print axioms Primorial.VolumeCooperation.orientation
#print axioms Primorial.VolumeCooperation.weighted_square
