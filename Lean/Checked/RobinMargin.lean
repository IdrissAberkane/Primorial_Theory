import Std

/-! Arithmetic and order checks for Chapter 26, Sections VIII and IX. -/
namespace Primorial.RobinMargin

theorem cutoffCap :
    let P := 2*3*5*7*11
    let V := 1*2*4*6*10
    16*P = 77*V ∧ 1000*P < 4813*V := by decide

theorem sortedCounts :
    ((List.range 22).filter (fun j =>
      10080 ≤ 2^j && 2^j < 3000000)) = List.range' 14 8 ∧
    8+53+92+78+41 = 272 := by decide +kernel

theorem exactSlack (F γ E T B C : Rat)
    (h : F-γ = E-(T+B)) (k : C ≤ T+B) :
    γ-F = C-E+(T+B-C) ∧ C-E ≤ γ-F := by grind

theorem attainedMinimum {α : Type} (u : α → Rat)
    (x : α) (E : Rat) (h : ∀ i, u x ≤ u i) :
    (∀ i, E < u i) ↔ 0 < u x-E := by
  constructor
  · intro k
    have := k x
    grind
  · intro k i
    have := h i
    grind

theorem radiusCap (p s : Rat) (hp : 13 ≤ p)
    (h : 32*s^3 ≤ 243*p^5) : s < p^2 := by
  have pos : 0 < p := by grind
  have := Rat.mul_lt_mul_of_pos_right
    (show 243 < 32*p by grind) (Rat.pow_pos (n := 5) pos)
  apply Classical.byContradiction
  intro hn
  have he : p^2 ≤ s := by grind
  have hs : 0 ≤ s := Rat.le_trans (Rat.pow_nonneg (by grind)) he
  have a := Rat.mul_le_mul_of_nonneg_right he
    (Rat.pow_nonneg (n := 2) hs)
  have b := Rat.mul_le_mul_of_nonneg_right he
    (Rat.mul_nonneg (Rat.pow_nonneg (a := p) (n := 2) (by grind)) hs)
  have c := Rat.mul_le_mul_of_nonneg_right he
    (Rat.pow_nonneg (a := p) (n := 4) (by grind))
  grind

theorem missingDigit (m s u v f : Rat) (hm : 0 < m)
    (hv : 0 < v) (hq : 2*u ≤ v)
    (hf : f < 2*m*u) (hd : s*v ≤ f) : s < m := by
  have := Rat.mul_le_mul_of_nonneg_left hq (show 0 ≤ m by grind)
  apply (Rat.mul_lt_mul_right hv).mp
  grind

theorem movingDefect (t u T U : Rat) :
    (t-u)-(T-U) = (t-T)-(u-U) := by grind

