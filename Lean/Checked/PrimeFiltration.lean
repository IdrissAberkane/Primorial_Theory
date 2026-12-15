import Std

/-! Finite and logical checks for Chapter 27, Sections X through XIII. -/
namespace Primorial.PrimeFiltration

theorem cellScore (a m t : Rat) (hm : 0 < m) (mass : t*m = a) :
    t = a/m ∧ t = 1-(m-a)/m := by
  simp only [Rat.div_def]
  have := Rat.mul_inv_cancel m (Rat.ne_of_gt hm)
  grind

theorem scoreAtFive :
    let l := List.range 15
    let pass := fun n : Nat => n%3 == 0 || n%5 == 0
    let l₃ := l.filter fun n => n%3 == 2
    let l₁₅ := l₃.filter fun n => n%5 == 0
    (l.countP pass, l.length) = (7,15) ∧
    (l₃.countP pass, l₃.length) = (1,5) ∧
    l₁₅ = [5] ∧ l₁₅.countP pass = 1 := by decide +kernel

theorem localCancellation (a b c : Nat) :
    let x := a+c
    let y := b+c
    (x-y)+(y-x)+2*min a b = a+b ∧ (x-y)+(y-x) ≤ a+b := by
  dsimp
  omega

theorem contractionAtFifteen :
    let l := List.range 15
    let a := fun n : Nat => n%3 == 0
    let b := fun n : Nat => n%5 == 0
    let gap := fun xs : List Nat =>
      xs.countP a - xs.countP b + (xs.countP b - xs.countP a)
    let cells := (List.range 3).map fun i => l.filter fun n => n%3 == i
    gap l = 2 ∧ (cells.map gap).sum = 6 ∧
    l.countP (fun n => a n != b n) = 6 := by decide +kernel

theorem equalChildren (xs : List Rat) (w t : Rat)
    (h : (xs.map (fun x => x*w)).sum = t*(xs.length*w))
    (hw : 0 < w) : xs.sum = t*xs.length := by
  have dist (l : List Rat) : (l.map (fun x => x*w)).sum = l.sum*w := by
    induction l with
    | nil => simp
    | cons a l ih =>
      simp only [List.map_cons, List.sum_cons, ih]
      grind
  rw [dist] at h
  have := congrArg (fun z => z*w⁻¹) h
  have := Rat.mul_inv_cancel w (Rat.ne_of_gt hw)
  grind

theorem threeChildren :
    let l := List.range 15
    let cells := (List.range 3).map fun i => l.filter fun n => n%3 == i
    cells.map List.length = [5,5,5] ∧
    cells.map (fun c => c.countP fun n => n%3 == 0 || n%5 == 0) = [5,1,1] ∧
    (1+1/5+1/5)/3 = (7/15 : Rat) := by decide +kernel

theorem disagreementDrop (t : Rat) (xs : List Rat)
    (mean : (xs.map (fun x => t-x)).sum = 0) :
    (xs.map (fun x => 2*t*(1-t)-2*x*(1-x))).sum =
      2*(xs.map (fun x => (x-t)*(x-t))).sum := by
  have split (l : List Rat) :
      (l.map (fun x => 2*t*(1-t)-2*x*(1-x))).sum =
      2*(l.map (fun x => (x-t)*(x-t))).sum +
      2*(1-2*t)*(l.map (fun x => t-x)).sum := by
    induction l with
    | nil => simp [Rat.add_zero]
    | cons a l ih =>
      simp only [List.map_cons, List.sum_cons, ih]
      grind
  rw [split, mean]
  simp [Rat.add_zero]

theorem twoOrders :
    let d := fun t : Rat => 2*t*(1-t)
    d (7/15) = 112/225 ∧ (d 1+2*d (1/5))/3 = 48/225 ∧
    (d 1+4*d (1/3))/5 = 80/225 ∧ d 0 = 0 ∧ d 1 = 0 := by
  decide +kernel

theorem quadraticLoss (t s : Rat) :
    t*(1-s)*(1-s)+(1-t)*s*s = t*(1-t)+(s-t)*(s-t) := by
  grind

