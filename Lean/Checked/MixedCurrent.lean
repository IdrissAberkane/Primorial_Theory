import Std

/-! Chapter 14. Mixed differences. Local identities use integer masses,
    with rational denominators cleared where necessary. -/
namespace Primorial.MixedCurrent

def partialSum (u : Nat → Int) : Nat → Int
  | 0 => 0
  | i + 1 => partialSum u i + u i

theorem primitive (u : Nat → Int) (i : Nat) :
    partialSum u (i+1) - partialSum u i = u i := by
  rw [partialSum]
  omega

theorem line_sum (v : Nat → Int) (n : Nat) :
    partialSum (fun i => v (i+1) - v i) n = v n - v 0 := by
  induction n with
  | zero => simp [partialSum]
  | succ n ih => rw [partialSum, ih]; omega

theorem closing (v : Nat → Int) (q : Nat) (h : v q = v 0) :
    partialSum (fun i => v (i+1) - v i) q = 0 := by
  rw [line_sum, h]; omega

theorem transfer (w u : Nat → Int) (n : Nat) :
    partialSum (fun i => w i * (u (i+1) - u i) +
      (w (i+1) - w i) * u (i+1)) n = w n * u n - w 0 * u 0 := by
  induction n with
  | zero => simp [partialSum]
  | succ n ih => rw [partialSum, ih]; grind

theorem corner (a b c d : Int) :
    (a-b)-(c-d) = (a-c)-(b-d) := by omega

theorem centering {a b x : Int} (ha : a ≤ x) (hb : x ≤ b) :
    -(b-a) ≤ 2*x-(a+b) ∧ 2*x-(a+b) ≤ b-a := by omega

theorem extremal_pair (r s c k : Int) :
    k*(r-c) - k*(s-c) = k*(r-s) := by grind

theorem common_baseline (a b c d k : Int) :
    ((a+k)-(b+k))-((c+k)-(d+k)) = (a-b)-(c-d) := by omega

theorem split_step (p n l r a b : Int) :
    (p+l)*(n+r)*(a-b) =
    p*n*(a-b) + p*r*(a-b) + l*n*(a-b) + l*r*(a-b) := by grind

theorem cvc (t : Int) :
    9*(49+512*t) = 64*(7+72*t)-7 ∧
    (49+512*t)%7 = t%7 := by omega

theorem shifted_laplacian (a b c : Int) :
    (a-b)-(b-c) = -(2*b-a-c) := by omega

theorem inner_flux (a b c : Int) :
    2*(a-b) + 2*(2*b-a-c) = 2*(b-c) := by omega

theorem arc_growth (h r q : Nat) (hr : h < r) (hc : h+r < q) :
    min (h+1) (min r (q-r)) = min h (min r (q-r)) + 1 := by omega

theorem nearest {y b m : Int} (hy : 0 < y) (hy' : y ≤ m)
    (hb : 0 < b) (hb' : b ≤ m) :
    max (y-b) (b-y) < min (y+b) (2*m+1-y-b) := by omega

theorem end_pair (m : Nat) :
    2*((m+1)/2) = m ∨ 2*((m+1)/2) = m+1 := by omega

def seven : Nat → Int
  | 0 => 0
  | 1 => 3
  | 2 => 6
  | 3 => 2
  | 4 => -2
  | 5 => -6
  | _ => -3

def second (i : Nat) : Int :=
  2*seven i - seven ((i+1)%7) - seven ((i+6)%7)

theorem charges_seven :
    (List.range 7).map second = [0,0,7,0,0,-7,0] := by decide

theorem mass_seven :
    ((List.range 7).map (fun i => (seven i).natAbs)).sum = 22 := by decide

theorem first_ramp (i h l : Int) :
    l*(2*i-h)-l*(2*(i-1)-h) = 2*l := by grind

theorem second_ramp (j h l : Int) :
    h*(2*j-l)-h*(2*(j+1)-l) = -2*h := by grind

theorem absolute_step_even (a : Int) :
    (2*(a+1))^2 = (2*a)^2 + 4*(2*a+1) := by grind

theorem absolute_step_odd (a : Int) :
    (2*(a+1)+1)^2+1 = (2*a+1)^2+1 + 4*(2*a+2) := by grind

theorem parity_cost (m : Nat) :
    (m+1)*(m%2) + m*((m+1)%2) = 2*((m+1)/2) := by
  have h : m%2 = 0 ∨ m%2 = 1 := by omega
  rcases h with h | h
  · have h' : (m+1)%2 = 1 := by omega
    rw [h,h']; omega
  · have h' : (m+1)%2 = 0 := by omega
    rw [h,h']; omega

theorem combine (m a b : Int) :
    (m+1)*(m^2+a)+m*((m+1)^2+b) =
    (2*m+1)*m*(m+1)+(m+1)*a+m*b := by grind

end Primorial.MixedCurrent

#print axioms Primorial.MixedCurrent.primitive
#print axioms Primorial.MixedCurrent.line_sum
#print axioms Primorial.MixedCurrent.closing
#print axioms Primorial.MixedCurrent.transfer
#print axioms Primorial.MixedCurrent.corner
#print axioms Primorial.MixedCurrent.centering
#print axioms Primorial.MixedCurrent.extremal_pair
#print axioms Primorial.MixedCurrent.common_baseline
#print axioms Primorial.MixedCurrent.split_step
#print axioms Primorial.MixedCurrent.cvc
#print axioms Primorial.MixedCurrent.shifted_laplacian
#print axioms Primorial.MixedCurrent.inner_flux
#print axioms Primorial.MixedCurrent.arc_growth
#print axioms Primorial.MixedCurrent.nearest
#print axioms Primorial.MixedCurrent.end_pair
#print axioms Primorial.MixedCurrent.charges_seven
#print axioms Primorial.MixedCurrent.mass_seven
#print axioms Primorial.MixedCurrent.first_ramp
#print axioms Primorial.MixedCurrent.second_ramp
#print axioms Primorial.MixedCurrent.absolute_step_even
#print axioms Primorial.MixedCurrent.absolute_step_odd
#print axioms Primorial.MixedCurrent.parity_cost
#print axioms Primorial.MixedCurrent.combine
