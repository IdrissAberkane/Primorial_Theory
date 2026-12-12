import Std

/-! CH06 · Exponential tilting of finite alphabets.
  All estimates are cleared of positive denominators. The real inputs
  p = exp(-tU), d = tanh(tU/2), 0 ≤ 2d ≤ tU come from the chapter. -/

namespace Primorial.Tilting
open Lean.Grind

variable {ι : Type} {A : Type} [CommRing A]

def total (x : ι → A) : List ι → A
  | [] => 0
  | i::s => x i + total x s

theorem distribute (s : List ι) (x y : ι → A) :
    total (fun i => x i + y i) s = total x s + total y s := by
  induction s with
  | nil => simp only [total]; grind
  | cons i s ih => simp only [total, ih]; grind

theorem scale (s : List ι) (x : ι → A) (a : A) :
    total (fun i => a*x i) s = a*total x s := by
  induction s with
  | nil => simp only [total]; grind
  | cons i s ih => simp only [total, ih]; grind

theorem reindex (s : List ι) (σ : ι → ι) (x : ι → A)
    (hp : (s.map σ).Perm s) :
    total (fun i => x (σ i)) s = total x s := by
  have hm : total (fun i => x (σ i)) s = total x (s.map σ) := by
    clear hp
    induction s with
    | nil => rfl
    | cons i s ih => simp only [List.map_cons, total, ih]
  rw [hm]
  clear hm
  generalize s.map σ = v at *
  induction hp with
  | nil => rfl
  | cons i _ ih => simp only [total, ih]
  | swap => simp only [total]; grind
  | trans _ _ ih₁ ih₂ => rw [ih₁, ih₂]

def pairs (s : List ι) (k : ι → ι → A) : A :=
  total (fun i => total (k i) s) s

theorem pair_reindex (s : List ι) (σ : ι → ι) (k : ι → ι → A)
    (hs : (s.map σ).Perm s) :
    pairs s (fun i j => k (σ i) (σ j)) = pairs s k := by
  unfold pairs
  have h (i : ι) := reindex s σ (k (σ i)) hs
  simp only [h]
  exact reindex s σ (fun i => total (k i) s) hs

theorem pair_scale (s : List ι) (a : A) (k : ι → ι → A) :
    pairs s (fun i j => a*k i j) = a*pairs s k := by
  unfold pairs
  simp only [scale]

theorem pair_distribute (s : List ι) (x y : ι → ι → A) :
    pairs s (fun i j => x i j + y i j) = pairs s x + pairs s y := by
  unfold pairs
  simp only [distribute]

/-- Magnitude squared of one binary factor, cleared of (1+r)².
x and y are the real and imaginary parts of the phase. -/
theorem binary_ratio (x y r c d : A)
    (hz : x^2+y^2 = 1) (hc : 2*c^2=1+x) (hd : (1+r)*d=1-r) :
    (1+r*x)^2+(r*y)^2 = (1+r)^2*(c^2+(1-c^2)*d^2) := by
  have hh : (1+r)^2*d^2 = (1-r)^2 := by grind
  grind

def factors (x : ι → A) : List ι → A
  | [] => 1
  | i::s => x i * factors x s

/-- Product expansion acting on moments indexed by nonnegative exponents. -/
def expand (c u : ι → A) (q : ι → Nat) (M : Nat → A) :
    List ι → Nat → A
  | [], j => M j
  | i::s, j => c i * expand c u q M s j + u i * expand c u q M s (j+q i)

/-- Replacing each moment M j by t^j recovers the polynomial itself. -/
theorem moment_expansion (s : List ι) (c u : ι → A) (q : ι → Nat)
    (t : A) (j : Nat) :
    expand c u q (fun k => t^k) s j =
      t^j * factors (fun i => c i + u i * t^(q i)) s := by
  induction s generalizing j with
  | nil => simp only [expand, factors]; grind
  | cons i s ih =>
    rw [expand, ih, ih, factors, Semiring.pow_add]
    grind

variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedRing A]

