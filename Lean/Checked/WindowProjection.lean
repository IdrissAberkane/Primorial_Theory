import Std

/-! Chapter 21 A. Integer identities behind projection, conditioning and peak selection. -/
namespace Primorial.WindowProjection

theorem mask_gap (r j w h : Int) :
    j*(r-j) - (r*h-j*w) = (r-j)*(j-h) + j*(w-h) := by grind

theorem complement (r j w h : Int) :
    r*(j-h) - j*(r-w) = -(r*h-j*w) := by grind

theorem slice_excess (b w h : Int) :
    h * ((b+1)*w - (b*w+h)) = h*(w-h) := by grind

theorem slice_deficit (b w h : Int) :
    (w-h)*((b*w+h)-b*w) = h*(w-h) := by grind

theorem peak_defect (x y b s : Int) :
    x*((2*b+1)*y - 2*s) - (x-b*y)*((b+1)*y-x) =
      (x-s)*(x-s) + b*(b+1)*y*y - s*s := by grind

theorem reciprocal_gap (a b : Int) :
    a*a+b*b-2*a*b = (a-b)*(a-b) := by grind

theorem strip (b : Int) (hb : 1 ≤ b) :
    (b+1)*(b+2) ≤ 6*b*b := by
  have x : 0 ≤ (b-1)*(5*b+2) := Int.mul_nonneg (by omega) (by omega)
  grind

theorem near_left (r j : Int) (hj : 0 ≤ j) (h : 2*j ≤ r) :
    r*j ≤ 2*j*(r-j) ∧ j*(r-j) ≤ r*j := by
  have x := Int.mul_nonneg hj (show 0 ≤ r-2*j by omega)
  have y := Int.mul_nonneg hj hj
  grind

theorem near_right (r j : Int) (hj : j ≤ r) (h : r ≤ 2*j) :
    r*(r-j) ≤ 2*j*(r-j) ∧ j*(r-j) ≤ r*(r-j) := by
  have x := Int.mul_nonneg (show 0 ≤ r-j by omega) (show 0 ≤ 2*j-r by omega)
  have y := Int.mul_nonneg (show 0 ≤ r-j by omega) (show 0 ≤ r-j by omega)
  grind

theorem cluster_diameter (a b c e : Int)
    (h : a-c ≤ 2*e) (k : c-b ≤ 2*e) : a-b ≤ 4*e := by omega

theorem quarter (r j : Int) :
    r*r - 4*j*(r-j) = (r-2*j)*(r-2*j) := by grind

theorem next_half (j r : Int) (hj : 0 ≤ j) (hr : j < r) :
    (2*j ≤ r ∧ r < 2*(j+r)) ∨ (2*j ≤ 3*r ∧ 3*r < 2*(j+r)) := by omega

theorem example_peak : 23 % 17 = 6 ∧ 6*(17-6) = 66 ∧ 23*17 = 391 := by decide

theorem example_pair : 103 % 73 = 30 ∧ 30*(73-30) = 1290 ∧ 103*73 = 7519 := by decide

end Primorial.WindowProjection
#print axioms Primorial.WindowProjection.mask_gap
#print axioms Primorial.WindowProjection.complement
#print axioms Primorial.WindowProjection.slice_excess
#print axioms Primorial.WindowProjection.slice_deficit
#print axioms Primorial.WindowProjection.peak_defect
#print axioms Primorial.WindowProjection.reciprocal_gap
#print axioms Primorial.WindowProjection.strip
#print axioms Primorial.WindowProjection.near_left
#print axioms Primorial.WindowProjection.near_right
#print axioms Primorial.WindowProjection.cluster_diameter
#print axioms Primorial.WindowProjection.quarter
#print axioms Primorial.WindowProjection.next_half
#print axioms Primorial.WindowProjection.example_peak
#print axioms Primorial.WindowProjection.example_pair
