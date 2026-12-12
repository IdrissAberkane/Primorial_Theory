import Std

/-! CH08. A cut can select any subset of letters. Unselected runs may be
empty at either end or between selected letters. Reassembly, partial actions
and mixed budgets work over arbitrary alphabets and state spaces. -/

namespace Primorial.Directions

variable {α σ δ : Type}

abbrev Blocks (α : Type) := List α × List (α × List α)

def cut (p : α → Bool) : List α → Blocks α
  | [] => ([], [])
  | a :: w =>
    let c := cut p w
    if p a then ([], (a, c.1) :: c.2) else (a :: c.1, c.2)

def ready (p : α → Bool) (g : List α) : List (α × List α) → Prop
  | [] => g.countP p = 0
  | (a,h) :: q => g.countP p = 0 ∧ p a = true ∧ ready p h q

def rebuild (g : List α) : List (α × List α) → List α
  | [] => g
  | (a,h) :: q => g ++ a :: rebuild h q

theorem plain_run (p : α → Bool) (g w : List α) (hg : g.countP p = 0) :
    cut p (g ++ w) = (g ++ (cut p w).1, (cut p w).2) := by
  induction g with
  | nil => simp
  | cons a g ih =>
    rw [List.countP_cons] at hg
    by_cases h : p a = true
    · simp [h] at hg
    · simp [cut, h, ih (by simpa [h] using hg)]

theorem assemble (p : α → Bool) (g : List α) (q : List (α × List α))
    (ok : ready p g q) : cut p (rebuild g q) = (g,q) := by
  induction q generalizing g with
  | nil =>
    rw [rebuild, ← List.append_nil g, plain_run _ _ _ ok]
    simp [cut]
  | cons ah q ih =>
    obtain ⟨a,h⟩ := ah
    rw [ready] at ok
    rw [rebuild, plain_run _ _ _ ok.1]
    simp [cut, ok.2.1, ih h ok.2.2]

theorem disassemble (p : α → Bool) (w : List α) :
    ready p (cut p w).1 (cut p w).2 ∧
    rebuild (cut p w).1 (cut p w).2 = w := by
  induction w with
  | nil => simp [cut, ready, rebuild]
  | cons a w ih =>
    generalize hc : cut p w = c at *
    obtain ⟨g,q⟩ := c
    simp only at ih
    rw [cut]
    rw [hc]
    by_cases h : p a = true
    · simp [h, ready, rebuild, ih.1, ih.2]
    · cases q with
      | nil => simp [h, ready, rebuild] at ih ⊢; exact ih
      | cons bh q =>
        obtain ⟨b,t⟩ := bh
        simp [h, ready, rebuild] at ih ⊢
        exact ih

theorem cuts (p : α → Bool) (w : List α) (c : Blocks α) :
    cut p w = c ↔ ready p c.1 c.2 ∧ rebuild c.1 c.2 = w := by
  constructor
  · rintro rfl
    exact disassemble p w
  · rintro ⟨ok, rfl⟩
    exact assemble p c.1 c.2 ok

theorem marked_count (p : α → Bool) (w : List α) :
    (cut p w).2.length = w.countP p := by
  induction w with
  | nil => simp [cut]
  | cons a w ih =>
    by_cases h : p a = true <;> simp [cut, h, ih]

def execute (T : α → σ → Option σ) : List α → σ → Option σ
  | [], u => some u
  | a :: w, u => (T a u).bind (execute T w)

theorem execute_append (T : α → σ → Option σ) (v w : List α) (u : σ) :
    execute T (v ++ w) u = (execute T v u).bind (execute T w) := by
  induction v generalizing u with
  | nil => rfl
  | cons a v ih => simp [execute, Option.bind_assoc, funext ih]

def runBlocks (T : α → σ → Option σ) (g : List α) :
    List (α × List α) → σ → Option σ
  | [], u => execute T g u
  | (a,h) :: q, u => ((execute T g u).bind (T a)).bind (runBlocks T h q)

theorem factor_word (T : α → σ → Option σ) (g : List α) (q : List (α × List α))
    (u : σ) : execute T (rebuild g q) u = runBlocks T g q u := by
  induction q generalizing g u with
  | nil => rfl
  | cons ah q ih =>
    obtain ⟨a,h⟩ := ah
    simp [rebuild, execute_append, execute, Option.bind_assoc, funext (ih h), runBlocks]

