import Std

/-! Two-column internal tests for 45 and 117, with k = 2.
In each column there is one off-diagonal donor. The short unit is
sampled once. Its valuation, any compatible lifts and both answer bits
all refer to that same sample. Each nonempty fibre counts once.
-/
namespace Primorial.Edition.ForestDigits

def R (x : Nat) : Nat → Nat
  | 0 => 0
  | m + 1 => 1 + x * R x m

structure Column where
  q : Nat -- receiving prime
  b : Nat -- exponent at q (also the valuation target since k = 2)
  e : Nat -- exponent of the other prime

namespace Column

def modulus (c : Column) := c.q ^ (c.b + 1)
def units (c : Column) :=
  (List.range c.modulus).filter fun x => x % c.q != 0

def valuation (c : Column) (x : Nat) : Bool :=
  let r := R x (c.e + 1)
  r % c.q^c.b == 0 && r % c.modulus != 0

-- Clear x^e in the unit equation (13a).
def full (c : Column) (x : Nat) : Bool :=
  let m := c.q ^ (2 * c.b)
  R c.q (c.b + 1) * R x (c.e + 1) % m == 2 * c.q ^ c.b * x^c.e % m

def lifts (c : Column) (x : Nat) : List Nat :=
  ((List.range (c.q ^ (c.b - 1))).map fun i => x + i * c.modulus).filter c.full

def projected (c : Column) (x : Nat) : Bool := !(c.lifts x).isEmpty
def bits (c : Column) (x : Nat) := (c.valuation x, c.projected x)

-- F = valuation fails, V = valuation only, U = unit pass.
def counts (c : Column) : Nat × Nat × Nat :=
  let answers := c.units.map c.bits
  (answers.count (false, false), answers.count (true, false), answers.count (true, true))

end Column

def three : Column := ⟨3, 2, 1⟩
def five : Column := ⟨5, 1, 2⟩
def thirteen : Column := ⟨13, 1, 2⟩

theorem atThree :
    three.units.length = 18 ∧ three.units.filter three.valuation = [8, 17] ∧
    three.units.flatMap three.lifts = [35] ∧ three.units.filter three.projected = [8] ∧
    three.counts = (16, 1, 1) := by
  decide +kernel

theorem atFive :
    five.units.length = 20 ∧ five.units.filter five.valuation = [] ∧
    five.units.filter five.projected = [] ∧ five.counts = (20, 0, 0) := by
  decide +kernel

set_option maxRecDepth 4096 in
set_option maxHeartbeats 1000000 in
theorem atThirteen :
    thirteen.units.length = 156 ∧ (thirteen.units.filter thirteen.valuation).length = 24 ∧
    thirteen.units.filter thirteen.projected = [35, 107] ∧
    thirteen.counts = (132, 22, 2) := by
  decide +kernel

theorem physical :
    3^2 * 5 = 45 ∧ R 3 3 * R 5 2 = 78 ∧ 78 ≠ 2 * 45 ∧
    three.bits 5 = (false, false) ∧ five.bits 3 = (false, false) ∧
    3^2 * 13 = 117 ∧ R 3 3 * R 13 2 = 182 ∧ 182 ≠ 2 * 117 ∧
    three.bits 13 = (false, false) ∧ thirteen.bits 3 = (true, false) := by
  decide +kernel

/-- The order on both axes is F, V, U. -/
def table (p q : Nat × Nat × Nat) :=
  [p.1, p.2.1, p.2.2].map fun x => [x * q.1, x * q.2.1, x * q.2.2]

theorem joint :
    table three.counts thirteen.counts =
      [[2112, 352, 32], [132, 22, 2], [132, 22, 2]] := by
  rw [atThree.2.2.2.2, atThirteen.2.2.2]
  decide

-- The reference probabilities, signed gaps and joint swap distance.
-- The two columns have laws (f+a, 1-f-u-a-b, u+b) and (f, 1-f-u, u).

