import Std

/-!
Chapter 2. Integer Walsh decomposition for a finite family of commuting
reflections. Each elementary branch carries a factor of two. There are no
division or rounding operations. A Boolean mark selects a subproduct.
-/

namespace Primorial.Parity

variable {α : Type}

/-- false keeps the sum, true keeps the difference. -/
def branch (R : α → α) (odd : Bool) (f : α → Int) (x : α) : Int :=
  if odd then f x - f (R x) else f x + f (R x)

theorem branch_sign (R : α → α) (h : ∀ x, R (R x) = x)
    (b : Bool) (f : α → Int) (x : α) :
    branch R b f (R x) = if b then -branch R b f x else branch R b f x := by
  cases b <;> simp [branch, h] <;> omega

theorem branches_commute (R S : α → α) (h : ∀ x, S (R x) = R (S x))
    (b c : Bool) (f : α → Int) :
    branch R b (branch S c f) = branch S c (branch R b f) := by
  funext x
  cases b <;> cases c <;> simp [branch, h] <;> omega

theorem same_axis (R : α → α) (h : ∀ x, R (R x) = x)
    (b c : Bool) (f : α → Int) (x : α) :
    branch R b (branch R c f) x = if b == c then 2 * branch R c f x else 0 := by
  cases b <;> cases c <;> simp [branch, h] <;> omega

/-- A finite sum is unchanged by reordering the observed cells. -/
theorem sum_perm (f : α → Int) {xs ys : List α} (hp : xs.Perm ys) :
    (xs.map f).sum = (ys.map f).sum := by
  induction hp with
  | nil => rfl
  | cons _ _ ih => simp only [List.map_cons, List.sum_cons, ih]
  | swap => simp only [List.map_cons, List.sum_cons]; omega
  | trans _ _ h₁ h₂ => exact h₁.trans h₂

/-- Even and odd functions have zero pairing on a mirror-invariant list. -/
theorem orthogonal (xs : List α) (R : α → α) (hp : (xs.map R).Perm xs)
    (f g : α → Int) (hf : ∀ x, f (R x) = f x) (hg : ∀ x, g (R x) = -g x) :
    (xs.map fun x => f x * g x).sum = 0 := by
  have h := sum_perm (fun x => f x * g x) hp
  have hneg : ∀ ys : List α,
      ((ys.map R).map fun x => f x * g x).sum = -(ys.map fun x => f x * g x).sum := by
    intro ys
    induction ys with
    | nil => simp
    | cons x ys ih =>
      simp only [List.map_cons, List.sum_cons, hf, hg, Int.mul_neg, ih]
      omega
  rw [hneg] at h
  omega

def energy (xs : List α) (f : α → Int) : Int :=
  (xs.map fun x => (f x)^2).sum

theorem parallelogram (xs : List α) (R : α → α) (f : α → Int) :
    energy xs (branch R false f) + energy xs (branch R true f) =
    2 * (energy xs f + energy (xs.map R) f) := by
  induction xs with
  | nil => simp [energy]
  | cons x xs ih =>
    simp only [energy, List.map_cons, List.sum_cons, branch, Bool.false_eq_true,
               ↓reduceIte] at *
    grind

theorem energy_step (xs : List α) (R : α → α) (hp : (xs.map R).Perm xs)
    (f : α → Int) :
    energy xs (branch R false f) + energy xs (branch R true f) = 4 * energy xs f := by
  have h : energy (xs.map R) f = energy xs f := sum_perm (fun x => (f x)^2) hp
  rw [parallelogram, h]
  omega

abbrev Axis (α : Type) := (α → α) × Bool

/-- The selected subproduct. An unmarked coordinate acts by identity. -/
def picked : List (Axis α) → α → α
  | [] => id
  | (R, s) :: axes => if s then R ∘ picked axes else picked axes

/-- Sum a statistic on the leaves of the complete splitting tree.
    b records the required parity of odd choices among marked axes. -/
def sectors (score : (α → Int) → Int) : List (Axis α) → Bool → (α → Int) → Int
  | [], b, f => if b then 0 else score f
  | (R, s) :: axes, b, f =>
    sectors score axes b (branch R false f) +
    sectors score axes (b ^^ s) (branch R true f)

def Commute (axes : List (Axis α)) : Prop :=
  ∀ r ∈ axes, ∀ t ∈ axes, ∀ x, t.1 (r.1 x) = r.1 (t.1 x)

