import Std

/-!
CH03. ACV ancestry in the coordinate u = (x+1)/2.
All words are chronological. Full ancestry retains C(1) = 1.
-/

namespace Primorial.Address

inductive Letter where
  | A | C | V
  deriving DecidableEq

open Letter

def Edge (b : Letter) (u y : Nat) : Prop :=
  0 < u ∧ 0 < y ∧
    match b with
    | A => 3*y = 2*u
    | C => 3*y+1 = 4*u
    | V => y+1 = 4*u

def peel (y : Nat) : Letter × Nat :=
  if y % 2 = 0 then (A, 3*y/2)
  else if y % 4 = 1 then (C, (3*y+1)/4)
  else (V, (y+1)/4)

theorem peel_edge {y : Nat} (hy : 0 < y) : Edge (peel y).1 (peel y).2 y := by
  unfold peel
  split
  · simp only [Edge]
    omega
  · split <;> simp only [Edge] <;> omega

theorem edge_peel {b : Letter} {u y : Nat} (h : Edge b u y) :
    peel y = (b, u) := by
  cases b <;> simp only [Edge] at h
  · simp [peel, show y % 2 = 0 by omega]
    omega
  · simp [peel, show y % 2 ≠ 0 by omega, show y % 4 = 1 by omega]
    omega
  · simp [peel, show y % 2 ≠ 0 by omega, show y % 4 ≠ 1 by omega]
    omega

theorem parent_unique {b c : Letter} {u v y : Nat}
    (h : Edge b u y) (k : Edge c v y) : b = c ∧ u = v := by
  exact Prod.mk.inj ((edge_peel h).symm.trans (edge_peel k))

theorem from_one {b : Letter} {y : Nat} (h : Edge b 1 y) :
    (b = C ∧ y = 1) ∨ (b = V ∧ y = 3) := by
  cases b <;> simp [Edge] at h ⊢ <;> omega

inductive Rooted : List Letter → Nat → Prop where
  | nil : Rooted [] 1
  | snoc {w b u y} : Rooted w u → Edge b u y → Rooted (w ++ [b]) y

def Reduced (w : List Letter) : Prop := w.head? ≠ some C

theorem reduced_prefix {w s : List Letter} (h : Reduced (w ++ s)) : Reduced w := by
  cases w
  · simp [Reduced]
  · exact h

theorem first_V {w : List Letter} {y : Nat} (p : Rooted w y) (r : Reduced w) :
    (w = [] ∧ y = 1) ∨ ∃ s, w = V :: s := by
  induction p with
  | nil => exact .inl ⟨rfl, rfl⟩
  | @snoc w b u y _ h ih =>
    rcases ih (reduced_prefix r) with ⟨rfl, rfl⟩ | ⟨s, rfl⟩
    · rcases from_one h with ⟨rfl, _⟩ | ⟨rfl, _⟩
      · exact absurd rfl r
      · exact .inr ⟨[], rfl⟩
    · exact .inr ⟨s ++ [b], rfl⟩

theorem root_empty {w : List Letter} {y : Nat} (p : Rooted w y)
    (r : Reduced w) (hy : y = 1) : w = [] := by
  induction p with
  | nil => rfl
  | @snoc w b u y _ h ih =>
    subst y
    obtain ⟨rfl, rfl⟩ := parent_unique h (show Edge C 1 1 by simp [Edge])
    have hw := ih (reduced_prefix r) rfl
    subst w
    exact absurd rfl r

theorem reduced_unique {w s : List Letter} {y : Nat}
    (p : Rooted w y) (r : Reduced w) (q : Rooted s y) (t : Reduced s) : w = s := by
  induction p generalizing s with
  | nil => exact (root_empty q t rfl).symm
  | @snoc w b u y p h ih =>
    cases q with
    | nil => exact root_empty (.snoc p h) r rfl
    | @snoc s c v _ q k =>
      obtain ⟨rfl, rfl⟩ := parent_unique h k
      rw [ih (reduced_prefix r) q (reduced_prefix t)]

theorem empty_end {w : List Letter} {y : Nat} (p : Rooted w y) (h : w = []) : y = 1 := by
  cases p
  · rfl
  · simp at h