def fv (f u a b : Rat) := (f+a)*(1-f-u) - (1-f-u-a-b)*f
def fu (f u a b : Rat) := (f+a)*u - (u+b)*f
def vu (f u a b : Rat) := (1-f-u-a-b)*u - (u+b)*(1-f-u)
def swap (f u a b : Rat) := (fv f u a b).abs + (fu f u a b).abs + (vu f u a b).abs

theorem marginals (f u a b : Rat) :
    -(fv f u a b + fu f u a b) = -a ∧ -(fu f u a b + vu f u a b) = b := by
  unfold fv fu vu
  grind

theorem differences (f u a b : Rat) :
    2 * fv f u a b = (1+f-u)*(a+b) + (1-f-u)*(a-b) ∧
    2 * fu f u a b = (u-f)*(a+b) + (f+u)*(a-b) ∧
    2 * vu f u a b = -(1-f+u)*(a+b) + (1-f-u)*(a-b) := by
  unfold fv fu vu
  grind

private theorem triangle (x y : Rat) : (x+y).abs ≤ x.abs + y.abs := by
  by_cases hx : 0 ≤ x
  all_goals first | rw [Rat.abs_of_nonneg hx] | rw [Rat.abs_of_nonpos (show x ≤ 0 by grind)]
  all_goals by_cases hy : 0 ≤ y
  all_goals first | rw [Rat.abs_of_nonneg hy] | rw [Rat.abs_of_nonpos (show y ≤ 0 by grind)]
  all_goals by_cases hs : 0 ≤ x+y
  all_goals first | rw [Rat.abs_of_nonneg hs]; grind | rw [Rat.abs_of_nonpos (show x+y ≤ 0 by grind)]; grind

private theorem multiplicative (x y : Rat) : (x*y).abs = x.abs * y.abs := by
  by_cases hx : 0 ≤ x
  · rw [Rat.abs_of_nonneg hx]
    by_cases hy : 0 ≤ y
    · rw [Rat.abs_of_nonneg hy, Rat.abs_of_nonneg (Rat.mul_nonneg hx hy)]
    · have h := Rat.mul_nonneg hx (show 0 ≤ -y by grind)
      rw [Rat.abs_of_nonpos (show y ≤ 0 by grind), Rat.abs_of_nonpos (show x*y ≤ 0 by grind)]
      grind
  · rw [Rat.abs_of_nonpos (show x ≤ 0 by grind)]
    by_cases hy : 0 ≤ y
    · have h := Rat.mul_nonneg (show 0 ≤ -x by grind) hy
      rw [Rat.abs_of_nonneg hy, Rat.abs_of_nonpos (show x*y ≤ 0 by grind)]
      grind
    · have h := Rat.mul_nonneg (show 0 ≤ -x by grind) (show 0 ≤ -y by grind)
      rw [Rat.abs_of_nonpos (show y ≤ 0 by grind), Rat.abs_of_nonneg (show 0 ≤ x*y by grind)]
      grind

private theorem twice (x : Rat) : (2*x).abs = 2*x.abs := by
  rw [multiplicative, Rat.abs_of_nonneg (by decide : (0:Rat) ≤ 2)]

/-- Interpolate between equal and opposite displacements at the two
endpoints. For actual probabilities f,u ≥ 0 and f+u ≤ 1. -/
theorem weighted (f u a b : Rat) (hf : 0 ≤ f) (hu : 0 ≤ u) (hs : f+u ≤ 1) :
    2 * swap f u a b ≤ (2+(u-f).abs)*(a+b).abs + (2-f-u)*(a-b).abs := by
  obtain ⟨e₁, e₂, e₃⟩ := differences f u a b
  have t₁ := triangle ((1+f-u)*(a+b)) ((1-f-u)*(a-b))
  have t₂ := triangle ((u-f)*(a+b)) ((f+u)*(a-b))
  have t₃ := triangle (-(1-f+u)*(a+b)) ((1-f-u)*(a-b))
  rw [← e₁, twice, multiplicative, multiplicative,
      Rat.abs_of_nonneg (show 0 ≤ 1+f-u by grind),
      Rat.abs_of_nonneg (show 0 ≤ 1-f-u by grind)] at t₁
  rw [← e₂, twice, multiplicative, multiplicative,
      Rat.abs_of_nonneg (show 0 ≤ f+u by grind)] at t₂
  rw [← e₃, twice, multiplicative, multiplicative, Rat.abs_neg,
      Rat.abs_of_nonneg (show 0 ≤ 1-f+u by grind),
      Rat.abs_of_nonneg (show 0 ≤ 1-f-u by grind)] at t₃
  unfold swap
  grind