theorem firstCrossingBound (cells : List (Rat × Rat)) (ε δ : Rat)
    (above : ∀ c ∈ cells, ε*c.1 ≤ c.2)
    (total : (cells.map Prod.snd).sum ≤ δ) :
    ε*(cells.map Prod.fst).sum ≤ δ := by
  apply Rat.le_trans _ total
  clear total
  induction cells with
  | nil => simp
  | cons c cs ih =>
    have h := above c (by simp)
    have k := ih (fun x hx => above x (by simp [hx]))
    simp only [List.map_cons, List.sum_cons]
    grind

theorem nestedCertificate {α : Type} (P C E : α → Prop) (b : Prop)
    (refines : ∀ x, E x → C x) (agrees : ∀ x, C x → (P x ↔ b)) :
    ∀ x, E x → (P x ↔ b) :=
  fun x hx => agrees x (refines x hx)

theorem boundaryCriterion {α : Type} (P : α → Prop)
    (N : (α → Prop) → Prop) (C : Nat → α → Prop)
    (cell : ∀ k, N (C k))
    (base : ∀ E, N E → ∃ k, ∀ x, C k x → E x) :
    let mixed := fun E : α → Prop =>
      (∃ x, E x ∧ P x) ∧ (∃ y, E y ∧ ¬ P y)
    (∀ k, mixed (C k)) ↔ ∀ E, N E → mixed E := by
  constructor
  · intro h E he
    obtain ⟨k, hk⟩ := base E he
    obtain ⟨⟨x, cx, px⟩, ⟨y, cy, py⟩⟩ := h k
    exact ⟨⟨x, hk x cx, px⟩, ⟨y, hk y cy, py⟩⟩
  · exact fun h k => h (C k) (cell k)

theorem denseExceptions (q : Nat → Nat) (hq : ∀ i, 2 ≤ q i)
    (f : Nat → Nat → Nat) (k : Nat) (x : Nat → Nat)
    (valid : ∀ i, i < k → x i < q i) :
    ∃ y : Nat → Nat, (∀ i, y i < q i) ∧
      (∀ i, i < k → y i = x i) ∧ ∀ n, y ≠ f n := by
  let y := fun i => if i < k then x i else if f (i-k) i = 0 then 1 else 0
  refine ⟨y, ?_, ?_, ?_⟩
  · intro i
    by_cases h : i < k
    · simpa [y, h] using valid i h
    · have := hq i
      simp only [y, ite_eq_right h]
      split <;> omega
  · intro i hi
    simp [y, hi]
  · intro n hn
    have e := congrFun hn (k+n)
    simp only [y, ite_eq_right (by omega : ¬ k+n < k), Nat.add_sub_cancel_left] at e
    split at e <;> omega

theorem progressionFive (n : Nat) :
    (5+15*n)%3 = 2 ∧ (5+15*n)%5 = 0 ∧ (5+15*n)%15 = 5 := by omega

theorem tailStep (j q a b : Nat) (hq : j+3 ≤ q)
    (hu : 2*b ≤ (j+2)*a) (hv : 3^j ≤ b) :
    2*(b*q) ≤ (j+3)*(a*(q-1)) ∧ 3^(j+1) ≤ b*q := by
  constructor
  · have step : (j+2)*q ≤ (j+3)*(q-1) := by
      have := Nat.sub_add_cancel (by omega : 1 ≤ q)
      have := congrArg (fun x => (j+2)*x) this
      grind
    have := Nat.mul_le_mul_right q hu
    have := Nat.mul_le_mul_right a step
    grind
  · rw [Nat.pow_succ]
    exact Nat.mul_le_mul hv (by omega)

