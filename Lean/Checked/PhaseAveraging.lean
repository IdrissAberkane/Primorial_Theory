import Std

/-! Chapter 10, (13)–(20). Rational weights and finite sums.
The real logarithm identities and their derivatives are proved in the chapter. -/
namespace Primorial.PhaseAveraging

variable {α : Type}

def total (xs : List α) (f : α → Rat) : Rat := (xs.map f).sum

theorem total_cons (x : α) (xs : List α) (f : α → Rat) :
    total (x :: xs) f = f x + total xs f := by simp [total]

theorem total_zero (xs : List α) (f : α → Rat) (h : ∀ x ∈ xs, f x = 0) :
    total xs f = 0 := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    rw [total_cons, h x (by simp), Rat.zero_add]
    exact ih fun t ht => h t (by simp [ht])

theorem scaled (xs : List α) (f : α → Rat) (a : Rat) :
    total xs (fun x => a * f x) = a * total xs f := by
  induction xs with
  | nil => exact (Rat.mul_zero a).symm
  | cons x xs ih => rw [total_cons, total_cons, ih, Rat.mul_add]

theorem permuted {xs ys : List α} (h : xs.Perm ys) (f : α → Rat) :
    total xs f = total ys f := by
  induction h with
  | nil => rfl
  | cons x _ ih => rw [total_cons, total_cons, ih]
  | swap x y xs => simp only [total_cons]; grind
  | trans _ _ ih ih' => exact ih.trans ih'

theorem backward (p r k u v : Rat) (hu : u ≠ 0) (hv : v ≠ 0) :
    p*k/u = r*k/v ↔ p*k*v = r*k*u := by
  constructor
  · intro h
    calc
      _ = p*k/u*u*v := by rw [Rat.div_mul_cancel hu]
      _ = r*k/v*v*u := by rw [h]; grind
      _ = _ := by rw [Rat.div_mul_cancel hv]
  · intro h
    have e : (p*k/u-r*k/v)*u*v = 0 := by
      have a : p*k/u*u = p*k := Rat.div_mul_cancel hu
      have b : r*k/v*v = r*k := Rat.div_mul_cancel hv
      grind
    grind

theorem reset_mass (xs : List α) (r : α → Rat) (p : Rat) (h : total xs r ≠ 0) :
    total xs (fun x => p / total xs r * r x) = p := by
  rw [scaled, Rat.div_mul_cancel h]

theorem twice (xs : List α) (r : α → Rat) (p : Rat) (h : total xs r ≠ 0) (x : α) :
    total xs (fun y => p / total xs r * r y) / total xs r * r x =
    p / total xs r * r x := by rw [reset_mass xs r p h]

theorem fibre_term (xs : List α) (p q : α → Rat) (h : total xs p = total xs q)
    (c : Rat) : total xs (fun x => c * p x) = total xs (fun x => c * q x) := by
  rw [scaled, scaled, h]

theorem pooled (xs : List α) (w p : α → Rat) (c : Rat) :
    total xs (fun i => w i * (p i * c)) = total xs (fun i => w i * p i) * c := by
  induction xs with
  | nil => exact (Rat.zero_mul c).symm
  | cons i xs ih => rw [total_cons, total_cons, ih]; grind

theorem pooled_gap (xs : List α) (w p q : α → Rat) (c : Rat) :
    total xs (fun i => w i * (p i * (q i-c))) =
    total xs (fun i => w i * (p i * q i)) - total xs (fun i => w i * p i) * c := by
  induction xs with
  | nil => change 0 = 0 - 0 * c; grind
  | cons i xs ih => rw [total_cons, total_cons, total_cons, ih]; grind

def moment (a : Rat → Rat) (xs : List Rat) (n : Nat) : Rat :=
  total xs (fun x => a x * x^n)

theorem moment_step (a : Rat → Rat) (x : Rat) (xs : List Rat) (n : Nat) :
    moment a (x :: xs) n = a x * x^n + moment a xs n := total_cons _ _ _

theorem shift (a : Rat → Rat) (xs : List Rat) (b : Rat) (n : Nat) :
    moment (fun x => (x-b)*a x) xs n =
    moment a xs (n+1) - b * moment a xs n := by
  induction xs with
  | nil => change 0 = 0 - b * 0; grind
  | cons x xs ih =>
    rw [moment_step, moment_step, moment_step, ih, Rat.pow_succ]
    grind

theorem remove (a : Rat → Rat) (xs : List Rat) (b : Rat)
    (h : ∀ n < (b :: xs).length, moment a (b :: xs) n = 0) :
    ∀ n < xs.length, moment (fun x => (x-b)*a x) xs n = 0 := by
  intro n hn
  have e := h n (by simp; omega)
  have f := h (n+1) (by simp [hn])
  rw [moment_step] at e
  rw [moment_step, Rat.pow_succ] at f
  rw [shift]
  grind

theorem separation (xs : List Rat) (a : Rat → Rat) (d : xs.Nodup)
    (h : ∀ n < xs.length, moment a xs n = 0) :
    ∀ x ∈ xs, a x = 0 := by
  induction xs generalizing a with
  | nil => simp
  | cons b xs ih =>
    obtain ⟨hb,dxs⟩ := List.nodup_cons.mp d
    have z := ih (fun x => (x-b)*a x) dxs (remove a xs b h)
    have tail : ∀ x ∈ xs, a x = 0 := by
      intro x hx
      have e : x-b ≠ 0 := by grind
      exact (Rat.mul_eq_zero.mp (z x hx)).resolve_left e
    have m : moment a xs 0 = 0 :=
      total_zero xs _ (by intro x hx; rw [tail x hx, Rat.zero_mul])
    have e := h 0 (by simp)
    rw [moment_step, m, Rat.add_zero, Rat.pow_zero, Rat.mul_one] at e
    intro x hx
    rcases List.mem_cons.mp hx with he|ht
    · exact he.symm ▸ e
    · exact tail x ht

end Primorial.PhaseAveraging

#print axioms Primorial.PhaseAveraging.total_cons
#print axioms Primorial.PhaseAveraging.total_zero
#print axioms Primorial.PhaseAveraging.scaled
#print axioms Primorial.PhaseAveraging.permuted
#print axioms Primorial.PhaseAveraging.backward
#print axioms Primorial.PhaseAveraging.reset_mass
#print axioms Primorial.PhaseAveraging.twice
#print axioms Primorial.PhaseAveraging.fibre_term
#print axioms Primorial.PhaseAveraging.pooled
#print axioms Primorial.PhaseAveraging.pooled_gap
#print axioms Primorial.PhaseAveraging.moment_step
#print axioms Primorial.PhaseAveraging.shift
#print axioms Primorial.PhaseAveraging.remove
#print axioms Primorial.PhaseAveraging.separation