theorem total_le (s : List ι) (x y : ι → A) (h : ∀ i, x i ≤ y i) :
    total x s ≤ total y s := by
  induction s with
  | nil => simp only [total]; grind
  | cons i s ih => have hi := h i; simp only [total]; grind

theorem remove_mass (m a b : A) (hm : 0 < m) (h : m*a ≤ m*b) :
    a ≤ b := by
  by_cases ht : a ≤ b
  · exact ht
  have hp := OrderedRing.mul_lt_mul_of_pos_left (show b < a by grind) hm
  grind

/-- Two local estimates on the projection x, when p ≤ r ≤ 1. -/
theorem projection (p c r x : A) (hp : 0 ≤ p)
    (hc : 0 ≤ c) (hu : c ≤ 1) (hr : p ≤ r) (hv : r ≤ 1)
    (hx : -1 ≤ x) (hy : x ≤ 1) :
    p*(1-c)*(r+r*x) - (1+c)*(r-r*x) ≤ 2*p*(x-c) := by
  have h₁ := OrderedRing.mul_nonneg
    (OrderedRing.mul_nonneg hp (show 0 ≤ 1-c by grind))
    (OrderedRing.mul_nonneg (show 0 ≤ 1-r by grind) (show 0 ≤ 1+x by grind))
  have h₂ := OrderedRing.mul_nonneg (show 0 ≤ 1+c by grind)
    (OrderedRing.mul_nonneg (show 0 ≤ r-p by grind) (show 0 ≤ 1-x by grind))
  grind

/-- x is the projection onto the direction of the tilted sum.
Only an upper bound on the original mean projection is required. -/
theorem arbitrary_odds (s : List ι) (x r : ι → A) (p c B : A)
    (hp : 0 ≤ p) (hc : 0 ≤ c) (hu : c ≤ 1)
    (hr : ∀ i, p ≤ r i ∧ r i ≤ 1) (hx : ∀ i, -1 ≤ x i ∧ x i ≤ 1)
    (hmean : total (fun i => x i - c) s ≤ 0)
    (hm : 0 < total r s)
    (hb : total (fun i => r i * x i) s = B * total r s) :
    p*(1-c)*(1+B) ≤ (1+c)*(1-B) := by
  let f := fun i => p*(1-c)*(r i+r i*x i) - (1+c)*(r i-r i*x i)
  have he : total f s =
      p*(1-c)*(total r s + total (fun i => r i*x i) s) -
      (1+c)*(total r s - total (fun i => r i*x i) s) := by
    clear hmean hm hb
    induction s with
    | nil => simp only [total]; grind
    | cons i s ih => simp only [total, ih]; unfold f; grind
  have h := total_le s f (fun i => 2*p*(x i-c)) (fun i =>
    projection p c (r i) (x i) hp hc hu (hr i).1 (hr i).2 (hx i).1 (hx i).2)
  rw [he, hb, scale s (fun i => x i-c) (2*p)] at h
  have h₀ := OrderedRing.mul_le_mul_of_nonneg_left hmean (show 0 ≤ 2*p by grind)
  apply remove_mass (total r s) _ _ hm
  grind

/-- d=(1-p)/(1+p), y=tU. The second estimate is linear in y. -/
theorem arbitrary_relax (p c B d y : A)
    (hp : 0 ≤ p) (hc : 0 ≤ c) (hu : c ≤ 1)
    (hd : 0 ≤ d) (he : (1+p)*d = 1-p) (hy : 2*d ≤ y)
    (h : p*(1-c)*(1+B) ≤ (1+c)*(1-B)) :
    B*(1+c*d) ≤ c+d ∧ 2*B ≤ 2*c+(1-c^2)*y := by
  have h₁ : B*(1+c*d) ≤ c+d := by
    apply remove_mass (1+p) _ _ (by grind)
    have h₀ : (1+p)*d*c*B = (1-p)*c*B := by rw [he]
    grind
  refine ⟨h₁, ?_⟩
  have h₂ : 0 ≤ 1-c^2 := by
    have hh := OrderedRing.mul_nonneg hc (show 0 ≤ 1-c by grind)
    grind
  have h₃ := OrderedRing.mul_le_mul_of_nonneg_left hy h₂
  by_cases hk : B ≤ c
  · have hh := OrderedRing.mul_nonneg h₂ hd
    grind
  · have hh := OrderedRing.mul_nonneg (OrderedRing.mul_nonneg hc hd)
      (show 0 ≤ B-c by grind)
    grind

