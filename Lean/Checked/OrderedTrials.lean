import Std

/-! Finite calculations and order checks for Chapter 27, Sections VII through IX. -/
namespace Primorial.OrderedTrials

theorem repetitionStep (u : Rat) (r : Nat) :
    1-(1-u)^(r+1) = (1-(1-u)^r)+u*(1-u)^r ∧
    u^(r+1) = u^r*u := by
  simp only [Rat.pow_succ]
  grind

theorem repetitionExample :
    let u : Rat := 4/15
    1-(1-u)^3 = 2044/3375 ∧ u^3 = 64/3375 := by decide +kernel

theorem primeColumns :
    let read := fun (x : Nat) =>
      (5*(x%3)+x%5, 5*(x/3%3)+x/5%5)
    let pack := fun (a b : Nat) =>
      (100*(a/5+3*(b/5))+126*(a%5+5*(b%5)))%225
    (List.range 225).all (fun x =>
      pack (read x).1 (read x).2 == x) = true ∧
    (List.range 15).all (fun a => (List.range 15).all
      (fun b => read (pack a b) == (a,b))) = true := by decide +kernel

theorem fallbackColumns :
    let D := fun (x : Nat) => if x%3 = 0 ∧ x%5 ≠ 0 then 2 else 1
    let l := (List.range 15).map D
    let pairs := (List.range 225).map fun x =>
      (D x, if x/3%3 = 0 ∧ x/5%5 ≠ 0 then 2 else 1)
    l.count 1 = 11 ∧ l.count 2 = 4 ∧
    [(1,1),(1,2),(2,1),(2,2)].map pairs.count =
      [121,44,44,16] := by decide +kernel

theorem prefixLoss (u : Rat) (L : Nat) (hu : 0 ≤ u) (hv : u ≤ 1) :
    1-(1-u)^L ≤ (L : Rat)*u := by
  induction L with
  | zero => simp; grind
  | succ n ih =>
    have h := Rat.mul_le_mul_of_nonneg_right ih
      (show 0 ≤ 1-u by grind)
    have k := Rat.mul_nonneg (Rat.natCast_nonneg (a := n))
      (Rat.mul_nonneg hu hu)
    rw [Rat.pow_succ, Rat.natCast_add]
    grind

theorem lostPairs :
    let bad := (List.range 225).filter fun x =>
      (x%3 == 0 && x%5 == 0) || (x/3%3 == 0 && x/5%5 == 0)
    bad.length = 29 ∧ 225-14^2 = bad.length ∧ bad.length < 2*15 := by
  decide +kernel

theorem sharedError {α β : Type} (samples : List α) (rows : List β)
    (miss : β → α → Bool) :
    samples.countP (fun a => rows.any fun i => miss i a) ≤
    (rows.map fun i => samples.countP (miss i)).sum := by
  have union (p q : α → Bool) :
      samples.countP (fun a => p a || q a) ≤
      samples.countP p + samples.countP q := by
    induction samples with
    | nil => simp
    | cons a _ ih =>
      simp only [List.countP_cons]
      cases ha : p a <;> cases hb : q a <;> simp <;> omega
  induction rows with
  | nil => simp
  | cons i l ih =>
    simp only [List.any_cons, List.map_cons, List.sum_cons]
    exact Nat.le_trans (union (miss i) _) (Nat.add_le_add_left ih _)

theorem sharedExample :
    let a : Rat := 2/3
    let b : Rat := 4/15
    2*a*b = 16/45 ∧
    (1-(1-a)^2)*(1-(1-b)^2) = 832/2025 ∧
    16/45 < (832/2025 : Rat) := by decide +kernel

theorem ontoQuantifiers {α β : Type} (f : α → β)
    (onto : ∀ b, ∃ a, f a = b) (P : β → Prop) :
    ((∃ a, P (f a)) ↔ ∃ b, P b) ∧
    ((∀ a, P (f a)) ↔ ∀ b, P b) := by
  constructor
  · constructor
    · rintro ⟨a, ha⟩
      exact ⟨f a, ha⟩
    · rintro ⟨b, hb⟩
      obtain ⟨a, rfl⟩ := onto b
      exact ⟨a, hb⟩
  · constructor
    · intro h b
      obtain ⟨a, rfl⟩ := onto b
      exact h a
    · exact fun h a => h (f a)

