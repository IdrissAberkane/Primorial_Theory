import Std

/-! CH06. Positive row indices, with each free axis used at most once.
The algebra counts labelled vertices. Distinct prime axes in the manuscript
make the product labels injective by unique factorization. -/

namespace Primorial.DivisorFaces
open Lean.Grind

/-- Fixed included axes enter d. Fixed excluded axes are omitted. -/
def vertices : List Nat → Nat → List Nat
  | [], d => [d]
  | q :: F, d => vertices F d ++ vertices F (d*q)

theorem vertex_count (F : List Nat) (d : Nat) :
    (vertices F d).length = 2^F.length := by
  induction F generalizing d with
  | nil => rfl
  | cons q F ih =>
    rw [vertices, List.length_append, ih, ih, List.length_cons, Nat.pow_succ]
    omega

theorem base_vertex (F : List Nat) (d : Nat) : d ∈ vertices F d := by
  induction F with
  | nil => exact List.mem_cons_self
  | cons q F ih => exact List.mem_append_left _ ih

theorem divides_vertex (F : List Nat) (d z : Nat)
    (hz : z ∈ vertices F d) : d ∣ z := by
  induction F generalizing d with
  | nil =>
    simp [vertices] at hz
    exact hz ▸ Nat.dvd_refl d
  | cons q F ih =>
    rw [vertices, List.mem_append] at hz
    rcases hz with h|h
    · exact ih d h
    · exact Nat.dvd_trans (Nat.dvd_mul_right d q) (ih (d*q) h)

variable {A : Type} [CommRing A]

def total (f : Nat → A) : List Nat → A
  | [] => 0
  | z :: zs => f z + total f zs

theorem total_append (f : Nat → A) (u v : List Nat) :
    total f (u ++ v) = total f u + total f v := by
  induction u with
  | nil => rw [List.nil_append, total]; grind
  | cons x u ih => rw [List.cons_append, total, ih, total]; grind

/-- Two arbitrary weights per direction, including zero and unnormalized pairs. -/
def mass (a b f : Nat → A) : List Nat → Nat → A
  | [], d => f d
  | q :: F, d => a q * mass a b f F d + b q * mass a b f F (d*q)

def factors (a b w : Nat → A) : List Nat → A
  | [] => 1
  | q :: F => (a q + b q * w q) * factors a b w F

theorem free_sum (F : List Nat) (f : Nat → A) (d : Nat) :
    mass (fun _ => 1) (fun _ => 1) f F d = total f (vertices F d) := by
  induction F generalizing d with
  | nil => simp only [mass, vertices, total]; grind
  | cons q F ih => rw [mass, vertices, total_append, ih, ih]; grind

theorem mass_append (a b f : Nat → A) (F G : List Nat) (d : Nat) :
    mass a b f (F ++ G) d = mass a b (mass a b f G) F d := by
  induction F generalizing d with
  | nil => rfl
  | cons q F ih => simp only [List.cons_append, mass, ih]

theorem factors_append (a b w : Nat → A) (F G : List Nat) :
    factors a b w (F ++ G) = factors a b w F * factors a b w G := by
  induction F with
  | nil => rw [List.nil_append, factors]; grind
  | cons q F ih => simp only [List.cons_append, factors, ih]; grind

/-- The non-normalized independent product law evaluated on a multiplicative envelope. -/
theorem exact_product (a b w H : Nat → A) (F : List Nat) (d : Nat)
    (hd : 0 < d) (hq : ∀ q ∈ F, 0 < q)
    (step : ∀ q ∈ F, ∀ n : Nat, 0 < n → H (n*q) = H n * w q) :
    mass a b H F d = H d * factors a b w F := by
  induction F generalizing d with
  | nil => rw [mass, factors]; grind
  | cons q F ih =>
    have tail := fun r (hr : r ∈ F) => List.mem_cons_of_mem q hr
    have pos := fun r (hr : r ∈ F) => hq r (tail r hr)
    have mul := fun r (hr : r ∈ F) => step r (tail r hr)
    have h := step q List.mem_cons_self d hd
    rw [mass, factors, ih d hd pos mul,
        ih (d*q) (Nat.mul_pos hd (hq q List.mem_cons_self)) pos mul, h]
    grind

