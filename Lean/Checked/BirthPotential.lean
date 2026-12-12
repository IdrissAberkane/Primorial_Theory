import Std

/-! Chapter 9. Ordered lists retain address multiplicity. Every transition
ends at a V, with zero or more forced horizontal steps in front of it. -/
namespace Primorial.BirthPotential

variable {α : Type}

def credit (f : α → Nat) : Option α → Nat
  | none => 0
  | some b => f b

def block (V : α → α) (X : α → Option α) : Nat → α → List α
  | 0, _ => []
  | i+1, a => V a :: match X a with
    | none => []
    | some b => block V X i b

def mass (f : α → Nat) (xs : List α) := (xs.map f).sum

def gen (F : α → List α) : Nat → α → List α
  | 0, a => [a]
  | t+1, a => (gen F t a).flatMap F

variable {V : α → α} {X : α → Option α} {f : α → Nat}
  {F : α → List α} {m R p q : Nat}

theorem mass_cons (a : α) (xs : List α) :
    mass f (a :: xs) = f a + mass f xs := by simp [mass]

theorem mass_append (xs ys : List α) :
    mass f (xs ++ ys) = mass f xs + mass f ys := by simp [mass]

theorem mass_bound (upper : ∀ a, f a ≤ R) (xs : List α) :
    mass f xs ≤ R * xs.length := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih =>
    rw [mass_cons, List.length_cons, Nat.mul_succ]
    have := upper a
    omega

theorem credit_mono {g h : α → Nat} (le : ∀ a, g a ≤ h a) (o : Option α) :
    credit g o ≤ credit h o := by
  cases o with
  | none => exact Nat.le_refl 0
  | some a => exact le a

theorem block_mass (i : Nat) (a : α) :
    mass f (block V X (i+1) a) =
      f (V a) + credit (fun b => mass f (block V X i b)) (X a) := by
  cases e : X a <;> simp [block, mass, e, credit]

theorem lower_table (g : Nat → α → Nat) (h0 : ∀ a, g 0 a = 0)
    (step : ∀ i a, g (i+1) a ≤ f (V a) + credit (g i) (X a)) (i : Nat) (a : α) :
    g i a ≤ mass f (block V X i a) := by
  induction i generalizing a with
  | zero => simp [h0]
  | succ i ih =>
    rw [block_mass]
    exact Nat.le_trans (step i a) (Nat.add_le_add_left (credit_mono ih (X a)) _)

theorem stopped_or_long (lo : ∀ a, m ≤ f a)
    (step : ∀ a, p*f a ≤ q*f (V a) + p*credit f (X a)) (i : Nat) (a : α) :
    p*f a ≤ q*mass f (block V X i a) ∨ i*m ≤ mass f (block V X i a) := by
  induction i generalizing a with
  | zero => right; simp
  | succ i ih =>
    rw [block_mass, Nat.mul_add, Nat.succ_mul]
    have h := step a
    cases e : X a with
    | none =>
      left
      simp [e, credit] at h ⊢
      exact h
    | some b =>
      simp only [e, credit] at h ⊢
      rcases ih b with h' | h'
      · left; omega
      · right
        have := lo (V a)
        omega

theorem stop_bound (lo : ∀ a, m ≤ f a) (hi : ∀ a, f a ≤ R)
    (step : ∀ a, p*f a ≤ q*f (V a) + p*credit f (X a))
    (i : Nat) (cap : p*R ≤ q*(i*m)) (a : α) :
    p*f a ≤ q*mass f (block V X i a) := by
  rcases stopped_or_long lo step i a with h | h
  · exact h
  · exact Nat.le_trans (Nat.mul_le_mul_left p (hi a)) (Nat.le_trans cap (Nat.mul_le_mul_left q h))

theorem transport (step : ∀ a, p*f a ≤ q*mass f (F a)) (xs : List α) :
    p*mass f xs ≤ q*mass f (xs.flatMap F) := by
  induction xs with
  | nil => simp [mass]
  | cons a xs ih =>
    rw [List.flatMap_cons, mass_append, mass_cons, Nat.mul_add, Nat.mul_add]
    exact Nat.add_le_add (step a) ih

theorem iterate (step : ∀ a, p*f a ≤ q*mass f (F a)) (t : Nat) (a : α) :
    p^t * f a ≤ q^t * mass f (gen F t a) := by
  induction t with
  | zero => simp [gen, mass]
  | succ t ih =>
    have h := Nat.mul_le_mul_left (q^t) (transport step (gen F t a))
    rw [gen, Nat.pow_succ, Nat.pow_succ]
    calc
      _ = p * (p^t * f a) := by ac_rfl
      _ ≤ p * (q^t * mass f (gen F t a)) := Nat.mul_le_mul_left p ih
      _ = q^t * (p * mass f (gen F t a)) := by ac_rfl
      _ ≤ _ := by rw [Nat.mul_assoc (q^t) q]; exact h

