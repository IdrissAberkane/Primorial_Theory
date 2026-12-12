import Std
/-! Local arithmetic and additive identities for Chapter 11, section G.
The log variables are formal values after use of the product rule in the text. -/
namespace Primorial.OccupationFlux

theorem Vscale (y : Nat) : 3*(4*y+1)+1 = 4*(3*y+1) := by omega

theorem Ascale (y a : Nat) (h : 3*a+1=2*y) :
    3*(3*a+1) = 2*((3*y+1)-1) := by omega

theorem Cscale (y c : Nat) (h : 3*c+1=4*y) :
    3*(3*c+1) = 4*((3*y+1)-1) := by omega

theorem incoming (m d h f g t : Rat) :
    m*d*g + m*h*t = m*(d+h)*f + m*(d*(g-f)+h*(t-f)) := by grind

theorem balance (p d h : Rat) (h1 : p+d+h=1) :
    d+h=1-p := by grind

theorem root_loop (r f x : Rat) :
    (1-(r+x))*f=(1-r)*f-x*f := by grind

theorem cov_adjust (r p f t : Rat) :
    (r+p*t)-f = r-(1-p)*f+p*(t-f) := by grind

theorem cut (x j : Nat) :
    (if j+1 ≤ x+1 then 1 else 0 : Int) - (if j+1 ≤ x then 1 else 0 : Int) =
    (if x=j then 1 else 0 : Int) := by split <;> split <;> split <;> omega

theorem clip (x n : Nat) :
    min (x+1) n - min x n = if x<n then 1 else 0 := by split <;> omega

theorem layer (p d b : Rat) (h : p=d*p+b) : b=(1-d)*p := by grind

theorem first_birth (p d r : Rat) (h : p=d*p+r) :
    (1-d)*(1-p)=1-d-r := by grind

theorem joint (p d v x : Rat) (h : p=d*v+x) : p-d*v=x := by grind

theorem split_mass (w d h : Rat) : w*d+w*h=w*(d+h) := by grind

theorem binary_chain (u v a b c : Rat) :
    -u*a-v*b = -(u+v)*c-u*(a-c)-v*(b-c) := by grind

theorem energy (w r s z f t : Rat) :
    w*(f+s*z)-w*r*(f+s*z-t) =
    w*(1-r)*f - s*(w*r*z-w*z) + w*r*t := by grind

theorem conditional_gap (u v a b c x y : Rat) :
    -(u*x+v*y) - (-u*(a-c)-v*(b-c)) =
    u*((a-c)-x)+v*((b-c)-y) := by grind

end Primorial.OccupationFlux

#print axioms Primorial.OccupationFlux.Vscale
#print axioms Primorial.OccupationFlux.Ascale
#print axioms Primorial.OccupationFlux.Cscale
#print axioms Primorial.OccupationFlux.incoming
#print axioms Primorial.OccupationFlux.balance
#print axioms Primorial.OccupationFlux.root_loop
#print axioms Primorial.OccupationFlux.cov_adjust
#print axioms Primorial.OccupationFlux.cut
#print axioms Primorial.OccupationFlux.clip
#print axioms Primorial.OccupationFlux.layer
#print axioms Primorial.OccupationFlux.first_birth
#print axioms Primorial.OccupationFlux.joint
#print axioms Primorial.OccupationFlux.split_mass
#print axioms Primorial.OccupationFlux.binary_chain
#print axioms Primorial.OccupationFlux.energy
#print axioms Primorial.OccupationFlux.conditional_gap