theorem noncommutative (p : α → Bool) (T : α → σ → Option σ) (w : List α) (u : σ) :
    execute T w u = runBlocks T (cut p w).1 (cut p w).2 u := by
  rw [← factor_word, (disassemble p w).2]

theorem recut (p r : α → Bool) (T : α → σ → Option σ) (w : List α) (u : σ) :
    runBlocks T (cut p w).1 (cut p w).2 u = runBlocks T (cut r w).1 (cut r w).2 u := by
  rw [← noncommutative, ← noncommutative]

def bill (cost : α → Nat) (w : List α) := (w.map cost).sum

def billBlocks (cost : α → Nat) (g : List α) : List (α × List α) → Nat
  | [] => bill cost g
  | (a,h) :: q => bill cost g + (cost a + billBlocks cost h q)

theorem budget_read (cost : α → Nat) (g : List α) (q : List (α × List α)) :
    bill cost (rebuild g q) = billBlocks cost g q := by
  induction q generalizing g with
  | nil => rfl
  | cons ah q ih =>
    obtain ⟨a,h⟩ := ah
    simp [rebuild, bill, List.sum_append, billBlocks, ← ih]

def Mixed (charge : δ → α → Nat) (exactAxis : δ → Bool) (bound : δ → Nat)
    (w : List α) : Prop :=
  ∀ i, if exactAxis i then bill (charge i) w = bound i else bill (charge i) w ≤ bound i

theorem mixed_section (p : α → Bool) (charge : δ → α → Nat)
    (exactAxis : δ → Bool) (bound : δ → Nat) (w : List α) :
    Mixed charge exactAxis bound w ↔
    ∀ i, let n := billBlocks (charge i) (cut p w).1 (cut p w).2
         if exactAxis i then n = bound i else n ≤ bound i := by
  simp only [Mixed, ← budget_read, (disassemble p w).2]

theorem closed_axis (cost : α → Nat) (v : Nat) (w : List α) :
    bill cost w ≤ v ↔ ∃ r, bill cost w + r = v := by
  exact ⟨Nat.le.dest, fun ⟨_,h⟩ => Nat.le.intro h⟩

theorem final_letter (T : α → σ → Option σ) (w : List α) (a : α) (u : σ)
    (p : α → Bool) :
    (w ++ [a]).getLast?.map p = some (p a) ∧
    execute T (w ++ [a]) u = (execute T w u).bind (T a) := by
  rw [execute_append]
  simp [execute, List.getLast?_append]

/- Free simplex. A true entry spends a selected slot. False entries
   describe all ways of placing the other letters around those slots. -/

def masks : Nat → Nat → List (List Bool)
  | 0, v => [List.replicate v false]
  | k+1, 0 => [List.replicate (k+1) true]
  | k+1, v+1 =>
      (masks k (v+1)).map (true :: ·) ++ (masks (k+1) v).map (false :: ·)

theorem simplex_step (k v : Nat) :
    (masks (k+1) (v+1)).length = (masks k (v+1)).length + (masks (k+1) v).length := by
  simp [masks]

theorem masks_nodup (k v : Nat) : (masks k v).Nodup := by
  induction k generalizing v with
  | zero => simp [masks]
  | succ k ih =>
    induction v with
    | zero => simp [masks]
    | succ v jh =>
      rw [masks, List.nodup_append]
      refine ⟨List.pairwise_map.mpr ((ih (v+1)).imp ?_),
              List.pairwise_map.mpr (jh.imp ?_), ?_⟩
      · intro a b h; simpa using h
      · intro a b h; simpa using h
      · simp