theorem waitingBounds (w : Nat → Rat) (h0 : w 0 = 1/15)
    (pos : ∀ k, 0 ≤ w k) (step : ∀ k, 3*w (k+1) ≤ w k) (n : Nat) :
    1+1/3+((List.range n).map w).sum ≤ 43/30 ∧ (43/30 : Rat) < 3/2 := by
  have bound (m : Nat) :
      2*((List.range m).map w).sum+3*w m ≤ 3*w 0 := by
    induction m with
    | zero => simp; grind
    | succ m ih =>
      rw [List.range_succ, List.map_append, List.sum_append]
      simp only [List.map_singleton, List.sum_singleton]
      have := step m
      have := pos m
      grind
  have hs := bound n
  have hn := pos n
  clear step pos bound
  refine ⟨?_, by decide +kernel⟩
  have h : (43/30 : Rat) = 1+1/3+3*(1/15)*(1/2) := by decide +kernel
  rw [h, ← h0]
  have e : (2*(1/2) : Rat) = 1 := by decide +kernel
  have k : 2*(3*w 0*(1/2)) = 3*w 0 := by grind
  grind

theorem swapPrime (p q : Nat) (hp : 1 ≤ p) (h : p < q) :
    (p-1)*q < (q-1)*p ∧ 1*p < 1*q := by
  have := Nat.mul_le_mul_right q hp
  rw [Nat.sub_mul, Nat.sub_mul, Nat.mul_comm q p]
  omega

theorem menuSeven :
    let pairs : List (Rat × Rat) := [(3,5),(3,7),(5,7)]
    let miss₀ := fun x : Rat × Rat => (1-1/x.1)*(1-1/x.2)
    let miss₁ := fun x : Rat × Rat => 1/(x.1*x.2)
    (pairs.map miss₀).min? = some (8/15) ∧
    (pairs.map miss₁).min? = some (1/35) := by decide +kernel

theorem leastWitness (l : List Nat) (pos : ∀ p ∈ l, 1 ≤ p) :
    1 ≤ l.prod ∧ ∀ p ∈ l, p ≤ l.prod := by
  induction l with
  | nil => simp
  | cons a l ih =>
    obtain ⟨hl, hm⟩ := ih (fun p hp => pos p (by simp [hp]))
    have ha := pos a (by simp)
    rw [List.prod_cons]
    refine ⟨Nat.mul_pos ha hl, ?_⟩
    intro p hp
    rcases List.mem_cons.mp hp with rfl | h
    · simpa using Nat.mul_le_mul_left p hl
    · simpa using Nat.mul_le_mul ha (hm p h)

theorem witnessExamples :
    let ps : List Nat := [3,5,7]
    let zero := fun x : Nat => (ps.filter fun p => x%p == 0).min?
    let nonzero := fun x : Nat => (ps.filter fun p => x%p != 0).min?
    (zero 15,nonzero 15) = (some 3,some 7) ∧
    (zero 10,nonzero 10) = (some 5,some 3) := by decide +kernel

theorem budgetComparison (l : List (Nat × Nat))
    (h : ∀ x ∈ l, 1 ≤ x.1 ∧ x.1 ≤ x.2) :
    let a := l.map Prod.fst
    let b := l.map Prod.snd
    a.prod ≤ b.prod ∧
    (a.map (fun p => p-1)).prod*b.prod ≤
      (b.map (fun q => q-1)).prod*a.prod := by
  induction l with
  | nil => simp
  | cons x l ih =>
    have ⟨hp, hq⟩ := h x (by simp)
    have ⟨h₁, h₂⟩ := ih (fun y hy => h y (by simp [hy]))
    have cross : (x.1-1)*x.2 ≤ (x.2-1)*x.1 := by
      rw [Nat.sub_mul, Nat.sub_mul, Nat.mul_comm x.2 x.1]
      omega
    simp only [List.map_cons, List.prod_cons]
    refine ⟨Nat.mul_le_mul hq h₁, ?_⟩
    have := Nat.mul_le_mul cross h₂
    grind

