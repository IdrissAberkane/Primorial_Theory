import Std

/-! Arithmetic and order checks for Chapter 27, Sections III through VI. -/
namespace Primorial.PrimeReadings

theorem twoSteps (V T q : Rat) (h : 3 ≤ q) :
    V-V*(1-1/q) = V/q ∧ T-T/q = (q-1)*(T/q) := by
  simp only [Rat.div_def]
  have := Rat.mul_inv_cancel q (by grind)
  grind

theorem tailSum (V : Nat → Rat) (n : Nat) :
    ((List.range n).map (fun i => V i-V (i+1))).sum = V 0-V n := by
  induction n with
  | zero => simp; grind
  | succ n ih =>
    simp only [List.range_succ, List.map_append,
      List.map_singleton, List.sum_append, List.sum_singleton]
    grind

theorem jointWheel :
    let read := fun (x : Nat) (zero : Bool) =>
      if (x%3 == 0) == zero then 1 else
      if (x%5 == 0) == zero then 2 else
      if (x%7 == 0) == zero then 3 else 4
    let rows := (List.range 105).map fun x => (read x true, read x false)
    [1,2,3,4].map (fun i => [1,2,3,4].map fun j => rows.count (i,j)) =
      [[0,28,6,1],[14,0,0,0],[8,0,0,0],[48,0,0,0]] := by decide +kernel

theorem oppositeFirst (z : Bool) :
    (z && !z) = false ∧ (z || !z) = true := by cases z <;> decide

theorem greedyStep (v V r : Rat) (h : 0 ≤ v) (k : v ≤ V)
    (a : 0 ≤ r) (b : r ≤ v+V) :
    let t := if v ≤ r then r-v else r
    0 ≤ t ∧ t ≤ V ∧ t ≤ r := by
  dsimp
  split <;> grind

theorem intervalCover (p v V x : Rat) (h : 0 ≤ v) (k : v ≤ V) :
    (p ≤ x ∧ x ≤ p+v+V) ↔
    (p ≤ x ∧ x ≤ p+V) ∨ (p+v ≤ x ∧ x ≤ p+v+V) := by grind

theorem strictOverlap (v q : Rat) (hv : 0 < v) (hq : 3 ≤ q) :
    v < (q-1)*v := by
  have := Rat.mul_lt_mul_of_pos_right (show 1 < q-1 by grind) hv
  grind

theorem safeDecision (l r u v V : Rat) (h : l ≤ r ∧ r ≤ u)
    (k : u-l < V-v) (a : 0 ≤ r ∧ r ≤ v+V) :
    (u < V ∨ v < l) ∧ (u < V → r ≤ V) ∧
    (v < l → 0 ≤ r-v ∧ r-v ≤ V) := by grind

theorem codeGap (w T a b : Rat) (ha : 0 ≤ a ∧ a ≤ T)
    (hb : 0 ≤ b ∧ b ≤ T) (h : T < w) :
    0 < w-T ∧ w-T ≤ w+a-b ∧ w+a-b ≤ w+T := by grind

theorem safeDecode (x y T w e : Rat) (h : 2*e < w-T)
    (k : x-e ≤ y ∧ y ≤ x+e) (p : x ≤ T ∨ w ≤ x) :
    (w ≤ x ↔ T+w < 2*y) ∧ (x ≤ T ↔ 2*y < T+w) := by grind

theorem exceptionBounds (T q b : Rat) (h : 0 ≤ b ∧ b ≤ T) :
    (q-1)*T ≤ (q-1)*T+b ∧ (q-1)*T+b ≤ q*T ∧
    (q-1)*T-T = (q-2)*T := by grind

theorem exceptionRatio (T q : Rat) (ht : 0 < T) (h : 3 ≤ q) :
    0 < (q-1)*T ∧ (q*T)/((q-1)*T) = q/(q-1) := by
  refine ⟨Rat.mul_pos (by grind) ht, ?_⟩
  simp only [Rat.div_def, Rat.inv_mul_rev]
  have := Rat.mul_inv_cancel T (Rat.ne_of_gt ht)
  grind

theorem booleanFactor (a b u v : Rat) (k : 2*b ≤ a)
    (hu : 0 ≤ u ∧ u ≤ a) (hv : 0 ≤ v ∧ v ≤ b) :
    u-v ≤ 2*(a-b) ∧ v-u ≤ 2*(a-b) := by grind

theorem sharpFirst :
    let a : Rat := 2/3
    let b : Rat := 1/3
    0 < a-b ∧ a-0 = 2*(a-b) ∧ 1-b = 2*(a-b) := by decide +kernel

theorem childIntervals (p T w : Rat) (ht : 0 < T) (h : T < w) :
    p < p+T ∧ p+T < p+w ∧ p+w < p+w+T ∧
    (p+w)-(p+T) = w-T := by grind

theorem coverDecay (q L : Rat) (h : 3 ≤ q) (hl : 0 ≤ L) :
    3*(2*L/q) ≤ 2*L := by
  have := Rat.mul_le_mul_of_nonneg_right h hl
  have hv : 0 < q := by grind
  rw [← Rat.not_lt]
  intro bad
  have := (Rat.mul_lt_mul_right hv).mpr bad
  have := Rat.div_mul_cancel (a := 2*L) (Rat.ne_of_gt hv)
  grind

theorem prefixExclusion (T r q d : Rat) (h : 0 < r)
    (ht : r ≤ T) (hq : 5 ≤ q) (hd : (q-2)*T ≤ d) :
    r < d := by
  have := Rat.mul_lt_mul_of_pos_right (show 1 < q-2 by grind)
    (show 0 < T by grind)
  grind