theorem squareSurvivors :
    (List.range' 8 42).filter (fun n => Nat.gcd n 210 == 1) =
    [11,13,17,19,23,29,31,37,41,43,47] := by decide +kernel

theorem endpointSign (D w : Nat → Rat) (n : Nat) :
    ((List.range n).map (fun i =>
      (D (i+1)-D i)*w (i+1))).sum + D 0*w 0 =
      D n*w n-((List.range n).map (fun i =>
        D i*(w (i+1)-w i))).sum := by
  induction n with
  | zero => simp; grind
  | succ n ih =>
    simp only [List.range_succ, List.map_append,
      List.map_singleton, List.sum_append, List.sum_singleton]
    grind

theorem tailCorrection (A h H U γ I d b : Rat)
    (k : γ = A-h+U+H-d-I) :
    A+U-γ-b = I+(d-b+h)-H := by grind

theorem activeEnvelope {α : Type} (v j : α → Rat) (x : α)
    (I : Rat) (h : ∀ i, 0 ≤ I+j i-v i)
    (k : I+j x-v x = 0) :
    v x-j x = I ∧ ∀ i, v i-j i ≤ v x-j x := by
  refine ⟨by grind, ?_⟩
  intro i
  have := h i
  grind

theorem inverseEnvelope (I j : Rat → Rat) (p v : Rat)
    (h : ∀ y, 0 ≤ I y+j y-v) (k : I p+j p = v) :
    ∀ y, I p+j p ≤ I y+j y := by
  intro y
  have := h y
  grind

theorem comparisonSandwich (E H I J T U : Rat)
    (a : E+H = I+J) (b : 0 ≤ J)
    (c : T-E-H = U) (d : 0 ≤ U) :
    I ≤ E+H ∧ E+H ≤ T := by grind

theorem scaleTransfer (K L M x y e : Rat) (k : 0 < K)
    (a : x ≤ y+e) (b : L*y ≤ M) :
    K*x ≤ M+(K-L)*y+K*e := by
  have := Rat.mul_le_mul_of_nonneg_left a (show 0 ≤ K by grind)
  grind

theorem primeSteps (s : List (Rat × Rat)) (b : Rat) :
    (s.map (fun v => v.1*(v.2-b))).sum =
    (s.map (fun v => v.1*v.2)).sum-(s.map Prod.fst).sum*b := by
  induction s with
  | nil => simp; grind
  | cons a s ih =>
    simp only [List.map_cons, List.sum_cons]
    grind

theorem squareMesh (k : Nat) (h : 1 ≤ k) :
    (k+1)^2-k^2 ≤ 3*k := by
  have e : (k+1)^2 = k^2+2*k+1 := by grind
  omega

theorem delayBound (k q : Nat) (a : k^2 < q)
    (b : q ≤ (k+1)^2) :
    (k+1)^2-q ≤ 2*k ∧ q+((k+1)^2-q) = (k+1)^2 := by
  have e : (k+1)^2 = k^2+2*k+1 := by grind
  omega

theorem countOnlySlack (x y β e : Rat)
    (h : x ≤ y) (k : y-x ≤ 4+e) (a : x ≤ 2+β+e) :
    y ≤ 6+β+2*e ∧ y-(4+e) ≤ x ∧ x ≤ y := by grind

theorem midpointBias :
    let f := fun a : Rat => 4*(a-1/2)
    f 0 = -2 ∧ f (1/2) = 0 ∧ f 1 = 2 := by decide +kernel

theorem primorialTransfer (u v x y s t : Rat)
    (h : u ≤ v) (k : y ≤ x) (hs : 0 < s) (ht : 0 < t) :
    (u-x)*s ≤ ((v-y)*t)*(s/t) := by
  have := Rat.mul_le_mul_of_nonneg_right
    (show u-x ≤ v-y by grind) (show 0 ≤ s by grind)
  have := Rat.div_mul_cancel (a := s) (Rat.ne_of_gt ht)
  grind

theorem bothSigns (x y b M K : Rat) (k : 0 < K)
    (h : M < K*b) (u : b ≤ x) (v : y ≤ -b) :
    K*(-x) < -M ∧ M < K*(-y) := by
  have := Rat.mul_le_mul_of_nonneg_left u (show 0 ≤ K by grind)
  have := Rat.mul_le_mul_of_nonneg_left v (show 0 ≤ K by grind)
  grind

theorem scaledMargin (C E K a b e : Rat)
    (h : a-e ≤ K*C) (k : K*C ≤ a+e) :
    (K*E ≤ b+e → a-b-2*e ≤ K*(C-E)) ∧
    (b-e ≤ K*E → K*(C-E) ≤ a-b+2*e) := by grind

theorem sharpBounds (s b : Rat)
    (hs : 1414213562 < 10^9*s ∧ 10^9*s < 1414213563)
    (hb : 46191417 < 10^9*b ∧ 10^9*b < 46191418) :
    782235706 < 10^9*(2*s-2-b) ∧
    10^9*(2*s-2-b) < 782235709 := by grind

theorem boundedBelow (A E : Nat → Rat) (M : Rat)
    (h : ∀ i, 0 ≤ A i ∧ A i ≤ M) :
    (∃ b, ∀ i, b ≤ A i-E i) ↔ (∃ c, ∀ i, E i ≤ c) := by
  constructor
  · rintro ⟨b,hb⟩
    refine ⟨M-b, fun i => ?_⟩
    have := (h i).2
    have := hb i
    grind
  · rintro ⟨c,hc⟩
    refine ⟨-c, fun i => ?_⟩
    have := (h i).1
    have := hc i
    grind

theorem peakContradiction (x y : Nat → Rat) (e : Rat)
    (h : ∀ M N, ∃ i ≥ N, M < x i)
    (k : ∀ i, x i ≤ y i+e) :
    ∀ B N, ∃ i ≥ N, B < y i := by
  intro B N
  obtain ⟨i,hi,hx⟩ := h (B+e) N
  have := k i
  exact ⟨i,hi,by grind⟩

theorem finiteDoubling (T U F B K L : Rat) (h : T = F/K+U)
    (a : F ≤ B) (b : U ≤ 2*B/L)
    (k : 0 < K) (l : 2*K ≤ L) (c : 0 ≤ B) :
    T ≤ 2*B/K := by
  apply Classical.byContradiction
  intro hn
  have := (Rat.div_lt_iff k).mp (show 2*B/K < F/K+U by grind)
  have := Rat.div_mul_cancel (a := F) (Rat.ne_of_gt k)
  have hu : 0 < U := (Rat.mul_lt_mul_right k).mp (by grind)
  have := Rat.mul_le_mul_of_nonneg_left l (show 0 ≤ U by grind)
  have := Rat.mul_le_mul_of_nonneg_right b (show 0 ≤ L by grind)
  have p : 0 < L := by grind
  have := Rat.div_mul_cancel (a := 2*B) (Rat.ne_of_gt p)
  grind

theorem localCancellation (D S A B c d v R U : Rat)
    (a : A = d*(D+S)+U) (b : B = c*D+R) (h : v*c = d) :
    A-v*B = d*S+U-v*R := by
  subst A B d
  grind

theorem boundedRecurrence (C M : Rat) (h : 4*(C+1) ≤ M) :
    C+(3/4)*M+1 ≤ M := by grind

theorem successiveStep (E F K L r t u d : Rat)
    (a : L = r*K) (b : F = E+t-u)
    (h : 0 ≤ L*t ∧ L*t ≤ d) (k : 0 ≤ L*u ∧ L*u ≤ d) :
    -d ≤ L*F-r*(K*E) ∧ L*F-r*(K*E) ≤ d := by
  subst L F
  grind

theorem crossing (x y t r e d : Rat)
    (a : x ≤ t) (b : t ≤ y) (c : 1 ≤ r)
    (k : y = r*x+e) (h : (r-1)*t+e ≤ d) :
    t-d ≤ x ∧ y ≤ t+d := by
  have := Rat.mul_le_mul_of_nonneg_left a
    (show 0 ≤ r-1 by grind)
  grind

theorem oscillationError (A B a W u v : Rat)
    (h : -u ≤ A-a ∧ A-a ≤ u)
    (k : -v ≤ B-(2+W) ∧ B-(2+W) ≤ v) :
    -(u+v) ≤ (A-B)-(a-2-W) ∧
    (A-B)-(a-2-W) ≤ u+v := by grind

theorem pairedBound (s : List (Rat × Rat))
    (h : ∀ v ∈ s, -v.1 ≤ v.2 ∧ v.2 ≤ v.1) :
    let a := (s.map Prod.fst).sum
    let x := (s.map (fun v => 2*v.2)).sum
    (-2*a ≤ x ∧ x ≤ 2*a) := by
  induction s with
  | nil => simp
  | cons v s ih =>
    have := ih (fun w hw => h w (by simp [hw]))
    have := h v (by simp)
    simp only [List.map_cons, List.sum_cons]
    grind

theorem weightedShift (s : List (Rat × Rat)) (a : Rat) :
    (s.map (fun v => v.1*(a-v.2))).sum =
    a*(s.map Prod.fst).sum-(s.map (fun v => v.1*v.2)).sum := by
  induction s with
  | nil => simp; grind
  | cons v s ih =>
    simp only [List.map_cons, List.sum_cons]
    grind

theorem diagonalVariance (a : Nat → Rat) (n : Nat) :
    let r := List.range n
    (r.map (fun i => (r.map (fun j =>
      if i = j then 2*a i*a j else 0)).sum)).sum =
    2*(r.map (fun i => (a i)^2)).sum := by
  have row (m i : Nat) :
      ((List.range m).map (fun j =>
        if i = j then 2*a i*a j else 0)).sum =
        if i < m then 2*(a i)^2 else 0 := by
    induction m with
    | zero => simp
    | succ m ih =>
      simp only [List.range_succ, List.map_append,
        List.map_singleton, List.sum_append, List.sum_singleton]
      grind
  dsimp only
  rw [List.map_congr_left (g := fun i => 2*(a i)^2)
    (fun i hi => (row n i).trans (ite_eq_left (List.mem_range.mp hi)))]
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [List.range_succ, List.map_append,
      List.map_singleton, List.sum_append, List.sum_singleton]
    grind

theorem repeatedMinimum (G a b W e : Rat)
    (h : 2*(b-W) ≤ e) (k : 2*(G-(a-W)) ≤ e) :
    G ≤ a-b+e := by grind

theorem finiteTail (a b x y r : Rat)
    (h : 0 ≤ b ∧ b ≤ r) (k : -b ≤ y ∧ y ≤ b) :
    a-x ≤ (a+b)-(x+y) ∧ (a+b)-(x+y) ≤ a-x+2*r := by grind

end Primorial.RobinMargin
#print axioms Primorial.RobinMargin.cutoffCap
#print axioms Primorial.RobinMargin.sortedCounts
#print axioms Primorial.RobinMargin.exactSlack
#print axioms Primorial.RobinMargin.attainedMinimum
#print axioms Primorial.RobinMargin.radiusCap
#print axioms Primorial.RobinMargin.missingDigit
#print axioms Primorial.RobinMargin.movingDefect
#print axioms Primorial.RobinMargin.squareSurvivors
#print axioms Primorial.RobinMargin.endpointSign
#print axioms Primorial.RobinMargin.tailCorrection
#print axioms Primorial.RobinMargin.activeEnvelope
#print axioms Primorial.RobinMargin.inverseEnvelope
#print axioms Primorial.RobinMargin.comparisonSandwich
#print axioms Primorial.RobinMargin.scaleTransfer
#print axioms Primorial.RobinMargin.primeSteps
#print axioms Primorial.RobinMargin.squareMesh
#print axioms Primorial.RobinMargin.delayBound
#print axioms Primorial.RobinMargin.countOnlySlack
#print axioms Primorial.RobinMargin.midpointBias
#print axioms Primorial.RobinMargin.primorialTransfer
#print axioms Primorial.RobinMargin.bothSigns
#print axioms Primorial.RobinMargin.scaledMargin
#print axioms Primorial.RobinMargin.sharpBounds
#print axioms Primorial.RobinMargin.boundedBelow
#print axioms Primorial.RobinMargin.peakContradiction
#print axioms Primorial.RobinMargin.finiteDoubling
#print axioms Primorial.RobinMargin.localCancellation
#print axioms Primorial.RobinMargin.boundedRecurrence
#print axioms Primorial.RobinMargin.successiveStep
#print axioms Primorial.RobinMargin.crossing
#print axioms Primorial.RobinMargin.oscillationError
#print axioms Primorial.RobinMargin.pairedBound
#print axioms Primorial.RobinMargin.weightedShift
#print axioms Primorial.RobinMargin.diagonalVariance
#print axioms Primorial.RobinMargin.repeatedMinimum
#print axioms Primorial.RobinMargin.finiteTail
