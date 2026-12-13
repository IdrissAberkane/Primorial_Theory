import Std

/-! Chapter 22 A. Local exclusions, mixtures, survivor spans and integer census checks. -/
namespace Primorial.TabooMoments

theorem two_shifts (q a b c : Int) :
    q-(a+b-c) = q-a-b+c := by omega

theorem repeat_shift (q a : Int) :
    q-(2*a-a) = q-a := by omega

theorem three_shifts (q a b c x y z t : Int) :
    q-(a+b+c-x-y-z+t) = (q-a-b+x)-(c-y-z+t) := by omega

theorem repeated_label (z w : Int) :
    1+(z-1)+(w-1)+(z-1)*(w-1) = z*w := by grind

theorem mixture (n s m a : Int) :
    n*s*a-(s*m)^2 = n*s*(a-m^2)+s*(n-s)*m^2 := by grind

theorem triangular_step (L : Int) :
    (L+1)*L - L*(L-1) = 2*L := by grind

theorem pair_count (n : Int) :
    n^2 = n + n*(n-1) := by grind

theorem tail_indicator (n j : Int) :
    max 0 (n-j) - max 0 (n-j-1) = if j < n then 1 else 0 := by
  split <;> omega

theorem span_recovery (L h : Int) :
    max 0 (L+1-h) - 2*max 0 (L-h) + max 0 (L-1-h) =
      if L = h then 1 else 0 := by
  split <;> omega

theorem span_count (x y L : Int) :
    max 0 (x-(y-L)) = max 0 (L-(y-x)) := by omega

theorem gap_example :
    56-26 = 30 ∧ 26-4 = 22 ∧ 30-22 = 8 ∧ 22-4 = 18 := by decide

theorem histogram_total :
    28+420+3032+7744+9208+6704+2546+348 = 30030 := by decide

theorem histogram_mean :
    26*28+27*420+28*3032+29*7744+30*9208+31*6704+32*2546+33*348 =
      156*5760 := by decide

theorem histogram_variance :
    (26^2*28+27^2*420+28^2*3032+29^2*7744+30^2*9208+31^2*6704+
      32^2*2546+33^2*348)*77^2*231231 =
      30030*(2304^2*231231+338320*77^2) := by decide

theorem top_count :
    33*77*768 = 2304*847 ∧ 348*5005 = 58*30030 := by decide

theorem span_extrema (L : Int) :
    (154 ≤ L ∧ L < 164 ∧ 150 < L ∧ L ≤ 156) ↔
      (L = 154 ∨ L = 155 ∨ L = 156) := by omega

end Primorial.TabooMoments
#print axioms Primorial.TabooMoments.two_shifts
#print axioms Primorial.TabooMoments.repeat_shift
#print axioms Primorial.TabooMoments.three_shifts
#print axioms Primorial.TabooMoments.repeated_label
#print axioms Primorial.TabooMoments.mixture
#print axioms Primorial.TabooMoments.triangular_step
#print axioms Primorial.TabooMoments.pair_count
#print axioms Primorial.TabooMoments.tail_indicator
#print axioms Primorial.TabooMoments.span_recovery
#print axioms Primorial.TabooMoments.span_count
#print axioms Primorial.TabooMoments.gap_example
#print axioms Primorial.TabooMoments.histogram_total
#print axioms Primorial.TabooMoments.histogram_mean
#print axioms Primorial.TabooMoments.histogram_variance
#print axioms Primorial.TabooMoments.top_count
#print axioms Primorial.TabooMoments.span_extrema