/-- If diametrically paired weights have product p, their sum is ≤ 1+p. -/
theorem reflected_mass (s : List ι) (σ : ι → ι) (r : ι → A) (p : A)
    (hs : (s.map σ).Perm s) (hr : ∀ i, r i ≤ 1)
    (hp : ∀ i, r i*r (σ i) = p) :
    2 * total r s ≤ (1+p) * total (fun _ => 1) s := by
  have he (i : ι) : r i + r (σ i) ≤ (1+p)*1 := by
    have h := OrderedRing.mul_nonneg (show 0 ≤ 1-r i by have := hr i; grind)
      (show 0 ≤ 1-r (σ i) by have := hr (σ i); grind)
    have hh := hp i
    grind
  have h := total_le s _ _ he
  rw [distribute, reindex s σ r hs, scale s (fun _ => 1) (1+p)] at h
  grind

/-- AM–GM on the pair products, proved by difference of squares. -/
theorem pair_mean (a b p : A) (ha : 0 ≤ a) (hb : 0 ≤ b) (hp : a*b = p^2) :
    2*p ≤ a+b := by
  by_cases ht : 2*p ≤ a+b
  · exact ht
  have h := OrderedRing.mul_lt_mul_of_pos_left
    (show a+b < 2*p by grind) (show 0 < 2*p + (a+b) by grind)
  have hg : 0 ≤ (a-b)^2 := OrderedRing.sq_nonneg
  grind

/-- Reflection leaves the nonnegative defect kernel k unchanged.
For phases take k i j = 1 - Re(z i * conj(z j)). -/
theorem reflected_deficit (s : List ι) (σ : ι → ι) (r : ι → A) (k : ι → ι → A)
    (p : A) (hs : (s.map σ).Perm s) (hr : ∀ i, 0 ≤ r i)
    (hp : ∀ i, r i*r (σ i) = p)
    (hk : ∀ i j, 0 ≤ k i j) (hsym : ∀ i j, k (σ i) (σ j) = k i j) :
    p * pairs s k ≤ pairs s (fun i j => r i * r j * k i j) := by
  let f := fun i j => r i * r j * k i j
  have h (i j : ι) : (2*p)*k i j ≤ f i j + f (σ i) (σ j) := by
    have ha := OrderedRing.mul_nonneg (hr i) (hr j)
    have hb := OrderedRing.mul_nonneg (hr (σ i)) (hr (σ j))
    have he : r i*r j*(r (σ i)*r (σ j)) = p^2 := by
      have hi := hp i
      have hj := hp j
      grind
    have hm := OrderedRing.mul_le_mul_of_nonneg_right
      (pair_mean _ _ p ha hb he) (hk i j)
    unfold f
    rw [hsym]
    grind
  have hsum : pairs s (fun i j => (2*p)*k i j) ≤
      pairs s (fun i j => f i j + f (σ i) (σ j)) :=
    total_le s _ _ (fun i => total_le s _ _ (h i))
  rw [pair_scale, pair_distribute, pair_reindex s σ f hs] at hsum
  change p * pairs s k ≤ pairs s f
  grind

