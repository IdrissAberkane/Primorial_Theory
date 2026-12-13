import Std

/-! Local algebra of oriented boundaries, triangular spin profiles and least energy. -/
namespace Primorial.SpinCurl

def tent (h r : Int) := if r = 0 then 0 else min (r - 1) (2*h + 1 - r)
def spin (h r : Int) : Int := if r = 0 then 0 else if r ≤ h then 1 else -1

theorem step (h r : Int) (hp : 0 < h) (lo : 0 ≤ r) (hi : r ≤ 2*h) :
    tent h (if r = 2*h then 0 else r+1) - tent h r = spin h r := by
  unfold tent spin
  repeat' first | split | omega

theorem height (h r : Int) (hp : 0 < h) (lo : 0 ≤ r) (hi : r ≤ 2*h) :
    0 ≤ tent h r ∧ tent h r ≤ h := by
  unfold tent; split <;> omega

def seg (g : Nat → Int) (a : Nat) : Nat → Int
  | 0 => 0
  | k+1 => seg g a k + g (a+k+1) - g (a+k)

theorem endpoints (g : Nat → Int) (a k : Nat) :
    seg g a k = g (a+k) - g a := by
  induction k with
  | zero => simp [seg]
  | succ k ih => rw [seg, ih, ← Nat.add_assoc]; omega

theorem complementary (s l q : Int) (p : -l ≤ s ∧ s ≤ l)
    (c : -(q-l) ≤ -s ∧ -s ≤ q-l) : -min l (q-l) ≤ s ∧ s ≤ min l (q-l) := by
  omega

def curl (b r t l : Int) := b + r - t - l

theorem mixed (g g' h h' s k m : Int) (a : g' - g = s) (b : h' - h = s) :
    curl (-k*h) ((m-k)*g') (-k*h') ((m-k)*g) = m*s := by
  unfold curl; grind

theorem seam (x y e : Int) : x * e + y * (-e) = (x-y)*e := by grind

theorem faces (a b c d e f g : Int) :
    curl a b c d + curl e f g b = curl (a+e) f (c+g) d := by
  unfold curl; omega

theorem hole : (0 : Int) + 0 + 2 - 1 = 1 := by decide

theorem gradient (a b c d : Int) : curl (b-a) (c-b) (c-d) (d-a) = 0 := by
  unfold curl; omega

theorem gram (a b x y : Int) :
    (a*a+b*b)*(x*x+y*y) = (a*y-b*x)^2 + (a*x+b*y)^2 := by grind

theorem pythagoras (a b x y : Int) (h : a*x+b*y = 0) :
    (a+x)^2+(b+y)^2 = a^2+b^2+x^2+y^2 := by grind

theorem variance_identity (q h : Int) (hq : q = 2*h+1) :
    16*(q*h*(2*h*h+1)-3*h^4) = (q*q-1)*(q*q+3) := by
  subst q; grind

theorem ramp (i j r : Int) (adj : j = i + 1 ∨ j = i + 1 - r) :
    (-2*j+r-1)-(-2*i+r-1) = -2 ∨ (-2*j+r-1)-(-2*i+r-1) = 2*r-2 := by omega

theorem mean_cost (x y : Int) : 2*(x*x+y*y) - (x+y)^2 = (x-y)^2 := by grind

theorem reciprocal_gap (a b : Int) : (a+b)*b - b*b = a*b := by grind

end Primorial.SpinCurl

#print axioms Primorial.SpinCurl.step
#print axioms Primorial.SpinCurl.height
#print axioms Primorial.SpinCurl.endpoints
#print axioms Primorial.SpinCurl.complementary
#print axioms Primorial.SpinCurl.mixed
#print axioms Primorial.SpinCurl.seam
#print axioms Primorial.SpinCurl.faces
#print axioms Primorial.SpinCurl.hole
#print axioms Primorial.SpinCurl.gradient
#print axioms Primorial.SpinCurl.gram
#print axioms Primorial.SpinCurl.pythagoras
#print axioms Primorial.SpinCurl.variance_identity
#print axioms Primorial.SpinCurl.ramp
#print axioms Primorial.SpinCurl.mean_cost
#print axioms Primorial.SpinCurl.reciprocal_gap