theorem capacity (hi : ∀ a, f a ≤ R) (step : ∀ a, p*f a ≤ q*mass f (F a))
    (t : Nat) (a : α) :
    p^t * f a ≤ q^t * (R * (gen F t a).length) :=
  Nat.le_trans (iterate step t a) (Nat.mul_le_mul_left _ (mass_bound hi _))

theorem short_bound (g : Nat → α → Nat) (h0 : ∀ a, g 0 a = 0)
    (step : ∀ i a, g (i+1) a ≤ f (V a) + credit (g i) (X a))
    (cap : ∀ a, 29*f a ≤ 10*g 19 a) (a : α) :
    29*f a ≤ 10*mass f (block V X 19 a) :=
  Nat.le_trans (cap a) (Nat.mul_le_mul_left 10 (lower_table g h0 step 19 a))

theorem large_count (g : Nat → α → Nat) (h0 : ∀ a, g 0 a = 0)
    (step : ∀ i a, g (i+1) a ≤ f (V a) + credit (g i) (X a))
    (cap : ∀ a, 29*f a ≤ 10*g 19 a) (hi : ∀ a, f a ≤ 46512)
    (t : Nat) (a : α) :
    29^t * f a ≤ 10^t * (46512 * (gen (block V X 19) t a).length) :=
  capacity hi (short_bound g h0 step cap) t a

theorem constants :
    29*46512 ≤ 10*(62*2208) ∧ 46512 < 22*2208 ∧ 46512 < 7*6740 := by decide

/-! Full hand certificate in the positive half-coordinate. -/
def vert (u : Nat) := 4*u-1
def horiz (u : Nat) : Option Nat :=
  if u % 3 = 0 then some (2*u/3)
  else if u % 3 = 1 then some ((4*u-1)/3) else none

def tab (u : Nat) : Nat := [90,138,48,69,108,61,135,109,48][u%9]?.getD 0

theorem bounds (u : Nat) : 48 ≤ tab u ∧ tab u ≤ 138 := by
  have t : ∀ j : Fin 9, 48 ≤ tab j.val ∧ tab j.val ≤ 138 := by decide
  simpa [tab] using t ⟨u%9, Nat.mod_lt _ (by decide)⟩

theorem vperiod (u : Nat) (hu : 1 ≤ u) : tab (vert (u+27)) = tab (vert u) := by
  have h : (4*(u+27)-1)%9 = (4*u-1)%9 := by omega
  simp [tab, vert, h]

theorem xperiod (u : Nat) : credit tab (horiz (u+27)) = credit tab (horiz u) := by
  unfold horiz
  have h₀ : (u+27)%3 = u%3 := by omega
  have h₁ : (2*(u+27)/3)%9 = (2*u/3)%9 := by
    have e : 2*(u+27)/3 = 2*u/3 + 18 := by omega
    rw [e]
    omega
  rw [h₀]
  split
  · simp [credit, tab, h₁]
  · split
    · have h₂ : ((4*(u+27)-1)/3)%9 = ((4*u-1)/3)%9 := by
        have e : (4*(u+27)-1)/3 = (4*u-1)/3 + 36 := by omega
        rw [e]
        omega
      simp [credit, tab, h₂]
    · rfl

theorem local9 (u : Nat) : 9*tab u ≤ 4*tab (vert u) + 9*credit tab (horiz u) := by
  by_cases h : u ≤ 27
  · have t : ∀ j : Fin 28, 9*tab j.val ≤ 4*tab (vert j.val) +
        9*credit tab (horiz j.val) := by decide
    exact t ⟨u, by omega⟩
  · have h' : u = (u-27)+27 := by omega
    have t := local9 (u-27)
    have h'' : tab ((u-27)+27) = tab (u-27) := by
      have e : ((u-27)+27)%9 = (u-27)%9 := by omega
      simp [tab, e]
    rw [h', h'', vperiod _ (by omega), xperiod]
    exact t
termination_by u

theorem small_count (t : Nat) :
    9^t * 69 ≤ 4^t * (138 * (gen (block vert horiz 7) t 3).length) :=
  capacity (fun a => (bounds a).2)
    (stop_bound (fun a => (bounds a).1) (fun a => (bounds a).2)
      local9 7 (by decide)) t 3

#print axioms mass_cons
#print axioms mass_append
#print axioms mass_bound
#print axioms credit_mono
#print axioms block_mass
#print axioms lower_table
#print axioms stopped_or_long
#print axioms stop_bound
#print axioms transport
#print axioms iterate
#print axioms capacity
#print axioms short_bound
#print axioms large_count
#print axioms constants
#print axioms bounds
#print axioms vperiod
#print axioms xperiod
#print axioms local9
#print axioms small_count

end Primorial.BirthPotential