theorem picked_commutes (axes : List (Axis α)) (R : α → α)
    (h : ∀ t ∈ axes, ∀ x, t.1 (R x) = R (t.1 x)) (x : α) :
    picked axes (R x) = R (picked axes x) := by
  induction axes with
  | nil => rfl
  | cons p axes ih =>
    obtain ⟨S, b⟩ := p
    have hS : ∀ y, S (R y) = R (S y) := h (S, b) (by simp)
    have ht := ih (fun t ht => h t (List.mem_cons_of_mem _ ht))
    cases b <;> simp [picked, ht, hS]

/-- Pull a parity test through one split. Only a selected odd branch
    changes which parity must be sought in the tail. -/
theorem pull_test (R S : α → α) (hr : ∀ x, R (R x) = x)
    (hs : ∀ x, S (R x) = R (S x)) (s b t : Bool) (f : α → Int) :
    branch S (b ^^ (s && t)) (branch R t f) =
    branch R t (branch (if s then R ∘ S else S) b f) := by
  funext x
  cases s <;> cases b <;> cases t <;> simp [branch, hs, hr] <;> omega

/-- c = 2 for evaluation at a cell, c = 4 for sum of squares. -/
theorem selected_split (axes : List (Axis α))
    (hi : ∀ r ∈ axes, ∀ x, r.1 (r.1 x) = x) (hc : Commute axes)
    (score : (α → Int) → Int) (c : Int)
    (hbase : ∀ t g, score (branch id t g) = if t then 0 else c * score g)
    (hstep : ∀ r ∈ axes, ∀ g,
        score (branch r.1 false g) + score (branch r.1 true g) = c * score g)
    (b : Bool) (f : α → Int) :
    c * sectors score axes b f = c^axes.length * score (branch (picked axes) b f) := by
  induction axes generalizing b f with
  | nil => cases b <;> simp [sectors, picked, hbase]
  | cons p axes ih =>
    obtain ⟨R, s⟩ := p
    have hr : ∀ x, R (R x) = x := hi (R, s) (by simp)
    have hs := picked_commutes axes R
      (fun t ht => hc (R, s) (by simp) t (List.mem_cons_of_mem _ ht))
    have ht := ih (fun t h => hi t (List.mem_cons_of_mem _ h))
      (fun t h u k => hc t (List.mem_cons_of_mem _ h) u (List.mem_cons_of_mem _ k))
      (fun t h => hstep t (List.mem_cons_of_mem _ h))
    have h₀ := pull_test R (picked axes) hr hs s b false f
    have h₁ := pull_test R (picked axes) hr hs s b true f
    simp only [Bool.and_false, Bool.and_true, Bool.xor_false] at h₀ h₁
    have hp : ∀ g, score (branch R false g) + score (branch R true g) = c * score g :=
      hstep (R, s) (by simp)
    rw [sectors, Int.mul_add, ht, ht, h₀, h₁, ← Int.mul_add, hp, picked,
        List.length_cons, Int.pow_succ, Int.mul_assoc]


/-- If every split rescales the given statistic by c, summing both
    parity classes gives the statistic at the root times c^k. -/
theorem sum_all (axes : List (Axis α)) (score : (α → Int) → Int) (c : Int)
    (hstep : ∀ r ∈ axes, ∀ g,
        score (branch r.1 false g) + score (branch r.1 true g) = c * score g)
    (f : α → Int) :
    sectors score axes false f + sectors score axes true f =
    c^axes.length * score f := by
  induction axes generalizing f with
  | nil => simp [sectors]
  | cons p axes ih =>
    obtain ⟨R, s⟩ := p
    have ht := ih (fun t h => hstep t (List.mem_cons_of_mem _ h))
    have hp : score (branch R false f) + score (branch R true f) = c * score f :=
      hstep (R, s) (by simp) f
    have h := congrArg (fun z => c^axes.length * z) hp
    change c^axes.length * (score (branch R false f) + score (branch R true f)) =
           c^axes.length * (c * score f) at h
    rw [Int.mul_add, ← ht, ← ht] at h
    simp only [sectors, List.length_cons, Int.pow_succ, Int.mul_assoc]
    cases s <;> simp only [Bool.xor_false, Bool.xor_true, Bool.not_false, Bool.not_true] at * <;>
      omega

/-- Adding all the unnormalized leaves recovers 2^k times the data. -/
theorem reconstruction (axes : List (Axis α)) (f : α → Int) (x : α) :
    sectors (fun g => g x) axes false f + sectors (fun g => g x) axes true f =
    2^axes.length * f x := by
  apply sum_all axes (fun g => g x) 2
  intro r _ g
  simp [branch]
  omega

/-- Evaluate separately on either side of the selected mirror. -/
theorem selected_reconstruction (axes : List (Axis α))
    (hi : ∀ r ∈ axes, ∀ x, r.1 (r.1 x) = x) (hc : Commute axes)
    (b : Bool) (f : α → Int) (x : α) :
    2 * sectors (fun g => g x) axes b f =
    2^axes.length * branch (picked axes) b f x := by
  apply selected_split axes hi hc (fun g => g x) 2
  · intro t g
    cases t <;> simp [branch] <;> omega
  · intro r _ g
    simp [branch]
    omega