theorem masks_exact (k v : Nat) (w : List Bool) :
    w ∈ masks k v ↔ w.length = k + v ∧ w.countP id = k := by
  induction k generalizing v w with
  | zero =>
    simp [masks, List.eq_replicate_iff, List.countP_eq_zero]
  | succ k ih =>
    induction v generalizing w with
    | zero =>
      rw [masks, List.mem_singleton, List.eq_replicate_iff, Nat.add_zero]
      constructor
      · rintro ⟨h,h'⟩
        exact ⟨h, (List.countP_eq_length.mpr h').trans h⟩
      · rintro ⟨h,h'⟩
        exact ⟨h, List.countP_eq_length.mp (h'.trans h.symm)⟩
    | succ v jh =>
      cases w with
      | nil => simp [masks]
      | cons a w =>
        cases a <;> simp [masks, ih, jh] <;> omega

def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n

theorem fac_succ (n : Nat) : fac (n+1) = (n+1)*fac n := rfl

theorem simplex_count (k v : Nat) :
    (masks k v).length * fac k * fac v = fac (k+v) := by
  induction k generalizing v with
  | zero => simp [masks, fac]
  | succ k ih =>
    induction v with
    | zero => simp [masks, fac]
    | succ v jh =>
      have h := ih (v+1)
      rw [simplex_step]
      have hkv : k+1+v = k+(v+1) := by omega
      rw [hkv] at jh
      rw [fac_succ k] at jh
      rw [fac_succ v] at h
      rw [fac_succ k, fac_succ v, show k+1+(v+1) = k+(v+1)+1 by omega,
          fac_succ (k+(v+1))]
      calc
        _ = (k+1)*((masks k (v+1)).length * fac k * ((v+1)*fac v)) +
            (v+1)*((masks (k+1) v).length * ((k+1)*fac k) * fac v) := by grind
        _ = _ := by rw [h,jh]; grind

/- Exact orders at one reduced ACV budget. A stencil reads its horizontal
   pattern from left to right. The V positions are the false mask entries. -/

inductive Letter where
  | A | C | V
  deriving DecidableEq, Repr

open Letter

def step : Letter → Nat → Option Nat
  | A, u => if u % 3 = 0 then some (2*u/3) else none
  | C, u => if u > 1 ∧ u % 3 = 1 then some ((4*u-1)/3) else none
  | V, u => some (4*u-1)

def stencil : List Letter → List Bool → List Letter
  | _, [] => []
  | r, false :: w => V :: stencil r w
  | a :: r, true :: w => a :: stencil r w
  | [], true :: _ => []

def free (v : Nat) : List (List Letter) :=
  (masks 2 v).map (stencil [A,C]) ++ (masks 2 v).map (stencil [C,A])

def reduced (v : Nat) : List (List Letter × Nat) :=
  (free v).filterMap fun w => (execute step w 1).map (fun y => (w,y))

theorem acv_section : (free 3).length = 20 ∧
    reduced 3 = [([V,A,V,C,V],35), ([V,V,V,C,A],38)] := by
  simp only [reduced, free, masks]
  decide

theorem acv_ceiling : (List.range 4 |>.flatMap free).length = 40 ∧
    (List.range 4 |>.flatMap reduced) =
      [([V,A,V,C],9), ([V,A,V,C,V],35), ([V,V,V,C,A],38)] := by
  rw [show List.range 4 = [0,1,2,3] from by decide]
  simp only [List.flatMap_cons, List.flatMap_nil, reduced, free, masks]
  decide

theorem terminal_section :
    ((free 3).filter (fun w => w.getLast? != some V)).length = 8 ∧
    ((reduced 3).filter (fun row => row.1.getLast? != some V)) =
      [([V,V,V,C,A],38)] := by
  simp only [reduced, free, masks]
  decide

theorem order_matters : execute step [V,A] 1 = some 2 ∧ execute step [A,V] 1 = none := by
  decide

theorem first_resolution : 35%3 = 38%3 ∧ 35%9 ≠ 38%9 := by
  decide

end Primorial.Directions

#print axioms Primorial.Directions.plain_run
#print axioms Primorial.Directions.assemble
#print axioms Primorial.Directions.disassemble
#print axioms Primorial.Directions.cuts
#print axioms Primorial.Directions.marked_count
#print axioms Primorial.Directions.execute_append
#print axioms Primorial.Directions.factor_word
#print axioms Primorial.Directions.noncommutative
#print axioms Primorial.Directions.recut
#print axioms Primorial.Directions.budget_read
#print axioms Primorial.Directions.mixed_section
#print axioms Primorial.Directions.closed_axis
#print axioms Primorial.Directions.final_letter
#print axioms Primorial.Directions.simplex_step
#print axioms Primorial.Directions.masks_nodup
#print axioms Primorial.Directions.masks_exact
#print axioms Primorial.Directions.fac_succ
#print axioms Primorial.Directions.simplex_count
#print axioms Primorial.Directions.acv_section
#print axioms Primorial.Directions.acv_ceiling
#print axioms Primorial.Directions.terminal_section
#print axioms Primorial.Directions.order_matters
#print axioms Primorial.Directions.first_resolution