theorem strip {w : List Letter} {y : Nat} (p : Rooted w y) :
    ∃ n s, w = List.replicate n C ++ s ∧ Rooted s y ∧ Reduced s := by
  induction p with
  | nil => exact ⟨0, [], rfl, .nil, by simp [Reduced]⟩
  | @snoc w b u y _ h ih =>
    obtain ⟨n, s, rfl, q, t⟩ := ih
    cases s with
    | nil =>
      obtain rfl := empty_end q rfl
      rcases from_one h with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
      · exact ⟨n+1, [], by simp [List.replicate_succ'], .nil, by simp [Reduced]⟩
      · exact ⟨n, [V], by simp, .snoc .nil h, by simp [Reduced]⟩
    | cons a s =>
      exact ⟨n, (a::s) ++ [b], List.append_assoc .., .snoc q h, t⟩

-- Block b t u y means that u reaches y by one horizontal letter b then t letters V.
inductive Block : Letter → Nat → Nat → Nat → Prop where
  | start {b u y} : b ≠ V → Edge b u y → Block b 0 u y
  | snocV {b t u v y} : Block b t u v → Edge V v y → Block b (t+1) u y

def odd (u : Nat) := 2*u-1

def cost (b : Letter) := if b = A then 1 else 2

def ExactTwos (n e : Nat) : Prop := 2^e ∣ n ∧ ¬2^(e+1) ∣ n

theorem block_exists {y : Nat} (hy : 0 < y) : ∃ b t u, Block b t u y := by
  induction y using Nat.strongRecOn with
  | ind y ih =>
    have h := peel_edge hy
    cases hb : (peel y).1 with
    | A => rw [hb] at h; exact ⟨A, 0, _, .start (by decide) h⟩
    | C => rw [hb] at h; exact ⟨C, 0, _, .start (by decide) h⟩
    | V =>
      rw [hb] at h
      have he := h
      simp only [Edge] at he
      obtain ⟨b, t, u, p⟩ := ih (peel y).2 (by omega) he.1
      exact ⟨b, t+1, u, .snocV p h⟩

theorem block_equation {b : Letter} {t u y : Nat} (p : Block b t u y) :
    b ≠ V ∧ 0 < u ∧ 0 < y ∧
    3*odd y+1 = 2^(2*t + cost b) * odd u := by
  induction p with
  | start hb h =>
    cases b <;> simp [Edge, odd, cost] at hb h ⊢ <;> omega
  | @snocV t u v y _ h ih =>
    obtain ⟨hb, hu, hv, he⟩ := ih
    refine ⟨hb, hu, h.2.1, ?_⟩
    rw [show 2*(t+1)+cost b = 2+(2*t+cost b) by omega, Nat.pow_add, Nat.mul_assoc, ← he]
    simp only [Edge] at h
    unfold odd
    omega

theorem valuation {n e u : Nat} (hu : 0 < u) (h : n = 2^e * odd u) :
    ExactTwos n e := by
  refine ⟨⟨odd u, h⟩, ?_⟩
  rintro ⟨k, hk⟩
  rw [h, Nat.pow_succ, Nat.mul_assoc] at hk
  have := Nat.mul_left_cancel (Nat.pow_pos (by decide : 0 < 2)) hk
  unfold odd at this
  omega

theorem exact_unique {n i j : Nat} (h : ExactTwos n i) (k : ExactTwos n j) : i = j := by
  match Nat.lt_trichotomy i j with
  | .inl hij => exact absurd (Nat.dvd_trans (Nat.pow_dvd_pow 2 hij) k.1) h.2
  | .inr (.inl e) => exact e
  | .inr (.inr hji) => exact absurd (Nat.dvd_trans (Nat.pow_dvd_pow 2 hji) h.1) k.2

theorem block_cost {b : Letter} {t u y : Nat} (p : Block b t u y) :
    ExactTwos (3*odd y+1) (2*t + cost b) := by
  obtain ⟨_, hu, _, h⟩ := block_equation p
  exact valuation hu h

theorem decomposition_unique {u v i j n : Nat} (hu : 0 < u) (hv : 0 < v)
    (h : n = 2^i * odd u) (k : n = 2^j * odd v) : i = j ∧ u = v := by
  obtain rfl := exact_unique (valuation hu h) (valuation hv k)
  have he := Nat.mul_left_cancel (Nat.pow_pos (by decide : 0 < 2)) (h.symm.trans k)
  unfold odd at he
  exact ⟨rfl, by omega⟩

theorem block_iff {b : Letter} {t u y : Nat} :
    Block b t u y ↔ b ≠ V ∧ 0 < u ∧ 0 < y ∧
      3*odd y+1 = 2^(2*t + cost b) * odd u := by
  refine ⟨block_equation, ?_⟩
  rintro ⟨hb, hu, hy, he⟩
  obtain ⟨c, s, v, p⟩ := block_exists hy
  obtain ⟨hc, hv, _, hf⟩ := block_equation p
  obtain ⟨hh, rfl⟩ := decomposition_unique hu hv he hf
  have H : b = c ∧ t = s := by
    cases b <;> cases c <;> simp [cost] at hb hc hh ⊢ <;> omega
  obtain ⟨rfl, rfl⟩ := H
  exact p

theorem block_unique {b c : Letter} {t s u v y : Nat}
    (p : Block b t u y) (q : Block c s v y) : b = c ∧ t = s ∧ u = v := by
  obtain ⟨hb, hu, _, he⟩ := block_equation p
  obtain ⟨hc, hv, _, hf⟩ := block_equation q
  obtain ⟨hh, rfl⟩ := decomposition_unique hu hv he hf
  cases b <;> cases c <;> simp [cost] at hb hc hh ⊢ <;> omega

theorem extend {b : Letter} {t u y : Nat} {w : List Letter}
    (p : Block b t u y) (q : Rooted w u) :
    Rooted (w ++ b :: List.replicate t V) y := by
  induction p with
  | start _ h => exact .snoc q h
  | snocV _ h ih =>
    rw [List.replicate_succ', ← List.cons_append, ← List.append_assoc]
    exact .snoc (ih q) h

-- A reverse accelerated step from the odd point 2y−1 to the odd point 2u−1.
def Step (y u : Nat) : Prop :=
  0 < y ∧ 0 < u ∧ ∃ e : Nat, 3*odd y+1 = 2^e * odd u

theorem step_iff {u y : Nat} : Step y u ↔ ∃ b t, Block b t u y := by
  constructor
  · rintro ⟨hy, hu, _, h⟩
    obtain ⟨b, t, v, p⟩ := block_exists hy
    obtain ⟨_, hv, _, k⟩ := block_equation p
    obtain ⟨_, rfl⟩ := decomposition_unique hu hv h k
    exact ⟨b, t, p⟩
  · rintro ⟨b, t, p⟩
    obtain ⟨_, hu, hy, h⟩ := block_equation p
    exact ⟨hy, hu, _, h⟩

inductive HitsOne : Nat → Prop where
  | root : HitsOne 1
  | step {y u} : Step y u → HitsOne u → HitsOne y

theorem rooted_hits {w : List Letter} {y : Nat} (p : Rooted w y) : HitsOne y := by
  induction p with
  | nil => exact .root
  | @snoc w b u y _ h ih =>
    by_cases hb : b = V
    · subst b
      cases ih with
      | root =>
        have p : Block C 0 1 1 := .start (by decide) (by simp [Edge])
        exact .step (step_iff.mpr ⟨C, 1, .snocV p h⟩) .root
      | step s done =>
        obtain ⟨c, t, p⟩ := step_iff.mp s
        exact .step (step_iff.mpr ⟨c, t+1, .snocV p h⟩) done
    · exact .step (step_iff.mpr ⟨b, 0, .start hb h⟩) ih

theorem reaches_iff {y : Nat} : (∃ w, Rooted w y ∧ Reduced w) ↔ HitsOne y := by
  constructor
  · rintro ⟨w, p, _⟩
    exact rooted_hits p
  · intro h
    induction h with
    | root => exact ⟨[], .nil, by simp [Reduced]⟩
    | step s _ ih =>
      obtain ⟨b, t, p⟩ := step_iff.mp s
      obtain ⟨w, q, _⟩ := ih
      obtain ⟨_, v, _, z, hz⟩ := strip (extend p q)
      exact ⟨v, z, hz⟩

-- First hit of 1 after n accelerated steps using e factors of 2 in total.
inductive FirstHit : Nat → Nat → Nat → Prop where
  | root : FirstHit 1 0 0
  | step {y u k n e : Nat} :
      y ≠ 1 → 0 < y → 0 < u → 3*odd y+1 = 2^k * odd u →
      FirstHit u n e → FirstHit y (n+1) (k+e)

theorem hit_unique {y n e m f : Nat} (p : FirstHit y n e) (q : FirstHit y m f) :
    n = m ∧ e = f := by
  induction p generalizing m f with
  | root =>
    cases q with
    | root => exact ⟨rfl, rfl⟩
    | step hn => exact absurd rfl hn
  | step hn _ hu h _ ih =>
    cases q with
    | root => exact absurd rfl hn
    | step _ _ hv k q =>
      obtain ⟨rfl, rfl⟩ := decomposition_unique hu hv h k
      obtain ⟨rfl, rfl⟩ := ih q
      exact ⟨rfl, rfl⟩

theorem hit_vertical {u y n e : Nat} (h : Edge V u y) (p : FirstHit u (n+1) e) :
    FirstHit y (n+1) (e+2) := by
  cases p with
  | @step _ v k n f _ hu hv he q =>
    simp only [Edge] at h
    rw [show k+f+2 = 2+k+f by omega]
    refine .step (by omega) h.2.1 hv ?_ q
    rw [Nat.pow_add, Nat.mul_assoc, ← he]
    unfold odd
    omega

def horizontal (w : List Letter) := w.countP (· != V)

def expense (w : List Letter) := (w.map cost).sum

theorem first_hit {w : List Letter} {y : Nat}
    (p : Rooted w y) (r : Reduced w) (hw : w ≠ []) :
    FirstHit y (horizontal w + 1) (expense w + 2) := by
  induction p with
  | nil => exact absurd rfl hw
  | @snoc w b u y p h ih =>
    by_cases hw' : w = []
    · obtain rfl := empty_end p hw'
      subst w
      rcases from_one h with ⟨rfl, _⟩ | ⟨rfl, rfl⟩
      · exact absurd rfl r
      · exact FirstHit.step (k := 4) (by decide) (by decide) (by decide) rfl .root
    have q := ih (reduced_prefix r) hw'
    by_cases hb : b = V
    · subst b
      simpa [horizontal, expense, cost, List.countP_append, List.sum_append] using
        hit_vertical h q
    · have hy : y ≠ 1 := fun e => hw (root_empty (.snoc p h) r e)
      obtain ⟨_, hu, hp, he⟩ := block_equation (.start hb h)
      have H := FirstHit.step hy hp hu he q
      have ha : horizontal (w ++ [b]) = horizontal w + 1 := by
        simp [horizontal, List.countP_append, hb]
      have hd : expense (w ++ [b]) + 2 = 2*0 + cost b + (expense w + 2) := by
        simp only [expense, List.map_append, List.map_cons, List.map_nil, List.sum_append,
          List.sum_cons, List.sum_nil]
        omega
      rw [ha, hd]
      exact H

#print axioms peel_edge
#print axioms edge_peel
#print axioms parent_unique
#print axioms from_one
#print axioms reduced_prefix
#print axioms first_V
#print axioms root_empty
#print axioms reduced_unique
#print axioms empty_end
#print axioms strip
#print axioms block_exists
#print axioms block_equation
#print axioms valuation
#print axioms exact_unique
#print axioms block_cost
#print axioms decomposition_unique
#print axioms block_iff
#print axioms block_unique
#print axioms extend
#print axioms step_iff
#print axioms rooted_hits
#print axioms reaches_iff
#print axioms hit_unique
#print axioms hit_vertical
#print axioms first_hit

end Primorial.Address