theorem total_weight (a b : Nat → A) (F : List Nat) (d : Nat) :
    mass a b (fun _ => 1) F d = factors a b (fun _ => 1) F := by
  induction F generalizing d with
  | nil => rfl
  | cons q F ih => rw [mass, factors, ih, ih]; grind

theorem forced_out (a b f : Nat → A) (F : List Nat) (d q : Nat)
    (ha : a q = 1) (hb : b q = 0) :
    mass a b f (q :: F) d = mass a b f F d := by
  rw [mass, ha, hb]; grind

theorem forced_in (a b f : Nat → A) (F : List Nat) (d q : Nat)
    (ha : a q = 0) (hb : b q = 1) :
    mass a b f (q :: F) d = mass a b f F (d*q) := by
  rw [mass, ha, hb]; grind

theorem second_envelope (H w : Nat → A) (n q : Nat)
    (h : H (n*q) = H n * w q) : H (n*q)^2 = H n ^ 2 * w q ^ 2 := by grind

/-- Inclusion probability p q d may use the decisions already encoded in d. -/
def adaptive (p : Nat → Nat → A) (f : Nat → A) : List Nat → Nat → A
  | [], d => f d
  | q :: F, d =>
    (1 - p q d) * adaptive p f F d + p q d * adaptive p f F (d*q)

theorem independent (b f : Nat → A) (F : List Nat) (d : Nat) :
    adaptive (fun q _ => b q) f F d = mass (fun q => 1-b q) b f F d := by
  induction F generalizing d with
  | nil => rfl
  | cons q F ih => rw [adaptive, mass, ih, ih]

theorem normalized (p : Nat → Nat → A) (F : List Nat) (d : Nat) :
    adaptive p (fun _ => 1) F d = 1 := by
  induction F generalizing d with
  | nil => rfl
  | cons q F ih => rw [adaptive, ih, ih]; grind

variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedRing A]

theorem mass_mono (a b f g : Nat → A) (F : List Nat) (d : Nat)
    (ab : ∀ q ∈ F, 0 ≤ a q ∧ 0 ≤ b q)
    (h : ∀ n ∈ vertices F d, f n ≤ g n) :
    mass a b f F d ≤ mass a b g F d := by
  induction F generalizing d with
  | nil => exact h d List.mem_cons_self
  | cons q F ih =>
    have tail := fun r (hr : r ∈ F) => ab r (List.mem_cons_of_mem q hr)
    have lo := ih d tail (fun n hn => h n (List.mem_append_left _ hn))
    have hi := ih (d*q) tail (fun n hn => h n (List.mem_append_right _ hn))
    exact OrderedAdd.add_le_add (OrderedRing.mul_le_mul_of_nonneg_left lo
      (ab q List.mem_cons_self).1) (OrderedRing.mul_le_mul_of_nonneg_left hi
      (ab q List.mem_cons_self).2)

theorem weighted_face (a b w H f : Nat → A) (F : List Nat) (d : Nat)
    (hd : 0 < d) (hq : ∀ q ∈ F, 0 < q)
    (ab : ∀ q ∈ F, 0 ≤ a q ∧ 0 ≤ b q)
    (step : ∀ q ∈ F, ∀ n : Nat, 0 < n → H (n*q) = H n * w q)
    (h : ∀ n ∈ vertices F d, f n ≤ H n) :
    mass a b f F d ≤ H d * factors a b w F := by
  rw [← exact_product a b w H F d hd hq step]
  exact mass_mono a b f H F d ab h

