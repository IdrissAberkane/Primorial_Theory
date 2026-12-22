import Std

/-! Algebra for the shifted logarithm in SIEVE.THM004 and the singleton
    endpoint in CELL.COR001. The analytic input, prime measure and
    limiting estimates are given in the chapter. -/
namespace Primorial.Edition.ShiftedSquare

-- A saving c on the short side pays for shifting ℓ to R = ℓ+b.
-- The two sides have been multiplied by ℓ².
theorem shortSide (l b c : Rat) (hl : 0 ≤ l) (hb : 0 ≤ b) (hc : 2*b ≤ c) :
    (l+b)*(2*l-c) ≤ 2*l^2 := by
  have t := Rat.mul_nonneg hl (show 0 ≤ c-2*b by grind)
  have r := Rat.mul_nonneg hb (show 0 ≤ c by grind)
  grind

-- t represents log q and r represents R(x/q). The two powers of R/r
-- come from the normalization of the count and the logarithmic error.
theorem child (l b t R r v : Rat) (hR : R = l+b) (hr : r = l-t+b)
    (hv : R = v*t) (h2 : 2*t ≤ R) :
    R ≤ 2*r ∧ r = (v-1)*t ∧ R*(v-1) = r*v ∧
    R^2*(v-1)^2 = r^2*v^2 := by
  have h : R*(v-1) = r*v := by grind
  have hh := congrArg (fun x : Rat => x*x) h
  grind

theorem longChild (R r t : Rat) (hr : r = R-t) (h3 : 3*t ≤ R) :
    2*R ≤ 3*r := by grind

-- (3/2)^(1/100) < 201/200. The kernel plus two error budgets contracts.
theorem rootBound : (3:Nat)*200^100 < 2*201^100 := by decide +kernel

theorem contract (f c e : Rat) (hf : f ≤ 201/200) (hc : 0 ≤ c)
    (he : e ≤ c/100) : c*((49/50)*f + 1/200) + e ≤ c := by
  have t := Rat.mul_nonneg hc (show 0 ≤ 201/200-f by grind)
  grind

-- For t = log(a√x+1) write u = t-ℓ/2. With gap g = b-2u, the identity
-- s-1 = (R+g)/(R-g) follows by division by the positive denominators.
theorem lowerProfile (l b u R t g : Rat) (hR : R = l+b) (ht : 2*t = l+2*u)
    (hg : g = b-2*u) (hu : 0 ≤ u) (h : 2*u < b) (hl : 2*b ≤ l) :
    0 < g ∧ 2*t < R ∧ R ≤ 3*t ∧
    2*(R-t) = R+g ∧ 2*t = R-g ∧ 4*g = 4*b-8*u := by
  grind

-- The first nine terms of the exponential series at t suffice to
-- bound log(6+x^(-1/2)) by t once log x ≥ 200.
private def cutoff : Rat := 57340919/32000000

theorem profileCut :
    6 + (1:Rat)/2^100 <
    1 + cutoff + cutoff^2/2 + cutoff^3/6 + cutoff^4/24 + cutoff^5/120 +
    cutoff^6/720 + cutoff^7/5040 + cutoff^8/40320 := by decide +kernel

-- At that bound, 4g·(ℓ/R)² ≥ 1/16. This is the profile before
-- the asymptotic allowance.
theorem calibrated (l u : Rat) (hl : 200 ≤ l) (hu : u ≤ cutoff) :
    (l+18/5)^2 ≤ 64*(18/5-2*u)*l^2 := by
  have lp : 0 ≤ l := by grind
  have t := Rat.mul_nonneg (Rat.mul_nonneg lp lp) (show 0 ≤ cutoff-u by grind)
  have r := Rat.mul_nonneg (show 0 ≤ (509/500)*l - (l+18/5) by grind)
                            (show 0 ≤ (509/500)*l + (l+18/5) by grind)
  unfold cutoff at *
  grind

-- At the real endpoint Y, with W = Y^j, the parameter interval has
-- length H/D. This is the inequality Y² ≤ a² H/D before division.
theorem realCell (D W Y H a : Rat) (hd : D ≤ W) (he : Y^2*W ≤ a^2*H) :
    Y^2*D ≤ a^2*H := by
  have hy : 0 ≤ Y*Y := by
    by_cases h : 0 ≤ Y
    · exact Rat.mul_nonneg h h
    · have h' : 0 ≤ -Y := by grind
      have hh := Rat.mul_nonneg h' h'
      grind
  have t := Rat.mul_nonneg hy (show 0 ≤ W-D by grind)
  grind

-- At a = 6 let H = 4 and j = 1. Then Y ≥ 5. Ask for the residue
-- modulo five after a test at three. The parameter interval has length
-- 4/5 but some such cell has zero integer sites.
example : (5:Rat)^3 ≤ 6^2*4 ∧
    (3:Rat)^2 ≤ 6^2*(4/5) ∧ (4:Nat)/5 = 0 := by decide +kernel

end Primorial.Edition.ShiftedSquare