/-- All squared leaf norms at once, with arbitrary coordinate marks. -/
theorem total_energy (axes : List (Axis α)) (xs : List α)
    (hp : ∀ r ∈ axes, (xs.map r.1).Perm xs) (f : α → Int) :
    sectors (energy xs) axes false f + sectors (energy xs) axes true f =
    4^axes.length * energy xs f := by
  exact sum_all axes (energy xs) 4 (fun r h => energy_step xs r.1 (hp r h)) f

theorem neutral_energy (xs : List α) (t : Bool) (g : α → Int) :
    energy xs (branch id t g) = if t then 0 else 4 * energy xs g := by
  have hn : energy xs (branch id true g) = 0 := by
    induction xs with
    | nil => simp [energy]
    | cons x xs ih =>
      simp [energy, branch] at *
      exact ih
  have h := energy_step xs id (by simp) g
  cases t <;> simp only [Bool.false_eq_true, ↓reduceIte] <;> omega

/-- Four times the sum over sectors of odd selected parity equals the
    squared mirror defect multiplied by 4^k. -/
theorem mirror_defect (axes : List (Axis α)) (xs : List α)
    (hi : ∀ r ∈ axes, ∀ x, r.1 (r.1 x) = x) (hc : Commute axes)
    (hp : ∀ r ∈ axes, (xs.map r.1).Perm xs) (f : α → Int) :
    4 * sectors (energy xs) axes true f =
    4^axes.length * energy xs (fun x => f x - f (picked axes x)) := by
  exact selected_split axes hi hc (energy xs) 4 (neutral_energy xs)
    (fun r h => energy_step xs r.1 (hp r h)) true f


/-- For the interval 6,...,25 modulo 30, the midpoint parameter is 31. -/
def flip2 (n : Nat) := (n + 15) % 30
def flip3 (n : Nat) := (11 * n + 10) % 30
def flip5 (n : Nat) := (19 * n + 6) % 30

def visits (n : Nat) : Int := if 6 ≤ n ∧ n ≤ 25 then 1 else 0

theorem legendre_actions (n : Nat) :
    flip2 n % 2 = (1 + n) % 2 ∧ flip2 n % 15 = n % 15 ∧
    (flip3 n + n) % 3 = 1 ∧ flip3 n % 10 = n % 10 ∧
    (flip5 n + n) % 5 = 1 ∧ flip5 n % 6 = n % 6 ∧
    (flip2 (flip3 (flip5 n)) + n) % 30 = 1 := by
  unfold flip2 flip3 flip5
  omega

theorem legendre_defects :
    let xs := List.range 30
    energy xs visits = 20 ∧
    energy xs (branch flip2 true visits) = 20 ∧
    energy xs (branch flip3 true visits) = 12 ∧
    energy xs (branch flip5 true visits) = 16 := by
  decide

/-- Each squared norm with three unnormalized splits is scaled by 64. -/
def component (b₂ b₃ b₅ : Bool) : Int :=
  energy (List.range 30)
    (branch flip5 b₅ (branch flip3 b₃ (branch flip2 b₂ visits)))

theorem legendre_parities :
    component false false false = 64 * 14 ∧
    component true  true  false = 64 * 2 ∧
    component true  false true  = 64 * 3 ∧
    component false true  true  = 64 ∧
    component false false true  = 0 ∧
    component false true  false = 0 ∧
    component true  false false = 0 ∧
    component true  true  true  = 0 := by
  decide

end Primorial.Parity

#print axioms Primorial.Parity.branch_sign
#print axioms Primorial.Parity.branches_commute
#print axioms Primorial.Parity.same_axis
#print axioms Primorial.Parity.sum_perm
#print axioms Primorial.Parity.orthogonal
#print axioms Primorial.Parity.parallelogram
#print axioms Primorial.Parity.energy_step
#print axioms Primorial.Parity.picked_commutes
#print axioms Primorial.Parity.pull_test
#print axioms Primorial.Parity.selected_split
#print axioms Primorial.Parity.sum_all
#print axioms Primorial.Parity.reconstruction
#print axioms Primorial.Parity.selected_reconstruction
#print axioms Primorial.Parity.total_energy
#print axioms Primorial.Parity.neutral_energy
#print axioms Primorial.Parity.mirror_defect
#print axioms Primorial.Parity.legendre_actions
#print axioms Primorial.Parity.legendre_defects
#print axioms Primorial.Parity.legendre_parities