theorem repeatedName :
    let a : Rat := 2/3
    let b : Rat := 4/15
    a+b = 14/15 ∧ (a+b)/a = 7/5 ∧ (1-a)/(1-a-b) = 5 := by
  decide +kernel

theorem finiteOrder (X Y : List Nat) (m n : Nat)
    (hx : X.max? = some m) (hy : Y.max? = some n) :
    ((∀ x ∈ X, ∃ y ∈ Y, x < y) ↔ m < n) ∧
    ((∃ y ∈ Y, ∀ x ∈ X, x < y) ↔ m < n) := by
  obtain ⟨hm, mx⟩ := List.max?_eq_some_iff.mp hx
  obtain ⟨hn, my⟩ := List.max?_eq_some_iff.mp hy
  constructor
  · constructor
    · intro h
      obtain ⟨y, hy', hmy⟩ := h m hm
      exact Nat.lt_of_lt_of_le hmy (my y hy')
    · intro h x hX
      exact ⟨n, hn, Nat.lt_of_le_of_lt (mx x hX) h⟩
  · constructor
    · rintro ⟨y, hy', h⟩
      exact Nat.lt_of_lt_of_le (h m hm) (my y hy')
    · intro h
      exact ⟨n, hn, fun x hX => Nat.lt_of_le_of_lt (mx x hX) h⟩

theorem tiedMaxima (F : Nat → Rat) (n : Nat) :
    (List.range n |>.map (fun i =>
      2*F i*(F (i+1)-F i)+(F (i+1)-F i)^2)).sum =
    (F n)^2-(F 0)^2 := by
  induction n with
  | zero => simp; grind
  | succ n ih =>
    simp only [List.range_succ, List.map_append,
      List.map_singleton, List.sum_append, List.sum_singleton]
    grind

theorem twoLevels (a b e t : Rat) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (he : 0 ≤ e) (h : a+b+e = 1) (ht : 0 ≤ t ∧ t ≤ e*e) :
    let G := (1-a*a-b*b-t)/2
    a*(1-a) ≤ G ∧ G ≤ a*(1-a)+e ∧ a*(1-a) ≤ 1/4 := by
  have := Rat.mul_nonneg hb he
  have := Rat.mul_nonneg ha he
  have := Rat.mul_nonneg he he
  have hs : 0 ≤ (2*a-1)*(2*a-1) := by
    by_cases c : 0 ≤ 2*a-1
    · exact Rat.mul_nonneg c c
    · have h' : 0 ≤ 1-2*a := by grind
      have := Rat.mul_nonneg h' h'
      grind
  have x : b = 1-a-e := by grind
  subst b
  dsimp
  grind

theorem diffuseStep (F G q : Rat) (r : Nat) (hg : 0 ≤ G)
    (h : G ≤ F) (hf : F ≤ 1) (e : (q-1)*(F-G) = 1-F) :
    (q-1)*(F^r-G^r) ≤ 1-F^r ∧ 1-F^r ≤ 1 := by
  have pos : 0 ≤ F := Rat.le_trans hg h
  have small (n : Nat) : F^n ≤ 1 := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [Rat.pow_succ]
      have := Rat.mul_le_mul_of_nonneg_right ih pos
      grind
  refine ⟨?_, by have := Rat.pow_nonneg (n := r) pos; grind⟩
  induction r with
  | zero => simp; grind
  | succ n ih =>
    have := Rat.mul_le_mul_of_nonneg_right ih hg
    have := Rat.mul_le_mul_of_nonneg_right (Rat.le_trans h hf)
      (show 0 ≤ 1-F^n by have := small n; grind)
    have := congrArg (fun x => x*F^n) e
    rw [Rat.pow_succ, Rat.pow_succ]
    grind

theorem diffuseTies (p : List Rat) (B : Rat)
    (h : ∀ a ∈ p, 0 ≤ a ∧ a ≤ B) :
    (p.map fun a => a*a).sum ≤ B*p.sum := by
  induction p with
  | nil => simp
  | cons a l ih =>
    obtain ⟨ha, hb⟩ := h a (by simp)
    have hl := ih (fun x hx => h x (by simp [hx]))
    have := Rat.mul_le_mul_of_nonneg_right hb ha
    simp only [List.map_cons, List.sum_cons]
    grind

theorem twinStart :
    let prime := fun n : Nat =>
      2 ≤ n ∧ ∀ d ∈ List.range' 2 (n-2), n%d ≠ 0
    let pass := fun n => 1 < n ∧ prime n ∧ prime (n+2)
    ¬ pass 1 ∧ ¬ pass 2 ∧ pass 3 ∧
    ((7-1)/(3*5*7) : Rat) = 2/35 := by decide +kernel

theorem witnessMiss (w u : Rat) (r : Nat)
    (hu : w ≤ u) (hv : u ≤ 1) :
    (1-u)^r ≤ (1-w)^r := by
  induction r with
  | zero => simp
  | succ n ih =>
    rw [Rat.pow_succ, Rat.pow_succ]
    exact Rat.le_trans
      (Rat.mul_le_mul_of_nonneg_right ih (by grind))
      (Rat.mul_le_mul_of_nonneg_left (by grind)
        (Rat.pow_nonneg (by grind)))

theorem sumBounds (l : List (Rat × Rat)) (B : Rat)
    (h : ∀ p ∈ l, p.1 ≤ B*p.2 ∧ p.2 ≤ B*p.1) :
    (l.map Prod.fst).sum ≤ B*(l.map Prod.snd).sum ∧
    (l.map Prod.snd).sum ≤ B*(l.map Prod.fst).sum := by
  induction l with
  | nil => simp
  | cons p l ih =>
    have hp := h p (by simp)
    have hl := ih (fun q hq => h q (by simp [hq]))
    simp only [List.map_cons, List.sum_cons]
    grind

theorem swappedLaw :
    let a : Rat := 2/3
    let b : Rat := 1/3
    a = 2*b ∧ 1-b = 2*(1-a) ∧ a^3 = 8*b^3 := by decide +kernel

theorem productBound (l : List (Rat × Rat)) (B : Rat)
    (h : ∀ p ∈ l, 0 ≤ p.1 ∧ p.1 ≤ B*p.2) :
    0 ≤ (l.map Prod.fst).prod ∧
    (l.map Prod.fst).prod ≤ B^l.length*(l.map Prod.snd).prod := by
  induction l with
  | nil => simp; grind
  | cons p l ih =>
    obtain ⟨hp, hq⟩ := h p (by simp)
    obtain ⟨hl, hm⟩ := ih (fun q hq => h q (by simp [hq]))
    simp only [List.map_cons, List.prod_cons, List.length_cons, Rat.pow_succ]
    have := Rat.mul_le_mul_of_nonneg_right hq hl
    have := Rat.mul_le_mul_of_nonneg_left hm (Rat.le_trans hp hq)
    exact ⟨Rat.mul_nonneg hp hl, by grind⟩

theorem boundedPowers (R C : Rat) (h : 1 ≤ R)
    (k : ∀ n : Nat, 0 < n → R^n ≤ C) : R = 1 := by
  have grow (n : Nat) : 1+(n : Rat)*(R-1) ≤ R^n := by
    induction n with
    | zero => simp; grind
    | succ n ih =>
      have := Rat.mul_le_mul_of_nonneg_right ih (show 0 ≤ R by grind)
      have := Rat.mul_nonneg (Rat.natCast_nonneg (a := n))
        (Rat.mul_nonneg (show 0 ≤ R-1 by grind) (show 0 ≤ R-1 by grind))
      rw [Rat.pow_succ, Rat.natCast_add]
      grind
  by_cases e : R = 1
  · exact e
  have hr : 0 < R-1 := by grind
  let m := (C/(R-1)).ceil
  have ht : C/(R-1) ≤ (m.toNat : Rat) :=
    Rat.le_trans Rat.le_ceil (Rat.intCast_le_intCast.mpr (by omega))
  have hm := Rat.mul_le_mul_of_nonneg_right ht (Rat.le_of_lt hr)
  rw [Rat.div_mul_cancel (Rat.ne_of_gt hr)] at hm
  have := Rat.le_trans (grow (m.toNat+1)) (k (m.toNat+1) (by omega))
  rw [Rat.natCast_add] at this
  grind

theorem adjacentRatios (T V q p : Rat) (ht : 0 < T) (hv : 0 < V)
    (hq : 3 ≤ q) (hp : q < p) :
    (q-1)*T/((p-1)*T/p) = (q-1)*p/(p-1) ∧
    q-1 < (q-1)*p/(p-1) ∧ V/((q-1)*V/p) = p/(q-1) := by
  have hh : 0 < p-1 := by grind
  have hz : 0 < q-1 := by grind
  have := Rat.mul_inv_cancel T (Rat.ne_of_gt ht)
  have := Rat.mul_inv_cancel V (Rat.ne_of_gt hv)
  have := Rat.mul_inv_cancel (q-1) (Rat.ne_of_gt hz)
  have := Rat.mul_inv_cancel (p-1) (Rat.ne_of_gt hh)
  rw [Rat.lt_div_iff hh]
  simp only [Rat.div_def, Rat.inv_mul_rev, Rat.inv_inv]
  grind

theorem swapPrice :
    let a : Rat := 2/3
    let b : Rat := 4/15
    a/b = 5/2 ∧ (1-b)/(1-a) = 11/5 ∧
    (1/3)/(2/15 : Rat) = 5/2 := by decide +kernel

theorem tailMultiplier (V M q : Rat) (hq : 3 ≤ q) :
    V*(1-1/q)*(M*q) = V*M*(q-1) ∧
    (2:Rat)*4*6 = 48 := by
  simp only [Rat.div_def]
  have := Rat.mul_inv_cancel q (by grind)
  grind

theorem jointCells {α : Type} (l : List α) (p q : α → Rat)
    (eq : ∀ a ∈ l, p a = q a) (test : α → Bool) :
    ((l.filter test).map p).sum = ((l.filter test).map q).sum := by
  have h := List.map_congr_left (l := l.filter test)
    (f := p) (g := q) (fun a ha => eq a (List.mem_filter.mp ha).1)
  exact congrArg List.sum h

theorem orbitRefinement {α : Type} (l : List α) (m : Nat) (test : α → Bool) :
    let lift := l.flatMap fun a => List.replicate m a
    lift.length = m*l.length ∧ lift.countP test = m*l.countP test ∧
    lift.countP test*l.length = l.countP test*lift.length := by
  dsimp
  induction l with
  | nil => simp
  | cons a l ih =>
    simp only [List.flatMap_cons, List.length_append, List.length_replicate,
      List.countP_append, List.countP_replicate, List.length_cons, List.countP_cons]
    cases h : test a <;> grind

end Primorial.OrderedTrials
#print axioms Primorial.OrderedTrials.repetitionStep
#print axioms Primorial.OrderedTrials.repetitionExample
#print axioms Primorial.OrderedTrials.primeColumns
#print axioms Primorial.OrderedTrials.fallbackColumns
#print axioms Primorial.OrderedTrials.prefixLoss
#print axioms Primorial.OrderedTrials.lostPairs
#print axioms Primorial.OrderedTrials.sharedError
#print axioms Primorial.OrderedTrials.sharedExample
#print axioms Primorial.OrderedTrials.ontoQuantifiers
#print axioms Primorial.OrderedTrials.repeatedName
#print axioms Primorial.OrderedTrials.finiteOrder
#print axioms Primorial.OrderedTrials.tiedMaxima
#print axioms Primorial.OrderedTrials.twoLevels
#print axioms Primorial.OrderedTrials.diffuseStep
#print axioms Primorial.OrderedTrials.diffuseTies
#print axioms Primorial.OrderedTrials.twinStart
#print axioms Primorial.OrderedTrials.witnessMiss
#print axioms Primorial.OrderedTrials.sumBounds
#print axioms Primorial.OrderedTrials.swappedLaw
#print axioms Primorial.OrderedTrials.productBound
#print axioms Primorial.OrderedTrials.boundedPowers
#print axioms Primorial.OrderedTrials.adjacentRatios
#print axioms Primorial.OrderedTrials.swapPrice
#print axioms Primorial.OrderedTrials.tailMultiplier
#print axioms Primorial.OrderedTrials.jointCells
#print axioms Primorial.OrderedTrials.orbitRefinement
