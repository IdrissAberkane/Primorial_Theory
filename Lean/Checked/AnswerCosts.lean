import Std

/-! Arithmetic and order checks for Chapter 27, Sections I and II. -/
namespace Primorial.AnswerCosts

theorem answerMass (m N : Rat) (h : 0 < N) :
    (N-m)/N = 1-m/N ∧ m/N+(N-m)/N = 1 := by
  simp only [Rat.div_def]
  have := Rat.mul_inv_cancel N (Rat.ne_of_gt h)
  grind

theorem pairEndpoints (u v : Rat) (h : u+v = 1) :
    (u = 0 ↔ v = 1) ∧ (v = 0 ↔ u = 1) := by grind

theorem likelihoodFactor (q u t : Rat) (hu : 0 < u) (ht : 0 < t) :
    0 < u/t ∧ q/u = (q/(u/t))*(1/t) := by
  constructor
  · rw [Rat.lt_div_iff ht]
    grind
  simp only [Rat.div_def, Rat.inv_mul_rev, Rat.inv_inv]
  have := Rat.mul_inv_cancel t (Rat.ne_of_gt ht)
  grind

theorem conditionalMinimum {α : Type} (D R : α → Rat)
    (a : α) (c : Rat) (h : ∀ i, D i = R i + c)
    (k : ∀ i, 0 ≤ R i) (e : ∀ i, R i = 0 ↔ i = a) :
    ∀ i, c ≤ D i ∧ (D i = c ↔ i = a) := by
  intro i
  have := h i
  have := k i
  have := e i
  grind

theorem conditionalProduct (r m N : Rat) (h : 0 < m) :
    m/N*(r/m) = r/N := by
  simp only [Rat.div_def]
  have := Rat.mul_inv_cancel m (Rat.ne_of_gt h)
  grind

theorem nestedPrices (a b c : Rat) :
    (a-b)+(b-c) = a-c := by grind

theorem equalAtoms (n w : Rat) (hn : 0 < n) (h : n*w = 1) :
    w = 1/n := by
  rw [← h, Rat.mul_comm, Rat.mul_div_cancel (Rat.ne_of_gt hn)]

theorem uniformLift (m N k : Rat) (hk : 0 < k) :
    (m*k)/(N*k) = m/N := by
  simp only [Rat.div_def, Rat.inv_mul_rev]
  have := Rat.mul_inv_cancel k (Rat.ne_of_gt hk)
  grind

theorem dyadicSandwich (F : Rat → Rat) (a t b j : Rat)
    (h : ∀ x y, 0 < x → x ≤ y → F y ≤ F x)
    (ha : 0 < a) (l : a < t) (u : t ≤ b)
    (p : F a = j+1) (q : F b = j) :
    j ≤ F t ∧ F t ≤ j+1 := by
  have := h a t ha (by grind)
  have := h t b (by grind) u
  grind

theorem powerSqueeze (x y j n : Rat) (hn : 0 < n)
    (h : j ≤ n*x ∧ n*x ≤ j+1)
    (k : j ≤ n*y ∧ n*y ≤ j+1) :
    x-y ≤ 1/n ∧ y-x ≤ 1/n := by
  have := Rat.div_mul_cancel (a := 1) (Rat.ne_of_gt hn)
  have hmul := Rat.mul_lt_mul_right (a := 1/n) (b := x-y) hn
  have kmul := Rat.mul_lt_mul_right (a := 1/n) (b := y-x) hn
  grind

theorem offsetCount (p h : Nat) (hp : 5 ≤ p) (hh : h < p) :
    ((h+2)%p = 0 ↔ h = p-2) ∧ ((h+2)%p = 2 ↔ h = 0) := by
  by_cases e : h+2 < p
  · rw [Nat.mod_eq_of_lt e]
    omega
  · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
    omega

theorem localChoices (p : Nat) (hp : 5 ≤ p) :
    1+2+(p-3) = p ∧
    (p-2)+2*(p-3)+(p-3)*(p-4) = (p-2)^2 := by
  obtain ⟨k, rfl⟩ : ∃ k, p = k+5 := ⟨p-5, by omega⟩
  simp
  grind

theorem smallFactor (q : Rat) (h : 5 ≤ q) :
    q*(q-4)/(q-2)^2 = 1-4/(q-2)^2 := by
  simp only [Rat.div_def]
  have := Rat.mul_inv_cancel ((q-2)^2)
    (Rat.ne_of_gt (Rat.pow_pos (by grind)))
  grind

theorem oddProductStep (k : Rat) (h : 3 ≤ k) :
    (k+2)/(3*k)*(1-4/(k+2)^2) = (k+4)/(3*(k+2)) := by
  simp only [Rat.div_def, Rat.inv_mul_rev, Rat.pow_succ, Rat.pow_zero]
  have := Rat.mul_inv_cancel k (by grind)
  have := Rat.mul_inv_cancel (k+2) (by grind)
  grind