/-- The two projected gaps have opposite signs at equal displacements.
The weighted estimate then gives equality. -/
theorem equal (f u d : Rat) (hf : 0 ≤ f) (hu : 0 ≤ u) (hs : f+u ≤ 1) :
    swap f u d d = (2+(u-f).abs)*d.abs := by
  have h₁ : fv f u d d = (1+f-u)*d := by unfold fv; grind
  have h₂ : fu f u d d = (u-f)*d := by unfold fu; grind
  have h₃ : vu f u d d = -(1-f+u)*d := by unfold vu; grind
  unfold swap
  rw [h₁, h₂, h₃, multiplicative, multiplicative, multiplicative, Rat.abs_neg,
      Rat.abs_of_nonneg (show 0 ≤ 1+f-u by grind),
      Rat.abs_of_nonneg (show 0 ≤ 1-f+u by grind)]
  grind

theorem opposite (f u d : Rat) (hf : 0 ≤ f) (hu : 0 ≤ u) (hs : f+u ≤ 1) :
    swap f u d (-d) = (2-f-u)*d.abs := by
  have h₁ : fv f u d (-d) = (1-f-u)*d := by unfold fv; grind
  have h₂ : fu f u d (-d) = (f+u)*d := by unfold fu; grind
  have h₃ : vu f u d (-d) = (1-f-u)*d := by unfold vu; grind
  unfold swap
  rw [h₁, h₂, h₃, multiplicative, multiplicative,
      Rat.abs_of_nonneg (show 0 ≤ 1-f-u by grind),
      Rat.abs_of_nonneg (show 0 ≤ f+u by grind)]
  grind

theorem maximumBound (f u a b m : Rat) (hf : 0 ≤ f) (hu : 0 ≤ u) (hs : f+u ≤ 1)
    (ha : a.abs ≤ m) (hb : b.abs ≤ m) :
    swap f u a b ≤ (2+(u-f).abs)*m ∧ (2+(u-f).abs)*m ≤ 3*m := by
  have limits (x : Rat) (h : x.abs ≤ m) : -m ≤ x ∧ x ≤ m := by
    by_cases h₀ : 0 ≤ x
    · rw [Rat.abs_of_nonneg h₀] at h; grind
    · rw [Rat.abs_of_nonpos (show x ≤ 0 by grind)] at h; grind
  have la := limits a ha
  have lb := limits b hb
  have sum : (a+b).abs + (a-b).abs ≤ 2*m := by
    by_cases hp : 0 ≤ a+b
    all_goals first | rw [Rat.abs_of_nonneg hp] | rw [Rat.abs_of_nonpos (show a+b ≤ 0 by grind)]
    all_goals by_cases hm : 0 ≤ a-b
    all_goals first
      | rw [Rat.abs_of_nonneg hm]; grind
      | rw [Rat.abs_of_nonpos (show a-b ≤ 0 by grind)]; grind
  have c : 0 ≤ (u-f).abs := Rat.abs_nonneg
  have bound : 2+(u-f).abs ≤ 3 := by
    by_cases h : 0 ≤ u-f
    · rw [Rat.abs_of_nonneg h]; grind
    · rw [Rat.abs_of_nonpos (show u-f ≤ 0 by grind)]; grind
  refine ⟨?_, Rat.mul_le_mul_of_nonneg_right bound (by grind)⟩
  have l := weighted f u a b hf hu hs
  have t := Rat.mul_le_mul_of_nonneg_left sum (show 0 ≤ 2+(u-f).abs by grind)
  have w := Rat.mul_le_mul_of_nonneg_right (show 2-f-u ≤ 2+(u-f).abs by grind)
    (Rat.abs_nonneg (x := a-b))
  grind