/-- The diagonal of the normalized tilted mean is controlled by the
mass and the deficit. N = number of letters and R = tilted total. -/
theorem reflected_ratio (N R p c B d : A)
    (hN : 0 < N) (hR : 0 < R) (hp : 0 ≤ p) (hB : B^2 ≤ 1)
    (hd : (1+p)*d = 1-p)
    (hm : 2*R ≤ (1+p)*N)
    (hf : p*(N^2*(1-c^2)) ≤ R^2*(1-B^2)) :
    B^2 ≤ c^2 + (1-c^2)*d^2 := by
  have hh : 0 < (1+p)*N := by
    have := OrderedRing.mul_nonneg hp (show 0 ≤ N by grind)
    grind
  have hs := OrderedRing.mul_le_mul_of_nonneg_right hm
    (show 0 ≤ (1+p)*N + 2*R by grind)
  have ht := OrderedRing.mul_le_mul_of_nonneg_right hs
    (show 0 ≤ 1-B^2 by grind)
  have he : (1+p)^2*d^2 = (1-p)^2 := by grind
  have hv : 0 < ((1+p)*N)^2 := by
    have := OrderedRing.mul_lt_mul_of_pos_left hh hh
    grind
  apply remove_mass _ _ _ hv
  have hi : ((1+p)*N)^2 * ((1-c^2)*d^2) = N^2 * (1-c^2)*(1-p)^2 := by grind
  grind

/-- Release the quadratic penalty when the uniform mean is nonzero. -/
theorem reflected_relax (c B d y : A)
    (hu : c^2 ≤ 1) (hd : 0 ≤ d) (hy : 2*d ≤ y)
    (h : B^2 ≤ c^2+(1-c^2)*d^2) :
    8*c*B ≤ 8*c^2+(1-c^2)*y^2 := by
  have hs := OrderedRing.mul_le_mul_of_nonneg_right hy (show 0 ≤ y+2*d by grind)
  have ht := OrderedRing.mul_le_mul_of_nonneg_left hs (show 0 ≤ 1-c^2 by grind)
  have hv : 0 ≤ (B-c)^2 := OrderedRing.sq_nonneg
  grind

theorem zero_relax (B d y : A) (hd : 0 ≤ d) (hy : 2*d ≤ y)
    (h : B^2 ≤ d^2) : 2*B ≤ y := by
  by_cases hh : 2*B ≤ y
  · exact hh
  have hv := OrderedRing.mul_lt_mul_of_pos_left
    (show d < B by grind) (show 0 < d+B by grind)
  grind

theorem ternary_chord (r : A) (hr : 0 ≤ r) (hu : r ≤ 1) :
    1-r+r^2 ≤ 1 ∧ 4*(1-r+r^2) = (1+r)^2+3*(1-r)^2 := by
  have := OrderedRing.mul_nonneg hr (show 0 ≤ 1-r by grind)
  grind

/-- For either primitive ternary phase, twice the local ratio is bounded
by 1+3y²/8 after setting y=tU. -/
theorem ternary_relax (B d y : A) (hd : 0 ≤ d) (hy : 2*d ≤ y)
    (h : 4*B^2 ≤ 1+3*d^2) : 16*B ≤ 8+3*y^2 := by
  have hs := OrderedRing.mul_le_mul_of_nonneg_right hy (show 0 ≤ y+2*d by grind)
  have ht : 0 ≤ (2*B-1)^2 := OrderedRing.sq_nonneg
  grind

theorem positive_product (s : List ι) (x : ι → A) (hx : ∀ i, 0 ≤ x i) :
    0 ≤ factors x s := by
  induction s with
  | nil => rw [factors]; grind
  | cons i s ih => rw [factors]; exact OrderedRing.mul_nonneg (hx i) ih

theorem product_bound (s : List ι) (x y : ι → A)
    (hx : ∀ i, 0 ≤ x i) (h : ∀ i, x i ≤ y i) :
    factors x s ≤ factors y s := by
  induction s with
  | nil => simp only [factors]; grind
  | cons i s ih =>
    have h₁ := OrderedRing.mul_le_mul_of_nonneg_right (h i) (positive_product s x hx)
    have h₂ := OrderedRing.mul_le_mul_of_nonneg_left ih
      (show 0 ≤ y i by have := hx i; have := h i; grind)
    simp only [factors]; grind

