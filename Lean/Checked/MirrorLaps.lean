import Std

/-! Two pieces of a V orbit, with the launch costs kept separately. -/
namespace Primorial.MirrorLaps

theorem poles (w : Int) :
    (2*w^3-7) - 3*(2*w-1) = 2*(w+1)^2*(w-2) ∧
    4*(w^3+1) + 6*(w^2-1) = 2*(w+1)^2*(2*w-1) := by
  constructor <;> grind

theorem squareHit (u : Int) :
    u^4 - 4*u + 3 = (u-1)^2*(u^2+2*u+3) := by grind

theorem twoLengths (q n t c a h : Nat)
    (hn : 3 ≤ n) (hq : 9*n ≤ q) (ht : 2*t+3 = 3*n)
    (hc : 2*c+1 = n) (ha : 2*a+1 = q+2*n) (hh : 2*h+1 = q) :
    c ≤ h ∧ h < a ∧ a < q ∧
    2*(a-c) = q+n ∧ 2*(q-(a-c)) = q-n ∧
    2*max (t+(a-c)-1) (t+1+(q-(a-c))-1) + 5 = q+4*n ∧
    2*(t+(h-c))+3 = q+2*n := by omega

theorem cut (q i j d : Nat) (hd : 0 < d) (hlt : d < q) :
    (max (i+d-1) (j+(q-d)-1) ≤ q) ↔ j ≤ d+1 ∧ d+i ≤ q+1 := by
  omega

theorem retry (b i j d g : Nat)
    (hi : i ≤ b) (hj : j ≤ b)
    (hd : d < 9*b) (lo : 5*b ≤ g) (up : g ≤ 7*b)
    (bad : ¬ (0 < d ∧ j ≤ d+1 ∧ d+i ≤ 9*b+1)) :
    let e := if d+g < 9*b then d+g else d+g-9*b
    4*b ≤ e ∧ e ≤ 8*b ∧ j+3*b ≤ e+1 ∧ e+i ≤ 9*b+1 := by
  dsimp
  split <;> omega

theorem scaledRatio (m z c v : Int) :
    (m*z+c)*(1+v) - c - m*z = (m*z+c)*v := by grind

theorem permutationStep (m c x y : Int) :
    (m*x+c)*y - (m*y+c)*x = c*(y-x) := by grind

#print axioms poles
#print axioms squareHit
#print axioms twoLengths
#print axioms cut
#print axioms retry
#print axioms scaledRatio
#print axioms permutationStep
end Primorial.MirrorLaps