theorem uniform_face (w H f : Nat → A) (F : List Nat) (d : Nat)
    (hd : 0 < d) (hq : ∀ q ∈ F, 0 < q)
    (step : ∀ q ∈ F, ∀ n : Nat, 0 < n → H (n*q) = H n * w q)
    (h : ∀ n ∈ vertices F d, f n ≤ H n) :
    total f (vertices F d) ≤ H d * factors (fun _ => 1) (fun _ => 1) w F := by
  rw [← free_sum]
  have h1 : (0:A) < 1 := OrderedRing.zero_lt_one
  exact weighted_face _ _ w H f F d hd hq (by intros; constructor <;> grind) step h

theorem base_lower (f : Nat → A) (F : List Nat) (d : Nat) (h : ∀ n, 0 ≤ f n) :
    f d ≤ total f (vertices F d) := by
  induction F generalizing d with
  | nil => simp only [vertices, total]; grind
  | cons q F ih =>
    rw [vertices, total_append]
    have hx := ih d
    have hy := ih (d*q)
    have h0 := h (d*q)
    grind

theorem second_majorant (f H : Nat → A) (n : Nat) (h : 0 ≤ f n) (k : f n ≤ H n) :
    f n ^ 2 ≤ H n ^ 2 := by
  have hh := OrderedRing.mul_nonneg (show 0 ≤ H n - f n by grind)
    (show 0 ≤ H n + f n by grind)
  grind

theorem second_moment (a b w H f : Nat → A) (F : List Nat) (d : Nat)
    (hd : 0 < d) (hq : ∀ q ∈ F, 0 < q)
    (ab : ∀ q ∈ F, 0 ≤ a q ∧ 0 ≤ b q)
    (step : ∀ q ∈ F, ∀ n : Nat, 0 < n → H (n*q) = H n * w q)
    (h : ∀ n ∈ vertices F d, 0 ≤ f n ∧ f n ≤ H n) :
    mass a b (fun n => f n ^ 2) F d ≤ H d ^ 2 * factors a b (fun q => w q ^ 2) F := by
  exact weighted_face a b (fun q => w q ^ 2) (fun n => H n ^ 2) (fun n => f n ^ 2)
    F d hd hq ab (fun q hq n hn => second_envelope H w n q (step q hq n hn))
    (fun n hn => second_majorant f H n (h n hn).1 (h n hn).2)

theorem one_step (x y r p w B : A) (hp : r ≤ p) (h0 : 0 ≤ p) (h1 : p ≤ 1)
    (hw : w ≤ 1) (hb : 0 ≤ B) (hx : x ≤ B) (hy : y ≤ B*w) :
    (1-p)*x + p*y ≤ (1-r+r*w)*B := by
  have hL := OrderedRing.mul_le_mul_of_nonneg_left hx (show 0 ≤ 1-p by grind)
  have hR := OrderedRing.mul_le_mul_of_nonneg_left hy h0
  have hE := OrderedRing.mul_nonneg
    (OrderedRing.mul_nonneg (show 0 ≤ p-r by grind) (show 0 ≤ 1-w by grind)) hb
  grind

theorem factors_pos (r w : Nat → A) (F : List Nat)
    (hw : ∀ q ∈ F, 0 ≤ r q ∧ r q ≤ 1 ∧ 0 ≤ w q) :
    0 ≤ factors (fun q => 1-r q) r w F := by
  induction F with
  | nil =>
    rw [factors]
    have : (0:A) < 1 := OrderedRing.zero_lt_one
    grind
  | cons q F ih =>
    have h := hw q List.mem_cons_self
    have hh := OrderedRing.mul_nonneg h.1 h.2.2
    exact OrderedRing.mul_nonneg (show 0 ≤ 1-r q+r q*w q by grind)
      (ih (fun t ht => hw t (List.mem_cons_of_mem q ht)))