/-- Two probability vectors giving ratios arbitrarily close to three. -/
theorem sharpFamily (d : Rat) (hd : 0 < d) (hs : 2*d ≤ 1) :
    swap (1-2*d) 0 d d = (3-2*d)*d := by
  rw [equal _ _ _ (by grind) (by decide) (by grind),
      Rat.abs_of_nonpos (show 0-(1-2*d) ≤ 0 by grind), Rat.abs_of_nonneg (show 0 ≤ d by grind)]
  grind

theorem swap45 :
    (16:Rat)/18 - 20/20 = -(1/9) ∧ (1:Rat)/18 - 0/20 = 1/18 ∧
    swap 1 0 (-(1/9)) (1/18) = 1/9 := by
  decide +kernel

theorem swap117 :
    (16:Rat)/18 - 132/156 = 5/117 ∧ (1:Rat)/18 - 2/156 = 5/117 ∧
    (2:Rat)/18 * (24/156) = 48/2808 ∧ (1:Rat)/18 * (2/156) = 1/1404 ∧
    swap (132/156) (2/156) (5/117) (5/117) = 85/702 ∧
    (85:Rat)/702 = (17/6) * (5/117) := by
  decide +kernel

#print axioms marginals
#print axioms differences
#print axioms weighted
#print axioms equal
#print axioms opposite
#print axioms maximumBound
#print axioms sharpFamily
#print axioms swap45
#print axioms swap117

/-! An arbitrary chain of nested tests. Each entry gives the two
probabilities for one depth and a bound on their absolute difference.
If each cumulative difference has absolute value at most δ, valid
caps are δ at either end and 2δ at interior depths. For r tests their
sum is 2rδ, so that h in envelope is 1-rδ. -/
namespace Envelope

structure Entry where
  p : Rat
  q : Rat
  cap : Rat

def total (xs : List Entry) (f : Entry → Rat) := (xs.map f).sum
def common (x : Entry) := min x.p x.q
def gap (x : Entry) := (x.p - x.q).abs
def loss (x : Entry) := x.cap - gap x
def valid (δ : Rat) (x : Entry) := 0 ≤ x.p ∧ 0 ≤ x.q ∧ δ ≤ x.cap ∧ gap x ≤ x.cap
def pair (x y : Entry) := min (x.p * y.q) (x.q * y.p)

-- Sum min(p_i q_j, q_i p_j) over ordered pairs i,j. The two
-- off-diagonal contributions for i,j and j,i coincide.
def overlap : List Entry → Rat
  | [] => 0
  | x :: xs => x.p * x.q + 2 * total xs (pair x) + overlap xs

private theorem next (x : Entry) (xs : List Entry) (f : Entry → Rat) :
    total (x :: xs) f = f x + total xs f := by simp [total]

private theorem bounds (x : Entry) (δ : Rat) (hx : valid δ x) :
    0 ≤ common x ∧ common x ≤ x.p ∧ common x ≤ x.q ∧ 0 ≤ loss x := by
  unfold valid at hx
  unfold common loss
  rw [Rat.min_def]
  split <;> grind

private theorem identities (x : Entry) :
    2 * common x + gap x = x.p + x.q ∧
    common x * common x + common x * gap x = x.p * x.q := by
  unfold common gap
  rw [Rat.min_def]
  split
  · rw [Rat.abs_of_nonpos (show x.p - x.q ≤ 0 by grind)]
    grind
  · rw [Rat.abs_of_nonneg (show 0 ≤ x.p - x.q by grind)]
    grind

