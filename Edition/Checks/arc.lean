import Std

/-! The six nonnegative coefficients obstruct positive total for a
    multiplier of degree at most five, after clearing denominators. -/
namespace Primorial.Edition.Gap

theorem sixSites (a b c d e f : Int)
    (s5   : 0 ≤ -a+c+2*d+2*e+f)
    (s8   : 0 ≤ -a-b-c-d+f)
    (s9   : 0 ≤ -a-b-c-d-e)
    (s157 : 0 ≤ -b-c-d-e-f)
    (s158 : 0 ≤ a-c-d-e-f)
    (s161 : 0 ≤ a+2*b+2*c+d-f) :
    a+b+c+d+e+f ≤ 0 := by omega

theorem minTest (v w gap : Int) (hm : 0 ≤ gap)
    (hs : 0 ≤ w-v-2*gap) : v ≤ w := by omega

theorem price43 : (36540 - 36538) * 18269 = (36538 : Nat) := by decide

theorem lift85 : 2*18270 = (18270 + 18269 : Nat) + 1 := by decide

end Primorial.Edition.Gap
