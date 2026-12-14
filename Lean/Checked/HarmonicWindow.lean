import Std

/-! Exact calculations for harmonic windows and the Dickman comparison. -/
namespace Primorial.HarmonicWindow

theorem cellDensity (w τ R : Rat) (h : 0 < τ) :
    w/R = τ/R * (w/τ) := by
  simp only [Rat.div_def]
  have := Rat.inv_mul_cancel τ (Rat.ne_of_gt h)
  grind

theorem cellEndpoints (a w : Rat) (hw : 0 ≤ w) :
    let cut := fun x => min w (max 0 (x-a))
    cut a = 0 ∧ cut (a+w) = w := by
  simp only [Rat.min_def, Rat.max_def]
  grind

theorem partitionCells (s : List (Bool × Rat)) :
    let w := fun b => (s.map (fun x =>
      if x.1 = b then x.2 else 0)).sum
    w true + w false = (s.map Prod.snd).sum := by
  induction s with
  | nil => simp; grind
  | cons x s ih =>
    simp only [List.map_cons, List.sum_cons]
    grind

theorem gapTwelve :
    let h := fun k => ((List.range' 1 k).map
      (fun (d:Nat) => (1:Rat)/d)).sum
    h 5 = h 4 + 1/5 ∧ h 4 / (7/3) = 25/28 ∧
    (List.range' 1 5).filter (fun d => 12%d == 0) =
      [1,2,3,4] := by decide +kernel

theorem exchangeOrder (s p : Nat)
    (h : (s+1)*p < (p+1)*s) : p < s := by grind

theorem trainBound (q j : Nat) (hq : 2 ≤ q) :
    ((List.range j).map (fun i => q^(i+1))).sum < 2*q^j := by
  induction j with
  | zero => simp
  | succ j ih =>
    rw [List.range_succ]
    simp only [List.map_append, List.map_cons, List.map_nil,
      List.sum_append, List.sum_cons, List.sum_nil]
    have := Nat.mul_le_mul_right (q^j) hq
    rw [Nat.pow_succ q j]
    grind

theorem coveredPower (q a b p d : Nat) (hq : 0 < q)
    (hd : 0 < d) (hp : p < 2*q^(a+1))
    (h : q^b ∣ d) (hk : d ≤ p/2) : b ≤ a := by
  apply Classical.byContradiction
  intro hb
  have := Nat.pow_le_pow_right hq (show a+1 ≤ b by omega)
  have := Nat.le_of_dvd hd h
  omega

theorem upperExchange (r x u : Nat)
    (h : (r+1)*x*u+r < r*x*u+(r+1)*u) :
    x*u+r < (r+1)*u ∧ x < r+1 := by
  have h' : x*u < (r+1)*u := by grind
  exact ⟨by grind, Nat.lt_of_mul_lt_mul_right h'⟩

theorem primeBudget (r p : Nat) (h : r < 2*p) :
    r*(r+1) < (2*p)^2 := by
  have := Nat.mul_le_mul_left r (show r+1 ≤ 2*p by omega)
  have := Nat.mul_lt_mul_of_pos_right h (show 0 < 2*p by omega)
  grind

theorem entranceCut :
    let a := (8:Rat)/3
    7 < a^2 ∧ 100 < a^5 ∧ (5:Rat)/2 < 7*6/16 ∧
    (1:Rat)/5 < 7/16 := by decide +kernel

theorem halfMass (R τ M : Rat) (hR : 0 < R)
    (h : 2*R*M = τ) : M = τ/(2*R) := by
  rw [← h, Rat.mul_comm (2*R)]
  exact (Rat.mul_div_cancel
    (Rat.ne_of_gt (Rat.mul_pos (by decide : (0:Rat)<2) hR))).symm

theorem halfThreshold (R τ e : Rat) (hr : 0 < R)
    (he : 0 < e) : 1/(2*e) < τ/(2*R) ↔ R < e*τ := by
  have h : (0:Rat) < 2 := by decide
  rw [Rat.div_lt_iff (Rat.mul_pos h he),
    ← Rat.mul_lt_mul_right (a := 1) (Rat.mul_pos h hr),
    Rat.one_mul, Rat.mul_comm _ (2*e), Rat.mul_assoc,
    Rat.div_mul_cancel (Rat.ne_of_gt (Rat.mul_pos h hr)),
    Rat.mul_assoc, Rat.mul_lt_mul_left h]

theorem secondCell (τ : Rat) (lo : 2 < τ) (hi : τ < 3) :
    0 < τ-2 ∧ τ-2 < 1 ∧
    (1+(τ-2)/2)/(39/10) = τ/(2*(39/10)) := by
  simp only [Rat.div_def]
  grind

theorem firstGap (n m : Nat) (a : Nat → Nat) (P : Nat → Prop)
    (h : ∀ q, P q → m ≤ q^(a q+1))
    (w : ∀ d > 0, ¬d ∣ n → ∃ q, P q ∧ q^(a q+1) ∣ d)
    (d : Nat) (hd : 0 < d) (hm : d < m) : d ∣ n := by
  apply Classical.byContradiction
  intro hx
  obtain ⟨q,hq,hb⟩ := w d hd hx
  have := h q hq
  have := Nat.le_of_dvd hd hb
  omega

theorem gap10080 :
    (List.range' 1 10).all (fun d => 10080%d == 0) = true ∧
    ¬11 ∣ (10080:Nat) := by decide +kernel

theorem couplingBounds (q a b : Rat) (h : 2 ≤ q) (hb0 : 0 < b)
    (lo : 1 ≤ (q+1)*a) (hi : q*a ≤ 1) (hb : (q-1)*b = 1) :
    0 ≤ b-a ∧ (q^2-1)*(b-a) ≤ 2 := by
  have := Rat.mul_le_mul_of_nonneg_left lo
    (show 0 ≤ q-1 by grind)
  have := Rat.mul_lt_mul_left (a := b) (b := a)
    (show 0 < q by grind)
  have he : (q^2-1)*(b-a) = (q+1)-(q-1)*((q+1)*a) := by grind
  have : q*b-b=1 := by grind
  rw [he]
  grind

theorem couplingExcess (x y z : Rat) (h : 0 ≤ z)
    (hy : y ≤ 1) (hz : z < 1)
    (tail : x*(1-z) = y-z) : x ≤ y := by
  have := Rat.mul_le_mul_of_nonneg_right hy h
  rw [← Rat.not_lt]
  intro hl
  have := (Rat.mul_lt_mul_right (show 0 < 1-z by grind)).mpr hl
  grind

theorem binaryFive :
    let w := fun i => 2^(5-i)
    let e := ((List.range 6).map (fun j => (j-1)*w j)).sum
    let s := ((List.range 6).map w).sum
    s = 63 ∧ s-w 0 = 31 ∧ e = 26 ∧ w 0+e = 58 := by
  decide +kernel

theorem harmonicOffset (x l h u : Rat)
    (a : x ≤ l) (b : h ≤ x+1)
    (hu : 0 ≤ u) (hv : u ≤ 1) (hl : l ≤ h) :
    x ≤ l+u*(h-l) ∧ l+u*(h-l) ≤ x+1 := by
  have := Rat.mul_nonneg hu (show 0 ≤ h-l by grind)
  have := Rat.mul_le_mul_of_nonneg_right hv
    (show 0 ≤ h-l by grind)
  grind

theorem scaleChange (τ L x y : Rat) (ht : 0 < τ)
    (hl : 0 < L) :
    τ*(y/τ-x/L) = y-x+(L-τ)*(x/L) := by
  simp only [Rat.div_def]
  have := Rat.inv_mul_cancel τ (Rat.ne_of_gt ht)
  have := Rat.inv_mul_cancel L (Rat.ne_of_gt hl)
  grind

theorem switchCost (δ l : Rat) (h : δ = 0 ∨ 1 ≤ δ) :
    (if δ = 0 then 0 else 1+δ*l) ≤ (1+l)*δ := by
  rcases h with rfl | h
  · simp [Rat.mul_zero]
  rw [ite_eq_right (by grind), Rat.add_mul, Rat.mul_comm l]
  grind

theorem suffixFloor (s : List (Rat × Rat))
    (h : ∀ a ∈ s, 0 ≤ a.1 ∧ a.1 ≤ a.2) :
    let l := (s.map Prod.fst).prod
    0 ≤ l ∧ l ≤ (s.map Prod.snd).prod := by
  induction s with
  | nil => simp; grind
  | cons a s ih =>
    obtain ⟨hl,hu⟩ := h a (by simp)
    obtain ⟨hz,hi⟩ := ih (fun b hb => h b (by simp [hb]))
    simp only [List.map_cons,List.prod_cons]
    exact ⟨Rat.mul_nonneg hl hz, Rat.le_trans
      (Rat.mul_le_mul_of_nonneg_right hu hz)
      (Rat.mul_le_mul_of_nonneg_left hi (Rat.le_trans hl hu))⟩

theorem scaleCDF (t a f : Rat) (ha : 1 ≤ a)
    (h : t*f ≤ 1) : (a*t-t)*f ≤ a-1 := by
  have := Rat.mul_le_mul_of_nonneg_left h
    (show 0 ≤ a-1 by grind)
  grind

theorem roundedLog (x k : Rat) (lo : 1 ≤ k)
    (hk : k ≤ x) (hi : x < k+1) : x/2 ≤ k ∧ k ≤ x := by
  grind

theorem varianceComplement (G H v a b : Rat)
    (hg : -a ≤ G-H ∧ G-H ≤ a)
    (hv : -b ≤ v-(1-H) ∧ v-(1-H) ≤ b) :
    -(a+b) ≤ G+v-1 ∧ G+v-1 ≤ a+b := by grind

theorem overlapMass (f c : Rat) (hc : 0 < c) :
    c * min 1 (f/c) = min c f := by
  have he : c*(f/c) = f := by
    rw [Rat.mul_comm, Rat.div_mul_cancel (Rat.ne_of_gt hc)]
  have := Rat.mul_lt_mul_left (a := 1) (b := f/c) hc
  simp only [Rat.min_def]
  grind

theorem overlapControl (f c d : Rat) (hf : f ≤ c) :
    0 ≤ f-min d f ∧ f-min d f ≤ max 0 (c-d) := by
  simp only [Rat.min_def, Rat.max_def]
  grind

theorem overlapLoss (f c : Rat) (hf : 0 < f) (h : f < c) :
    0 < f*c - f^2 := by
  have := Rat.mul_pos hf (show 0 < c-f by grind)
  grind

theorem twoSquares (x : Rat) (h : 0 < x) :
    1-2*x < (1-x)^2 := by
  have := Rat.mul_pos h h
  grind

theorem nextPrime (r p : Nat) (h : r+1 ≤ 2*p) :
    2*p*r ≤ (r+1)*(2*p-1) := by
  have : 2*p-1+1 = 2*p := by omega
  have he : (r+1)*(2*p-1)+(r+1) = 2*p*r+2*p := by
    have he := Nat.mul_add (r+1) (2*p-1) 1
    rw [this, Nat.mul_one] at he
    grind
  omega

theorem labelRescale (u d M : Rat) :
    1/(u*d*M) = (1/u)*(1/(d*M)) := by
  simp only [Rat.div_def, Rat.inv_mul_rev]
  grind

theorem harmonicCenter (l w u z : Rat) (h : l < z)
    (k : z < l+w) (hu : 0 ≤ u) (hv : u ≤ 1) :
    -w < (l+u*w)-z ∧ (l+u*w)-z < w := by
  have := Rat.mul_nonneg hu (show 0 ≤ w by grind)
  have := Rat.mul_le_mul_of_nonneg_right hv (show 0 ≤ w by grind)
  grind

theorem smoothDifference (u v H : Rat)
    (h : u < v) (k : (u+v)/2 < H) :
    (v^2-u^2)/2-H*(v-u) = (v-u)*((u+v)/2-H) ∧
    (v-u)*((u+v)/2-H) < 0 := by
  have := Rat.mul_pos (show 0 < v-u by grind)
    (show 0 < H-(u+v)/2 by grind)
  simp only [Rat.div_def] at *
  grind

theorem kernelBound (x y A : Rat)
    (hx : 0 ≤ x ∧ x ≤ A) (hy : 0 ≤ y ∧ y ≤ A) :
    -A ≤ x-y ∧ x-y ≤ A := by grind

theorem centeredGap (t d c z u v : Rat) :
    (d*t-u-z)-t*(d-v-c) = c*t-z-u+t*v := by grind

theorem tiltSigns (m e : Rat) (hm : 0 < m)
    (hn : m < 1) (he : 0 < e) :
    m*(1-e*(1-m)) < m ∧ m < m*(1+e*(1-m)) := by
  have := Rat.mul_pos hm
    (Rat.mul_pos he (show 0 < 1-m by grind))
  grind

theorem recordTurn :
    let a := (39:Rat)/10
    let b := (248:Rat)/63
    let c := (1612:Rat)/385
    a < b ∧ b < c ∧ 2222/(2*a) < 2264/(2*b) ∧
    2391/(2*c) < 2264/(2*b) := by decide +kernel

theorem allRecords (r s : Nat → Prop) (a b : Nat → Rat)
    (h : ∀ n, r n → (s n ↔ b n < a n)) :
    (∀ n, r n → s n) ↔ (∀ n, r n → b n < a n) := by
  exact ⟨fun f n hr => (h n hr).mp (f n hr),
    fun f n hr => (h n hr).mpr (f n hr)⟩

theorem signMargin (m c : Rat) :
    c/2 < m ↔ 0 < 2*m-c := by grind

end Primorial.HarmonicWindow
#print axioms Primorial.HarmonicWindow.cellDensity
#print axioms Primorial.HarmonicWindow.cellEndpoints
#print axioms Primorial.HarmonicWindow.partitionCells
#print axioms Primorial.HarmonicWindow.gapTwelve
#print axioms Primorial.HarmonicWindow.exchangeOrder
#print axioms Primorial.HarmonicWindow.trainBound
#print axioms Primorial.HarmonicWindow.coveredPower
#print axioms Primorial.HarmonicWindow.upperExchange
#print axioms Primorial.HarmonicWindow.primeBudget
#print axioms Primorial.HarmonicWindow.entranceCut
#print axioms Primorial.HarmonicWindow.halfMass
#print axioms Primorial.HarmonicWindow.halfThreshold
#print axioms Primorial.HarmonicWindow.secondCell
#print axioms Primorial.HarmonicWindow.firstGap
#print axioms Primorial.HarmonicWindow.gap10080
#print axioms Primorial.HarmonicWindow.couplingBounds
#print axioms Primorial.HarmonicWindow.couplingExcess
#print axioms Primorial.HarmonicWindow.binaryFive
#print axioms Primorial.HarmonicWindow.harmonicOffset
#print axioms Primorial.HarmonicWindow.scaleChange
#print axioms Primorial.HarmonicWindow.switchCost
#print axioms Primorial.HarmonicWindow.suffixFloor
#print axioms Primorial.HarmonicWindow.scaleCDF
#print axioms Primorial.HarmonicWindow.roundedLog
#print axioms Primorial.HarmonicWindow.varianceComplement
#print axioms Primorial.HarmonicWindow.overlapMass
#print axioms Primorial.HarmonicWindow.overlapControl
#print axioms Primorial.HarmonicWindow.overlapLoss
#print axioms Primorial.HarmonicWindow.twoSquares
#print axioms Primorial.HarmonicWindow.nextPrime
#print axioms Primorial.HarmonicWindow.labelRescale
#print axioms Primorial.HarmonicWindow.harmonicCenter
#print axioms Primorial.HarmonicWindow.smoothDifference
#print axioms Primorial.HarmonicWindow.kernelBound
#print axioms Primorial.HarmonicWindow.centeredGap
#print axioms Primorial.HarmonicWindow.tiltSigns
#print axioms Primorial.HarmonicWindow.recordTurn
#print axioms Primorial.HarmonicWindow.allRecords
#print axioms Primorial.HarmonicWindow.signMargin