private theorem accounting (xs : List Entry) :
    total xs loss = total xs Entry.cap - total xs Entry.p - total xs Entry.q + 2 * total xs common := by
  induction xs with
  | nil => simp [total]; grind
  | cons x xs ih =>
    simp only [next]
    have := (identities x).1
    unfold loss at *
    grind

private theorem available (xs : List Entry) (δ : Rat)
    (ok : ∀ x ∈ xs, valid δ x) :
    0 ≤ total xs loss ∧ ∀ x ∈ xs, loss x ≤ total xs loss := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    obtain ⟨hl, hr⟩ := ih (fun y hy => ok y (by simp [hy]))
    have h := (bounds x δ (ok x (by simp))).2.2.2
    rw [next]
    refine ⟨by grind, ?_⟩
    intro y hy
    rcases List.mem_cons.mp hy with rfl | hy
    · grind
    · have := hr y hy
      grind

private theorem row (x : Entry) (xs : List Entry) (δ : Rat)
    (hx : valid δ x) (ok : ∀ y ∈ xs, valid δ y) :
    common x * total xs common ≤ total xs (pair x) := by
  induction xs with
  | nil => simp [total]
  | cons y ys ih =>
    have h := ih (fun z hz => ok z (by simp [hz]))
    obtain ⟨x₀, xp, xq, _⟩ := bounds x δ hx
    have hy := ok y (by simp)
    obtain ⟨_, yp, yq, _⟩ := bounds y δ hy
    have l := Rat.mul_le_mul_of_nonneg_left yp x₀
    have r := Rat.mul_le_mul_of_nonneg_left yq x₀
    have m := Rat.mul_le_mul_of_nonneg_right xp hy.2.1
    have n := Rat.mul_le_mul_of_nonneg_right xq hy.1
    rw [next, next]
    have b : common x * common y ≤ pair x y := by
      unfold pair
      rw [Rat.min_def]
      split <;> grind
    grind

private theorem lower (xs : List Entry) (δ c : Rat)
    (ok : ∀ x ∈ xs, valid δ x) (g : ∀ x ∈ xs, c ≤ gap x) :
    total xs common * total xs common + total xs common * c ≤ overlap xs := by
  induction xs with
  | nil => simp [total, overlap]; grind
  | cons x xs ih =>
    have hx := ok x (by simp)
    have h := ih (fun y hy => ok y (by simp [hy])) (fun y hy => g y (by simp [hy]))
    have r := row x xs δ hx (fun y hy => ok y (by simp [hy]))
    have d := (identities x).2
    have e := Rat.mul_le_mul_of_nonneg_left (g x (by simp)) (bounds x δ hx).1
    rw [next, overlap]
    grind

/-- The probability vectors are normalized. The smallest cap is at least
δ, while their sum of caps is 2(1-h). The swap distance is one minus
the overlap and is at most 1 - (1-rδ)(1-(r-1)δ) for the nested caps. -/
theorem envelope (xs : List Entry) (δ h : Rat) (hd : 0 ≤ δ) (hh : 0 ≤ h)
    (ok : ∀ x ∈ xs, valid δ x)
    (p : total xs Entry.p = 1) (q : total xs Entry.q = 1)
    (cap : total xs Entry.cap = 2-2*h) :
    1 - overlap xs ≤ 1 - h*(h+δ) := by
  have eq := accounting xs
  obtain ⟨hl, hi⟩ := available xs δ ok
  let y := total xs common - h
  have y0 : 0 ≤ y := by unfold y; grind
  have lossEq : total xs loss = 2*y := by unfold y; grind
  by_cases small : 2*y ≤ δ
  · have g (x : Entry) (hx : x ∈ xs) : δ-2*y ≤ gap x := by
      have l := hi x hx
      have c := (ok x hx).2.2.1
      rw [lossEq] at l
      unfold loss at l
      grind
    have low := lower xs δ (δ-2*y) ok g
    have add := Rat.mul_nonneg y0 (show 0 ≤ δ-y by grind)
    unfold y at *
    grind
  · have low := lower xs δ 0 ok (fun x _ => Rat.abs_nonneg)
    have mult := Rat.mul_le_mul_of_nonneg_left (show δ ≤ 2*y by grind) hh
    have sq := Rat.mul_nonneg y0 y0
    unfold y at *
    grind