theorem twinStarts :
    (List.range 210).filter (fun x =>
      Nat.gcd (x*(x+2)) 210 == 1) =
    [11,17,29,41,59,71,101,107,137,149,167,179,191,197,209] :=
  by decide +kernel

theorem threeShifts :
    let A := [11,17,29,41,59,71,101,107,137,149,167,179,191,197,209]
    let B := fun h => A.filter fun x => A.contains ((x+h)%210)
    B 0 = A ∧ B 6 = [11,101,191] ∧ B 2 = [] := by decide +kernel

theorem overlapSpectrum :
    let A := [11,17,29,41,59,71,101,107,137,149,167,179,191,197,209]
    let rows := (List.range 210).map fun h =>
      (A.filter fun x => A.contains ((x+h)%210)).length
    (List.range 16).map (fun n => rows.count n) =
    [175,0,0,8,4,2,8,0,4,4,2,0,2,0,0,1] := by decide +kernel

theorem changeBounds (a b c : Rat) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (a+c)-(b+c) ≤ a+b ∧ (b+c)-(a+c) ≤ a+b := by grind

theorem booleanChange (a b u v : Bool) :
    let d := fun x y : Bool => if x = y then 0 else 1
    d (!a) (!u) = d a u ∧
    d (a && b) (u && v) ≤ d a u + d b v ∧
    d (a || b) (u || v) ≤ d a u + d b v := by
  cases a <;> cases b <;> cases u <;> cases v <;> decide

theorem priceRatio (a u v d : Rat) (ha : 0 < a)
    (hu : a ≤ u) (hd : 0 ≤ d) (hv : v ≤ u+d) :
    v/u ≤ 1+d/a := by
  have ht : 0 < u := by grind
  rw [← Rat.not_lt, Rat.lt_div_iff ht]
  have hda : 0 ≤ d/a := by
    rw [← Rat.not_lt, Rat.div_lt_iff ha]
    grind
  have := Rat.mul_le_mul_of_nonneg_left hu hda
  have := Rat.div_mul_cancel (a := d) (Rat.ne_of_gt ha)
  grind

theorem nestedEquality (a d : Rat) (ha : 0 < a) :
    (a+d)/a = 1+d/a := by
  simp only [Rat.div_def]
  have := Rat.mul_inv_cancel a (Rat.ne_of_gt ha)
  grind

theorem jointRange (a b c d : Rat) (ha : 0 ≤ a)
    (hb : 0 ≤ b) (hc : 0 ≤ c) (hd : 0 ≤ d)
    (h : a+b+c+d = 1) :
    (a+b)+(a+c)-1 ≤ a ∧ 0 ≤ a ∧ a ≤ a+b ∧ a ≤ a+c := by grind

theorem jointTable (u v w : Rat) (h : u+v-1 ≤ w)
    (k : 0 ≤ w) (a : w ≤ u) (b : w ≤ v) :
    0 ≤ w ∧ 0 ≤ u-w ∧ 0 ≤ v-w ∧ 0 ≤ 1-u-v+w ∧
    w+(u-w)+(v-w)+(1-u-v+w) = 1 ∧
    w+(u-w) = u ∧ w+(v-w) = v := by grind

end Primorial.AnswerCosts
#print axioms Primorial.AnswerCosts.answerMass
#print axioms Primorial.AnswerCosts.pairEndpoints
#print axioms Primorial.AnswerCosts.likelihoodFactor
#print axioms Primorial.AnswerCosts.conditionalMinimum
#print axioms Primorial.AnswerCosts.conditionalProduct
#print axioms Primorial.AnswerCosts.nestedPrices
#print axioms Primorial.AnswerCosts.equalAtoms
#print axioms Primorial.AnswerCosts.uniformLift
#print axioms Primorial.AnswerCosts.dyadicSandwich
#print axioms Primorial.AnswerCosts.powerSqueeze
#print axioms Primorial.AnswerCosts.offsetCount
#print axioms Primorial.AnswerCosts.localChoices
#print axioms Primorial.AnswerCosts.smallFactor
#print axioms Primorial.AnswerCosts.oddProductStep
#print axioms Primorial.AnswerCosts.twinStarts
#print axioms Primorial.AnswerCosts.threeShifts
#print axioms Primorial.AnswerCosts.overlapSpectrum
#print axioms Primorial.AnswerCosts.changeBounds
#print axioms Primorial.AnswerCosts.booleanChange
#print axioms Primorial.AnswerCosts.priceRatio
#print axioms Primorial.AnswerCosts.nestedEquality
#print axioms Primorial.AnswerCosts.jointRange
#print axioms Primorial.AnswerCosts.jointTable