theorem budgetThirty :
    let menu := (List.range' 1 30).filter fun d =>
      d%2 == 1 && (List.range' 2 4).all (fun n => d%(n*n) != 0)
    let units := fun d : Nat => (List.range d).countP fun x => x.gcd d == 1
    menu.max? = some 29 ∧ 15 ∈ menu ∧ units 15 = 8 ∧
    menu.all (fun d => 8*d ≤ 15*units d) = true := by decide +kernel

theorem allocateChildren (q n m : Nat) (lo : n ≤ m) (hi : m ≤ q*n) :
    ∃ l : List Nat, l.length = n ∧ l.sum = m ∧
      ∀ a ∈ l, 1 ≤ a ∧ a ≤ q := by
  induction n generalizing m with
  | zero =>
    simp only [Nat.mul_zero] at hi
    have : m = 0 := by omega
    exact ⟨[], by simp [this]⟩
  | succ n ih =>
    have hq : 1 ≤ q := by
      by_cases h : q = 0
      · simp only [h, Nat.zero_mul] at hi
        omega
      · omega
    have hn : n ≤ q*n := by simpa using Nat.mul_le_mul_right n hq
    rw [Nat.mul_succ] at hi
    let a := min q (m-n)
    have ha : 1 ≤ a ∧ a ≤ q := by unfold a; omega
    have bound : n ≤ m-a ∧ m-a ≤ q*n := by unfold a; omega
    obtain ⟨l, len, total, cap⟩ := ih (m-a) bound.1 bound.2
    refine ⟨a :: l, by simp [len], ?_, ?_⟩
    · rw [List.sum_cons, total]
      unfold a
      omega
    · intro b hb
      rcases List.mem_cons.mp hb with rfl | h
      · exact ha
      · exact cap b h

theorem halfPrefixes :
    let wheel : List Nat := [1,3,15,105]
    let n := fun d : Nat => (d+1)/2
    wheel.map n = [1,2,8,53] ∧
    ∀ d : Nat, d ≤ 2*n d ∧ 2*n d ≤ d+1 := by
  refine ⟨by decide +kernel, ?_⟩
  intro d
  dsimp
  omega

theorem unitBridge (M q a v w : Rat) (hq : 3 ≤ q)
    (h : M*v = a) (k : M*w = 1) :
    (M*q)*(v*(1-1/q)) = a*(q-1) ∧ (M*q)*(w/q) = 1 := by
  have := Rat.mul_inv_cancel q (by grind)
  simp only [Rat.div_def]
  grind

theorem robinBridge :
    let units := fun d : Nat => (List.range d).countP fun x => x.gcd d == 1
    let v := (units 105 : Rat)/105
    (units 3 : Rat)/3 = 2/3 ∧ units 105 = 48 ∧ v = 16/35 ∧
    2*(156/175)/v = 39/10 := by decide +kernel

end Primorial.PrimeFiltration
#print axioms Primorial.PrimeFiltration.cellScore
#print axioms Primorial.PrimeFiltration.scoreAtFive
#print axioms Primorial.PrimeFiltration.localCancellation
#print axioms Primorial.PrimeFiltration.contractionAtFifteen
#print axioms Primorial.PrimeFiltration.equalChildren
#print axioms Primorial.PrimeFiltration.threeChildren
#print axioms Primorial.PrimeFiltration.disagreementDrop
#print axioms Primorial.PrimeFiltration.twoOrders
#print axioms Primorial.PrimeFiltration.quadraticLoss
#print axioms Primorial.PrimeFiltration.firstCrossingBound
#print axioms Primorial.PrimeFiltration.nestedCertificate
#print axioms Primorial.PrimeFiltration.boundaryCriterion
#print axioms Primorial.PrimeFiltration.denseExceptions
#print axioms Primorial.PrimeFiltration.progressionFive
#print axioms Primorial.PrimeFiltration.tailStep
#print axioms Primorial.PrimeFiltration.waitingBounds
#print axioms Primorial.PrimeFiltration.swapPrime
#print axioms Primorial.PrimeFiltration.menuSeven
#print axioms Primorial.PrimeFiltration.leastWitness
#print axioms Primorial.PrimeFiltration.witnessExamples
#print axioms Primorial.PrimeFiltration.budgetComparison
#print axioms Primorial.PrimeFiltration.budgetThirty
#print axioms Primorial.PrimeFiltration.allocateChildren
#print axioms Primorial.PrimeFiltration.halfPrefixes
#print axioms Primorial.PrimeFiltration.unitBridge
#print axioms Primorial.PrimeFiltration.robinBridge