/-- Read the outcomes in increasing order of depth. At a cut the
incoming signed cumulative gap is s with radius b. The next cut must
satisfy the bound δ and the last cumulative gap must vanish. -/
def chain (δ b s : Rat) (x : Entry) : List Entry → Prop
  | [] => 0 ≤ x.p ∧ 0 ≤ x.q ∧ x.cap = b ∧ s + x.p - x.q = 0
  | y :: ys => 0 ≤ x.p ∧ 0 ≤ x.q ∧ x.cap = b + δ ∧
      -δ ≤ s + x.p - x.q ∧ s + x.p - x.q ≤ δ ∧
      chain δ δ (s + x.p - x.q) y ys

private theorem absBound (x m : Rat) (lo : -m ≤ x) (hi : x ≤ m) : x.abs ≤ m := by
  by_cases h : 0 ≤ x
  · rw [Rat.abs_of_nonneg h]; exact hi
  · rw [Rat.abs_of_nonpos (by grind)]; grind

private theorem cutCaps (xs : List Entry) (x : Entry) (δ b s : Rat)
    (lo : -b ≤ s) (hi : s ≤ b) (last : xs = [] → b = δ)
    (c : chain δ b s x xs) :
    (∀ y ∈ x :: xs, valid δ y) ∧
      total (x :: xs) Entry.cap = b + 2 * (xs.length : Rat) * δ := by
  induction xs generalizing x b s with
  | nil =>
    obtain ⟨hp, hq, hc, he⟩ := c
    have := last rfl
    simp only [List.mem_singleton, forall_eq]
    constructor
    · exact ⟨hp, hq, by grind, absBound _ _ (by grind) (by grind)⟩
    · simp [total, hc]
  | cons y ys ih =>
    obtain ⟨hp, hq, hc, hl, hr, tail⟩ := c
    obtain ⟨ok, cost⟩ := ih y δ (s + x.p - x.q) hl hr (fun _ => rfl) tail
    constructor
    · intro z hz
      rcases List.mem_cons.mp hz with rfl | hz
      · exact ⟨hp, hq, by grind, absBound _ _ (by grind) (by grind)⟩
      · exact ok z hz
    · rw [next, cost, List.length_cons]
      grind

/-- Sharp upper bound under the actual cumulative restrictions.
The number of cuts is r = 1 + length xs. -/
theorem nested (x y : Entry) (xs : List Entry) (δ r : Rat)
    (len : r = ((y :: xs).length : Rat)) (hd : 0 ≤ δ) (small : r*δ ≤ 1)
    (p : total (x :: y :: xs) Entry.p = 1) (q : total (x :: y :: xs) Entry.q = 1)
    (c : chain δ 0 0 x (y :: xs)) :
    1 - overlap (x :: y :: xs) ≤ 1 - (1-r*δ)*(1-(r-1)*δ) := by
  obtain ⟨ok, cost⟩ := cutCaps (y :: xs) x δ 0 0 (by grind) (by grind)
    (by simp) c
  have bound := envelope (x :: y :: xs) δ (1-r*δ) hd (by grind) ok p q (by grind)
  grind

#print axioms nested

/-- A depth seen by at most one law. -/
def exclusive (x : Entry) := 0 ≤ x.p ∧ 0 ≤ x.q ∧ (x.p = 0 ∨ x.q = 0)

private theorem crossZero (x : Entry) (xs : List Entry)
    (hp : 0 ≤ x.p) (hq : 0 ≤ x.q) (ok : ∀ y ∈ xs, exclusive y) :
    total xs (pair x) = 0 := by
  induction xs with
  | nil => simp [total]
  | cons y ys ih =>
    rw [next, ih (fun z hz => ok z (by simp [hz]))]
    obtain ⟨a, b, e⟩ := ok y (by simp)
    have m := Rat.mul_nonneg hp b
    have n := Rat.mul_nonneg hq a
    unfold pair
    rw [Rat.min_def]
    split <;> grind

