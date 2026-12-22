import Std

/-! Algebra used by the signed factor test. The cancellation property of
    the product strip, the ordered matching argument, and the asymptotic
    estimates are proved in prose. All payoff inequalities below are
    stated before division by the displayed positive normalizers. -/
namespace Primorial.Edition.FactorPayoff

private theorem sq (x : Rat) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Rat.mul_nonneg h h
  · have a : 0 ≤ -x := by grind
    have r := Rat.mul_nonneg a a
    grind

-- Moving the combined mass of a close pair to either endpoint.
-- Other neighbour counts vary linearly, so the charge is concave.
theorem merge (n a b t : Rat) (h0 : 0 ≤ t) (h1 : t ≤ 1) :
    t*(a*(n-a)) + (1-t)*(b*(n-b)) ≤
      (t*a+(1-t)*b)*(n-(t*a+(1-t)*b)) := by
  have hh := Rat.mul_nonneg (Rat.mul_nonneg h0 (show 0 ≤ 1-t by grind)) (sq (a-b))
  grind

-- In a sorted matching the ends must be paired. If the ends are a,d
-- and their respective partners are b,c, then the two pair sums are
-- more than h apart irrespective of the order of b and c.
theorem extremes (a b c d h lower : Rat)
    (h₁ : a+h < c) (h₂ : b ≤ d) (h₃ : lower ≤ a+b) :
    lower+h < c+d := by grind

-- Each ordered edge of a product-law link satisfies
-- s_y/d_y + s_z/d_z ≥ 2. Multiply by d_y d_z first.
theorem links (sy sz dy dz : Rat) (hy : 0 ≤ dy) (hz : 0 ≤ dz)
    (h₁ : dz ≤ sy) (h₂ : dy ≤ sz) : 2*dy*dz ≤ sy*dz + sz*dy := by
  have x := Rat.mul_nonneg (show 0 ≤ sy-dz by grind) hz
  have y := Rat.mul_nonneg (show 0 ≤ sz-dy by grind) hy
  have z := sq (dy-dz)
  grind

-- Three pair charges on an edge, split into the sixfold term and
-- three nonnegative squares.
theorem edge (a b c : Rat) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c) :
    6*a*b*c ≤ a*b*(a+b)+b*c*(b+c)+c*a*(c+a) := by
  have x := Rat.mul_nonneg ha (sq (b-c))
  have y := Rat.mul_nonneg hb (sq (a-c))
  have z := Rat.mul_nonneg hc (sq (a-b))
  grind

-- Product of reciprocal sums for the three balanced multiplicities.
-- If n is 3m+1 or 3m+2, (λ-6)m(m+1)=2 in both cases.
theorem balance (m : Rat) :
    (3*m+1)*(m*m+2*m*(m+1))-9*m*m*(m+1) = 2*m ∧
    (3*m+2)*((m+1)^2+2*m*(m+1))-9*m*(m+1)^2 = 2*(m+1) := by
  grind

-- The extra charge needed in a larger support is bounded by the
-- contribution of uncovered neighbours.
theorem rounding (m n g t y : Rat) (hm : 2 ≤ m) (hn : n ≤ 3*m+2)
    (hy : 0 ≤ y) (ht : 6*g+y ≤ t) (hg : 2*g ≤ (n-2)*y) :
    (6*m*(m+1)+2)*g ≤ m*(m+1)*t := by
  have k := Rat.mul_nonneg (show 0 ≤ m by grind) (show 0 ≤ m-2 by grind)
  have f : 0 ≤ m*(m+1)-(n-2) := by grind
  have j := Rat.mul_nonneg f hy
  have u := Rat.mul_nonneg (show 0 ≤ m*(m+1) by grind)
      (show 0 ≤ t-6*g-y by grind)
  grind

-- The finite payoff at a deterministic list, multiplied by nC.
theorem dual (cap bill hit : Rat) (h₁ : hit ≤ bill) (h₂ : bill ≤ cap)
    (h₃ : 0 ≤ hit) :
    -cap ≤ cap+2*(hit-bill) ∧ cap+2*(hit-bill) ≤ cap := by
  grind

-- Infinite payoff after multiplying by 3. Here b is the mixed-pattern
-- probability and p is the probability of a good triple.
theorem infinite (b p : Rat) (hp : 0 ≤ p) (h : 3*p ≤ b) (hb : 4*b ≤ 3) :
    -3 ≤ 3+24*p-8*b ∧ 3+24*p-8*b ≤ 3 := by
  grind

-- Comparison of the two error terms in the last mixture coefficient.
theorem diagonal (n a : Rat) (h : 2*a ≤ n) (hn : 2 ≤ n) :
    n*(a-2) ≤ (n-4)*(n-a) := by
  have k := Rat.mul_nonneg (show 0 ≤ n-2 by grind) (show 0 ≤ n-2*a by grind)
  grind

-- A signed combination of three balanced letters, two balanced letters
-- and a constant letter. Equalities cancel all three multiplicity types.
theorem recover (g r theta u v : Rat) (hg : u*g = 1) (hr : u*r = v*theta) :
    u - v + (1-u+v) = 1 ∧ u*r-v*theta = 0 ∧
    u*(1-g-r)-v*(1-theta)+(1-u+v) = 0 ∧
    u + v + (1-u+v) = 1+2*v := by
  grind

-- The exact value of the payoff at a good triple. Clear 3C and
-- use λ=n x−3 and 2r/g=(n−2)x−3, where x is the sum of reciprocals.
theorem matchingValue (n x : Rat) :
    (n-1)*((n-2)*(n*x-3)-6) = n*(n-1)*((n-2)*x-3) := by grind

-- The five triples at p=97 lie inside the required strip with
-- strict separation for adjacent entries.
def good (a b c : Nat) : Bool :=
  4*97^2 ≤ 5*a*b*c && 5*a*b*c ≤ 5*97^2 && 5*a < 4*b && 5*b < 4*c

example : good 11 17 43 ∧ good 11 23 31 ∧ good 13 17 41 ∧
    good 13 19 37 ∧ good 13 23 29 := by decide +kernel

example : (27+3*8+3:Nat) = 9*6 ∧ (27-3*8+3:Nat) = 6 ∧
    (1+2*(3:Rat)/2/(9/10)) = 13/3 := by decide +kernel

end Primorial.Edition.FactorPayoff