theorem firstScale (a b : Rat) (h : 0 ≤ a) (j : b ≤ 1/3)
    (k : 2/3+a-b ≤ 1/3) :
    a = 0 ∧ b = 1/3 ∧ 2/3+a-b > 1/15 ∧
    (2/3-1/3 : Rat) = 1/3 ∧ (1/3 : Rat) < 2/3 := by grind

theorem matchedTails (a b p V : Rat) (h : 0 ≤ a ∧ a ≤ V)
    (k : 0 ≤ b ∧ b ≤ V) :
    (p+a)-(p+b) ≤ V ∧ (p+b)-(p+a) ≤ V ∧
    (p+V)-(p+0) = V := by grind

theorem signedGap (q T a b u v : Rat) (h : 5 ≤ q) (ht : 0 < T)
    (k : b+1 ≤ a) (l : -T ≤ u) (r : v ≤ T) :
    0 < (q-3)*T ∧ (q-3)*T ≤
    (a*((q-1)*T)+u)-(b*((q-1)*T)+v) := by
  have := Rat.mul_pos (show 0 < q-3 by grind) ht
  have hw := Rat.mul_pos (show 0 < q-1 by grind) ht
  have := Rat.mul_le_mul_of_nonneg_right k
    (show 0 ≤ (q-1)*T by grind)
  grind

theorem signedExample :
    (4/15-1/15 : Rat) = 1/5 ∧ (2/5+2/15 : Rat) = 8/15 ∧
    (8/15*(1-1/7) : Rat) = 16/35 := by decide +kernel

theorem tailControl (x y V ε : Rat) (h : x-y ≤ V)
    (k : y-x ≤ V) (l : V < ε) :
    x-y < ε ∧ y-x < ε := by grind

theorem growthStep (q z : Rat) (hq : 3 ≤ q) (hz : 3 ≤ z) :
    2 ≤ (1-1/q)*z := by
  have h : 0 < q := by grind
  have c : 3*(1/q) ≤ 1 := by
    rw [← Rat.not_lt]
    intro bad
    have := (Rat.mul_lt_mul_right h).mpr bad
    have := Rat.div_mul_cancel (a := 1) (Rat.ne_of_gt h)
    grind
  have := Rat.mul_le_mul_of_nonneg_left hz
    (show 0 ≤ 1-1/q by grind)
  grind

theorem restoreTwo (B V : Rat) :
    B/((1-1/2)*V) = 2*B/V := by
  simp only [Rat.div_def, Rat.inv_mul_rev]
  have : ((1-1*(2:Rat)⁻¹)⁻¹) = 2 := by decide +kernel
  grind

theorem robinDirection (B V E L : Rat) (hv : 0 < V)
    (he : 0 < E) (hl : 0 < L) :
    2*B/V < E*L ↔ 2*E⁻¹*B/L < V := by
  rw [Rat.div_lt_iff hv, Rat.div_lt_iff hl,
    ← Rat.mul_lt_mul_right he (a := 2*E⁻¹*B)]
  have := Rat.inv_mul_cancel E (Rat.ne_of_gt he)
  grind

theorem extraPrime (B V f : Rat) (h : 0 < f) :
    (2*(B*f))/(V*f) = 2*B/V := by
  simp only [Rat.div_def, Rat.inv_mul_rev]
  have := Rat.mul_inv_cancel f (Rat.ne_of_gt h)
  grind

theorem recordDivisors :
    let ds := (List.range' 1 10080).filter fun d => 10080%d == 0
    10080 = 2^5*3^2*5*7 ∧ ds.length = 72 ∧ ds.sum = 39312 ∧
    10*ds.sum = 39*10080 := by decide +kernel

theorem recordWheel :
    let V : Rat := (1-1/3)*(1-1/5)*(1-1/7)
    let B : Rat := (1-1/2^6)*(1-1/3^3)*(1-1/5^2)*(1-1/7^2)
    B = 156/175 ∧ V = 16/35 ∧ 2*B/V = 39/10 := by decide +kernel

end Primorial.PrimeReadings
#print axioms Primorial.PrimeReadings.twoSteps
#print axioms Primorial.PrimeReadings.tailSum
#print axioms Primorial.PrimeReadings.jointWheel
#print axioms Primorial.PrimeReadings.oppositeFirst
#print axioms Primorial.PrimeReadings.greedyStep
#print axioms Primorial.PrimeReadings.intervalCover
#print axioms Primorial.PrimeReadings.strictOverlap
#print axioms Primorial.PrimeReadings.safeDecision
#print axioms Primorial.PrimeReadings.codeGap
#print axioms Primorial.PrimeReadings.safeDecode
#print axioms Primorial.PrimeReadings.exceptionBounds
#print axioms Primorial.PrimeReadings.exceptionRatio
#print axioms Primorial.PrimeReadings.booleanFactor
#print axioms Primorial.PrimeReadings.sharpFirst
#print axioms Primorial.PrimeReadings.childIntervals
#print axioms Primorial.PrimeReadings.coverDecay
#print axioms Primorial.PrimeReadings.prefixExclusion
#print axioms Primorial.PrimeReadings.firstScale
#print axioms Primorial.PrimeReadings.matchedTails
#print axioms Primorial.PrimeReadings.signedGap
#print axioms Primorial.PrimeReadings.signedExample
#print axioms Primorial.PrimeReadings.tailControl
#print axioms Primorial.PrimeReadings.growthStep
#print axioms Primorial.PrimeReadings.restoreTwo
#print axioms Primorial.PrimeReadings.robinDirection
#print axioms Primorial.PrimeReadings.extraPrime
#print axioms Primorial.PrimeReadings.recordDivisors
#print axioms Primorial.PrimeReadings.recordWheel