private theorem disjoint (xs : List Entry) (ok : ∀ x ∈ xs, exclusive x) :
    overlap xs = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    have tail : ∀ y ∈ xs, exclusive y := fun y hy => ok y (by simp [hy])
    obtain ⟨p, q, e⟩ := ok x (by simp)
    rw [overlap, ih tail, crossZero x xs p q tail]
    grind

-- Starting at cumulative gap ±δ, alternate signs until the final
-- outcome takes the gap to zero. There are n+1 remaining outcomes.
private theorem alternate (n : Nat) (δ s : Rat) (hd : 0 ≤ δ) (sign : s = δ ∨ s = -δ) :
    ∃ (y : Entry) (ys : List Entry), ys.length = n ∧ chain δ δ s y ys ∧
        2*total (y :: ys) Entry.p = (2*(n:Rat)+1)*δ - s ∧
        2*total (y :: ys) Entry.q = (2*(n:Rat)+1)*δ + s ∧
        ∀ x ∈ y :: ys, exclusive x := by
  induction n generalizing s with
  | zero =>
    rcases sign with rfl | rfl
    · refine ⟨⟨0, s, s⟩, [], ?_⟩
      simp [chain, total, exclusive] <;> grind
    · refine ⟨⟨δ, 0, δ⟩, [], ?_⟩
      simp [chain, total, exclusive] <;> grind
  | succ n ih =>
    obtain ⟨z, zs, len, c, p, q, ok⟩ := ih (-s) (by grind)
    refine ⟨⟨δ-s, δ+s, δ+δ⟩, z :: zs, by simp [len], ?_, ?_, ?_, ?_⟩
    · rw [chain]
      simp only
      rw [show s + (δ-s) - (δ+s) = -s by grind]
      grind
    · rw [next]
      simp only
      grind
    · rw [next]
      simp only
      grind
    · intro x hx
      rcases List.mem_cons.mp hx with rfl | hx
      · simp [exclusive]; grind
      · exact ok x hx

/-- Every rational δ in the range of the bound is attained, for any
positive number of cuts r = n+1. The first cut already has gap δ.
No assertion is made about realization by arithmetic columns. -/
theorem sharp (n : Nat) (δ r : Rat) (len : r = (n:Rat) + 1)
    (hd : 0 ≤ δ) (small : r*δ ≤ 1) :
    ∃ (x y : Entry) (ys : List Entry), ys.length = n ∧ x.p - x.q = δ ∧
        total (x :: y :: ys) Entry.p = 1 ∧ total (x :: y :: ys) Entry.q = 1 ∧
        chain δ 0 0 x (y :: ys) ∧
        1 - overlap (x :: y :: ys) = 1 - (1-r*δ)*(1-(r-1)*δ) := by
  obtain ⟨y, ys, size, c, p, q, ok⟩ := alternate n δ δ hd (Or.inl rfl)
  let x : Entry := ⟨1-(r-1)*δ, 1-r*δ, δ⟩
  have hp : 0 ≤ x.p := by simp [x]; grind
  have hq : 0 ≤ x.q := by simp [x]; grind
  have diff : x.p - x.q = δ := by simp [x]; grind
  refine ⟨x, y, ys, size, diff, ?_, ?_, ?_, ?_⟩
  · rw [next]
    simp only [x]
    grind
  · rw [next]
    simp only [x]
    grind
  · rw [chain, show 0 + x.p - x.q = δ by grind]
    exact ⟨hp, hq, by simp [x]; grind, by grind, by grind, c⟩
  · rw [overlap, disjoint _ ok, crossZero x _ hp hq ok]
    simp only [x]
    grind

#print axioms sharp

#print axioms envelope

end Envelope

#print axioms atThree
#print axioms atFive
#print axioms atThirteen
#print axioms physical
#print axioms joint

end Primorial.Edition.ForestDigits
