import Std

/-! Arithmetic and order checks for Chapter 26, Sections VI and VII. -/
namespace Primorial.LayerOptimum

theorem costSplit (m γ h H t : Rat) :
    (m-t-H)-γ = (m-γ-h)-(t+(H-h)) := by grind

theorem costSign (F γ E T B : Rat)
    (h : F-γ = E-(T+B)) :
    F < γ ↔ E < T+B := by grind

theorem productCap (n : Nat) :
    let s := List.range' 2 n
    (s.map (fun k => k*k)).prod * (n+2) =
      2*(n+1)*(s.map (fun k => (k-1)*(k+1))).prod := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [List.range'_concat]
    simp only [List.map_append, List.map_singleton,
      List.prod_append, List.prod_singleton, Nat.one_mul]
    grind

theorem sortingGain (x y b d : Rat) (h : x < y)
    (k : d < b) : d-y < b-x := by grind

theorem tangentWinner (s t T U f h m : Rat)
    (ho : T+f ≤ U+h) (ht : h < f+m*(t-s)) :
    T+m*s < U+m*t := by grind

theorem lastBought (T g w s m : Rat)
    (h : T+m*s < T+g+m*(s-w)) : m*w < g := by grind

theorem firstOmitted (T g w s m : Rat)
    (h : T+m*s < T-g+m*(s+w)) : g < m*w := by grind

theorem digitCeiling (u g w D : Rat)
    (hu : 0 < u) (hD : 0 < D)
    (hg : g*u < 1) (h : w < D*g) : u*w < D := by
  have := Rat.mul_lt_mul_of_pos_left h hu
  have := Rat.mul_lt_mul_of_pos_left hg hD
  grind

theorem unbrokenTie (r t m : Rat)
    (a b : Prop) (h : a ↔ m < r) (k : b ↔ m < t)
    (e : r = t) : a ↔ b := by grind

theorem minimumBox (l x u : Nat → Rat)
    (h : ∀ i, l i ≤ x i ∧ x i ≤ u i) (i j k : Nat)
    (a : ∀ r, l i ≤ l r) (b : ∀ r, x j ≤ x r) :
    l i ≤ x j ∧ x j ≤ u k :=
  ⟨Rat.le_trans (a j) (h j).1, Rat.le_trans (b k) (h k).2⟩

theorem separateBoxes (x y a b : Rat)
    (h : x ≤ a) (k : b ≤ y) (gap : a < b) :
    0 < b-a ∧ b-a ≤ y-x := by grind

theorem profileSizes :
    let p := 2*3*5*7*11*13*17*19*23*29
    let n := p*2^5*3^2*5
    30030*24 = 720720 ∧ n = 9316358251200 ∧
    7*n = 65214507758400 := by decide +kernel

theorem crossedPrices (x y g a b : Rat)
    (hx : 985878 ≤ x) (hy : y ≤ 908680)
    (hg : 909578 ≤ g ∧ g ≤ 909579)
    (ha : a ≤ 158212247103) (hb : 158927239283 ≤ b) :
    y < g ∧ g < x ∧ 714992180 ≤ b-a := by grind

theorem baselineOrder (x y f g : Rat) (h : f < g)
    (a : x ≤ y+f) (b : y+g ≤ x) : False := by grind

theorem nestingThreshold (r m n : Rat)
    (h : m < n) (k : n < r) : m < r := by grind

theorem latticeExchange (x y a b h k u v : Rat)
    (e : x+y = a+b) (g : u+v < h+k) :
    x-h+(y-k) < a-u+(b-v) := by grind

theorem restrictedRecord (x y h k : Rat)
    (a : x-h ≤ y-k) (b : h < k) : x < y := by grind

theorem linearRecord (x y s t m : Rat)
    (a : x-m*s ≤ y-m*t) (b : s < t) (h : 0 < m) :
    x < y := by
  have := Rat.mul_lt_mul_of_pos_left b h
  grind

theorem tailSplit (u : Rat) (h : 2 ≤ u) :
    u^2 ≤ (u+2)*(u-1) := by grind

theorem partialTail (F w : Nat → Rat) (n : Nat) :
    ((List.range n).map (fun i =>
      (F (i+1)-F i)*w (i+1))).sum = F n*w n-F 0*w 0+
      ((List.range n).map (fun i => F i*(w i-w (i+1)))).sum := by
  induction n with
  | zero => simp; grind
  | succ n ih =>
    simp only [List.range_succ, List.map_append,
      List.map_singleton, List.sum_append, List.sum_singleton]
    grind

theorem chargeBounds (T B e : Rat) (h : T+B ≤ e)
    (ht : 0 ≤ T) (hb : 0 ≤ B) :
    0 ≤ T ∧ T ≤ e ∧ 0 ≤ B ∧ B ≤ e := by grind

theorem sizeInverse (x y b : Rat) (h : 0 < y)
    (hb : b = x/y) : (b-1)*y = x-y := by
  have := Rat.div_mul_cancel (a := x) (Rat.ne_of_gt h)
  grind

theorem trialRanges (q p : Nat) (hq : 2 ≤ q)
    (h : q^3 ≤ p) : q^2 ≤ 2*p := by
  have := Nat.pow_le_pow_right (show 0 < q by omega)
    (show 2 ≤ 3 by decide)
  omega

theorem trialBudget (L θ w : Rat) (s : List Rat)
    (h : ∀ a ∈ s, a ≤ w) (e : L = θ+s.sum) :
    L ≤ θ+s.length*w := by
  subst L
  suffices s.sum ≤ (s.length:Rat)*w by grind
  induction s with
  | nil => simp
  | cons a s ih =>
    have := ih (fun b hb => h b (by simp [hb]))
    have := h a (by simp)
    simp only [List.sum_cons, List.length_cons]
    grind

theorem excludeBounded (K T M u : Rat)
    (ht : 1 ≤ T*u) (hk : M*u < K)
    (hp : 0 < K) (hu : 0 < u) : M < K*T := by
  have := Rat.mul_le_mul_of_nonneg_left ht (show 0 ≤ K by grind)
  apply (Rat.mul_lt_mul_right hu).mp
  grind

theorem lowerCutoff (x y L μ C : Rat)
    (h : y*L ≤ C*x*μ) (a : μ ≤ L) (b : 0 < L)
    (k : 0 ≤ C*x) : y ≤ C*x := by
  have := Rat.mul_le_mul_of_nonneg_left a k
  apply Classical.byContradiction
  intro hn
  have := Rat.mul_lt_mul_of_pos_right (show C*x < y by grind) b
  grind

theorem squareGap (t r : Rat) (ht : 0 < t) :
    t*(t+r^2/t-2*r) = (t-r)^2 := by
  have := Rat.div_mul_cancel (a := r^2) (Rat.ne_of_gt ht)
  grind

theorem costGap (T B t r u v e : Rat)
    (h : 0 < t) (a : t*T ≥ r^2+t*u)
    (b : B+e ≥ t+v) :
    (t-r)^2 + t*(u+v) ≤ t*(T+B-2*r+e) := by
  have := Rat.mul_le_mul_of_nonneg_left b (show 0 ≤ t by grind)
  grind

theorem stability (t r M e : Rat)
    (a : (t-r)^2 ≤ t*e) (ht : t ≤ M) (he : 0 ≤ e) :
    (t-r)^2 ≤ M*e :=
  Rat.le_trans a (Rat.mul_le_mul_of_nonneg_right ht he)

theorem splitBalance (T B r e : Rat)
    (a : T+B ≤ 2*r+e) (b : r-e ≤ T) (d : r-e ≤ B) :
    T ≤ r+2*e ∧ B ≤ r+2*e := by grind

theorem trainCeiling (q j : Nat) (hq : 2 ≤ q) :
    let S := ((List.range (j+1)).map (fun i => q^(i+1))).sum
    q^(j+1) ≤ S ∧ S+1 ≤ 2*q^(j+1) := by
  induction j with
  | zero => simp; omega
  | succ j ih =>
    rw [List.range_succ]
    simp only [List.map_append, List.map_singleton,
      List.sum_append, List.sum_singleton]
    have := Nat.mul_le_mul_right (q^(j+1)) hq
    rw [Nat.pow_succ q (j+1)]
    grind

theorem omittedPower (u g w D : Rat)
    (hu : 0 < u) (hd : 0 < D)
    (a : 1 < 2*u*g) (b : D*g ≤ w) :
    D < 2*u*w := by
  have := Rat.mul_lt_mul_of_pos_left a hd
  have := Rat.mul_le_mul_of_nonneg_left b (show 0 ≤ 2*u by grind)
  grind

theorem radiusScale (t μ L a : Rat)
    (h : t^2*μ = L) (k : 2*μ = L+2*a) :
    t^2*(L+2*a) = 2*L := by grind

theorem tailSeries (u v w r z b : Rat)
    (h : u = b-v) (k : v = b*z-2*w)
    (l : w = b*z^2-3*r) :
    u = b*(1-z+2*z^2)-6*r := by grind

theorem radiusExpansion (a u v : Rat)
    (h : 2*u+a = 0)
    (k : 2*v+u^2+2*u*a+2*u = 0) :
    2*u = -a ∧ 8*v = 3*a^2+4*a := by grind

theorem totalExpansion (a u v : Rat)
    (h : 2*u = -a) (k : 8*v = 3*a^2+4*a) :
    2*u-2 = -(2+a) ∧
    4*(2*v-2*u+2*a+8) = 32+16*a+3*a^2 := by grind

theorem digitMinimum (g w : Rat) (buy : Bool) :
    min g w ≤ (if buy then w else g) := by
  simp only [Rat.min_def]
  grind

theorem sumMinimum (s : List (Rat × Rat))
    (buy : Rat × Rat → Bool) :
    (s.map (fun d => min d.1 d.2)).sum ≤
    (s.map (fun d => if buy d then d.2 else d.1)).sum := by
  induction s with
  | nil => simp
  | cons d s ih =>
    simp only [List.map_cons, List.sum_cons]
    grind

theorem residualBox (s C t a b : Rat)
    (h : C ≤ s-a) (k : s ≤ C+b) :
    a ≤ s-C ∧ s-C ≤ b ∧
    s-t-b ≤ C-t ∧ C-t ≤ s-t-a := by grind

theorem oddSeparation (a b : Nat)
    (h : 2*a+1 < 2*b+1+2) (k : 2*b+1 < 2*a+1+2) :
    2*a+1 = 2*b+1 := by omega

theorem sevenSixths (s g : Rat) (h : 6 ≤ s)
    (hg : 0 < g) (k : s*g < 1) :
    6*(s+1)*g < 7 := by
  have := Rat.mul_le_mul_of_nonneg_right h (show 0 ≤ g by grind)
  grind

end Primorial.LayerOptimum
#print axioms Primorial.LayerOptimum.costSplit
#print axioms Primorial.LayerOptimum.costSign
#print axioms Primorial.LayerOptimum.productCap
#print axioms Primorial.LayerOptimum.sortingGain
#print axioms Primorial.LayerOptimum.tangentWinner
#print axioms Primorial.LayerOptimum.lastBought
#print axioms Primorial.LayerOptimum.firstOmitted
#print axioms Primorial.LayerOptimum.digitCeiling
#print axioms Primorial.LayerOptimum.unbrokenTie
#print axioms Primorial.LayerOptimum.minimumBox
#print axioms Primorial.LayerOptimum.separateBoxes
#print axioms Primorial.LayerOptimum.profileSizes
#print axioms Primorial.LayerOptimum.crossedPrices
#print axioms Primorial.LayerOptimum.baselineOrder
#print axioms Primorial.LayerOptimum.nestingThreshold
#print axioms Primorial.LayerOptimum.latticeExchange
#print axioms Primorial.LayerOptimum.restrictedRecord
#print axioms Primorial.LayerOptimum.linearRecord
#print axioms Primorial.LayerOptimum.tailSplit
#print axioms Primorial.LayerOptimum.partialTail
#print axioms Primorial.LayerOptimum.chargeBounds
#print axioms Primorial.LayerOptimum.sizeInverse
#print axioms Primorial.LayerOptimum.trialRanges
#print axioms Primorial.LayerOptimum.trialBudget
#print axioms Primorial.LayerOptimum.excludeBounded
#print axioms Primorial.LayerOptimum.lowerCutoff
#print axioms Primorial.LayerOptimum.squareGap
#print axioms Primorial.LayerOptimum.costGap
#print axioms Primorial.LayerOptimum.stability
#print axioms Primorial.LayerOptimum.splitBalance
#print axioms Primorial.LayerOptimum.trainCeiling
#print axioms Primorial.LayerOptimum.omittedPower
#print axioms Primorial.LayerOptimum.radiusScale
#print axioms Primorial.LayerOptimum.tailSeries
#print axioms Primorial.LayerOptimum.radiusExpansion
#print axioms Primorial.LayerOptimum.totalExpansion
#print axioms Primorial.LayerOptimum.digitMinimum
#print axioms Primorial.LayerOptimum.sumMinimum
#print axioms Primorial.LayerOptimum.residualBox
#print axioms Primorial.LayerOptimum.oddSeparation
#print axioms Primorial.LayerOptimum.sevenSixths