/-- Every local factor may have its own exponent q i. In particular use
one on vanishing axes and two on the other reflected axes. -/
theorem moment_bound (s : List ι) (c u : ι → A) (q : ι → Nat)
    (M N : Nat → A) (j : Nat) (hc : ∀ i, 0 ≤ c i) (hu : ∀ i, 0 ≤ u i)
    (h : ∀ k, M k ≤ N k) :
    expand c u q M s j ≤ expand c u q N s j := by
  induction s generalizing j with
  | nil => exact h j
  | cons i s ih =>
    have h₁ := OrderedRing.mul_le_mul_of_nonneg_left (ih j) (hc i)
    have h₂ := OrderedRing.mul_le_mul_of_nonneg_left (ih (j+q i)) (hu i)
    rw [expand, expand]
    grind

/-- The gap reserved by the first compensated switch dominates even
the total displacement bound needed for every later launch. -/
theorem tail_gap (L j : Nat) (h : j < L) :
    9*j ≤ 3^L := by
  induction L generalizing j with
  | zero => omega
  | succ L ih =>
    by_cases hL : L ≤ 1
    · have h' : L = 0 ∨ L = 1 := by omega
      rcases h' with ha | ha <;> subst L <;> omega
    · have hm := ih (L-1) (by omega)
      rw [Nat.pow_succ]
      omega

/-- A geometric series without division. -/
theorem geometric_cap (n : Nat) (r : A) (hr : 0 ≤ r) :
    (1-r) * total (fun j => r^j) (List.range n) ≤ 1 := by
  have he : (1-r) * total (fun j => r^j) (List.range n) = 1-r^n ∧
      0 ≤ r^n := by
    induction n with
    | zero => simp only [List.range_zero, total, Semiring.pow_zero]; grind
    | succ n ih =>
      have hp := OrderedRing.mul_nonneg ih.2 hr
      have ha : total (fun j => r^j) (List.range (n+1)) =
          r^n + total (fun j => r^j) (List.range n) := by
        rw [List.range_succ]
        generalize List.range n = s
        induction s with
        | nil => simp only [List.nil_append, total]
        | cons i s h => simp only [List.cons_append, total, h]; grind
      rw [ha, Semiring.pow_succ]
      grind
  grind

/-- Common units divide out the homothetic multiplier on the switched tail.
b is the initial Z, a the correction, z the all-low Z and u the spread. -/
theorem tail_margin (b a z u : A)
    (hb : 16 ≤ b) (ha : 125*a ≤ 128) (hz : z = b-a) (hu : u ≤ a) :
    117*u ≤ 8*z := by grind

theorem tail_margin_sharp (b a z u : A)
    (hb : 16 ≤ b) (ha : 524285*a ≤ 524288) (hz : z = b-a) (hu : u ≤ a) :
    491517*u ≤ 32768*z := by grind

end Primorial.Tilting

#print axioms Primorial.Tilting.distribute
#print axioms Primorial.Tilting.scale
#print axioms Primorial.Tilting.reindex
#print axioms Primorial.Tilting.pair_reindex
#print axioms Primorial.Tilting.pair_scale
#print axioms Primorial.Tilting.pair_distribute
#print axioms Primorial.Tilting.binary_ratio
#print axioms Primorial.Tilting.moment_expansion
#print axioms Primorial.Tilting.total_le
#print axioms Primorial.Tilting.remove_mass
#print axioms Primorial.Tilting.projection
#print axioms Primorial.Tilting.arbitrary_odds
#print axioms Primorial.Tilting.arbitrary_relax
#print axioms Primorial.Tilting.reflected_mass
#print axioms Primorial.Tilting.pair_mean
#print axioms Primorial.Tilting.reflected_deficit
#print axioms Primorial.Tilting.reflected_ratio
#print axioms Primorial.Tilting.reflected_relax
#print axioms Primorial.Tilting.zero_relax
#print axioms Primorial.Tilting.ternary_chord
#print axioms Primorial.Tilting.ternary_relax
#print axioms Primorial.Tilting.positive_product
#print axioms Primorial.Tilting.product_bound
#print axioms Primorial.Tilting.moment_bound
#print axioms Primorial.Tilting.tail_gap
#print axioms Primorial.Tilting.geometric_cap
#print axioms Primorial.Tilting.tail_margin
#print axioms Primorial.Tilting.tail_margin_sharp