/-- Conditional inclusion probabilities may vary with the branch. -/
theorem adaptive_face (p : Nat → Nat → A) (r w H f : Nat → A) (F : List Nat) (d : Nat)
    (hd : 0 < d) (hq : ∀ q ∈ F, 0 < q)
    (hw : ∀ q ∈ F, 0 ≤ r q ∧ r q ≤ 1 ∧ 0 ≤ w q ∧ w q ≤ 1)
    (hp : ∀ q ∈ F, ∀ n : Nat, 0 < n → r q ≤ p q n ∧ p q n ≤ 1)
    (hH : ∀ n : Nat, 0 < n → 0 ≤ H n)
    (step : ∀ q ∈ F, ∀ n : Nat, 0 < n → H (n*q) = H n * w q)
    (h : ∀ n ∈ vertices F d, f n ≤ H n) :
    adaptive p f F d ≤ H d * factors (fun q => 1-r q) r w F := by
  induction F generalizing d with
  | nil => rw [adaptive, factors]; have hh := h d List.mem_cons_self; grind
  | cons q F ih =>
    have tail := fun u (hu : u ∈ F) => List.mem_cons_of_mem q hu
    have pos := fun u hu => hq u (tail u hu)
    have wt := fun u hu => hw u (tail u hu)
    have prob := fun u hu => hp u (tail u hu)
    have mult := fun u hu => step u (tail u hu)
    have lo := ih d hd pos wt prob mult (fun n hn => h n (List.mem_append_left _ hn))
    have hi := ih (d*q) (Nat.mul_pos hd (hq q List.mem_cons_self)) pos wt prob mult
      (fun n hn => h n (List.mem_append_right _ hn))
    have fp := factors_pos r w F (fun u hu => ⟨(wt u hu).1, (wt u hu).2.1, (wt u hu).2.2.1⟩)
    have pq := hp q List.mem_cons_self d hd
    have wq := hw q List.mem_cons_self
    rw [step q List.mem_cons_self d hd] at hi
    have bound := one_step _ _ (r q) (p q d) (w q) _ pq.1 (by grind) pq.2 wq.2.2.2
      (OrderedRing.mul_nonneg (hH d hd) fp) lo
      (show adaptive p f F (d*q) ≤ H d * factors (fun q => 1-r q) r w F * w q by grind)
    rw [adaptive, factors]
    grind

/-- Branchwise bounds for a tail event, with a threshold in the same units as f. -/
theorem threshold (a b w H f : Nat → A) (F : List Nat) (d : Nat) (τ : A)
    (hd : 0 < d) (hq : ∀ q ∈ F, 0 < q)
    (ab : ∀ q ∈ F, 0 ≤ a q ∧ 0 ≤ b q)
    (step : ∀ q ∈ F, ∀ n : Nat, 0 < n → H (n*q) = H n * w q)
    (h : ∀ n ∈ vertices F d, 0 ≤ f n ∧ f n ≤ H n)
    [DecidableRel (fun x y : A => x ≤ y)] :
    mass a b (fun n => if τ ≤ f n then τ else 0) F d ≤ H d * factors a b w F := by
  apply weighted_face a b w H _ F d hd hq ab step
  intro n hn
  have hc := h n hn
  split <;> grind

/-- Cleared observation with angular discrepancies in units of 1/6 on
the four vertices with d₀ = 5, free axes 2 and 3. -/
def exampleSix (n : Nat) : Int :=
  match n with
  | 5 => 6
  | 10 => 4
  | 15 => 3
  | 30 => 6
  | _ => 0

theorem example_mean :
    total exampleSix (vertices [2,3] 5) = 19 ∧
    total exampleSix (vertices [2] 15) > 2 * exampleSix 15 := by decide

#print axioms vertex_count
#print axioms base_vertex
#print axioms divides_vertex
#print axioms total_append
#print axioms free_sum
#print axioms mass_append
#print axioms factors_append
#print axioms exact_product
#print axioms total_weight
#print axioms forced_out
#print axioms forced_in
#print axioms second_envelope
#print axioms independent
#print axioms normalized
#print axioms mass_mono
#print axioms weighted_face
#print axioms uniform_face
#print axioms base_lower
#print axioms second_majorant
#print axioms second_moment
#print axioms one_step
#print axioms factors_pos
#print axioms adaptive_face
#print axioms threshold
#print axioms example_mean

end Primorial.DivisorFaces
