import Std

/-! CH05. Finite Fejér expansion and the ordered algebra in the discrepancy
estimate. Convolution inequalities and the kernel tail are explicit inputs. -/

namespace Primorial.Fejer

open Lean.Grind
attribute [local instance] Lean.Grind.Semiring.natCast

section Kernel

variable {A : Type} [CommRing A]

def total : Nat → (Nat → A) → A
  | 0, _ => 0
  | n+1, f => total n f + f n

theorem total_add (n : Nat) (f g : Nat → A) :
    total n (fun j => f j + g j) = total n f + total n g := by
  induction n with
  | zero => rw [total, total, total]; grind
  | succ n ih => rw [total, ih, total, total]; grind

theorem total_mul (n : Nat) (z : A) (f : Nat → A) :
    total n (fun j => f j * z) = total n f * z := by
  induction n with
  | zero => rw [total, total]; grind
  | succ n ih => rw [total, ih, total]; grind

def geometric (n : Nat) (z : A) := total n (fun j => z^j)

theorem geometric_step (n : Nat) (z : A) :
    geometric (n+1) z = 1 + geometric n z * z := by
  unfold geometric
  induction n with
  | zero => simp only [total, Semiring.pow_zero]; grind
  | succ n ih =>
    rw [total, Semiring.pow_succ]
    rw [total] at ih
    simp only [total]
    grind

theorem geometric_difference (n : Nat) (z : A) :
    (1-z)*geometric n z = 1-z^n := by
  have h := geometric_step n z
  unfold geometric at *
  rw [total] at h
  grind

/-- h=j+1. The last term has coefficient zero. -/
def side (n : Nat) (z : A) :=
  total n (fun j => ((n : A)-(j : A)-1) * z^(j+1))

theorem side_step (n : Nat) (z : A) :
    side (n+1) z = side n z + geometric n z * z := by
  have h : (fun j : Nat => (((n+1 : Nat) : A)-(j : A)-1) * z^(j+1)) =
      fun j : Nat => ((n : A)-(j : A)-1)*z^(j+1) + z^j*z := by
    funext j
    rw [Semiring.natCast_succ, Semiring.pow_succ]
    grind
  unfold side geometric
  rw [total, h, total_add, total_mul, Semiring.natCast_succ]
  grind

theorem triangular_expansion (H : Nat) (z w : A) (hu : z*w = 1) :
    geometric H z * geometric H w = (H : A) + side H z + side H w := by
  induction H with
  | zero =>
    simp only [geometric, side, total, Semiring.natCast_zero]
    grind
  | succ H ih =>
    rw [geometric_step, geometric_step, side_step, side_step, Semiring.natCast_succ]
    grind

theorem kernel_difference (H : Nat) (z w : A) :
    (1-z)*(1-w)*(geometric H z * geometric H w) = (1-z^H)*(1-w^H) := by
  rw [← geometric_difference, ← geometric_difference]
  grind

theorem kernel_origin (H : Nat) :
    geometric H (1 : A) * geometric H (1 : A) = (H : A)^2 := by
  have h : geometric H (1 : A) = (H : A) := by
    induction H with
    | zero => rw [geometric, total, Semiring.natCast_zero]
    | succ H ih => rw [geometric_step, ih, Semiring.natCast_succ]; grind
  rw [h]
  grind

theorem symmetric (H : Nat) (z w : A) :
    geometric H z * geometric H w = geometric H w * geometric H z := by grind

/-- Clearing a factor t in each integral of a single centred indicator.
In the complex application, the nonzero multiplier is 2πih. -/
theorem remove_ramp (t a b z : A) (ha : t*a = z-1) (hb : t*b = -1) :
    t*(a-b) = z := by grind

theorem clear_frequency (K : Nat) (t : A) (f z : Nat → A)
    (h : ∀ i < K, t*f i = z i) : t*total K f = total K z := by
  induction K with
  | zero => rw [total, total]; grind
  | succ K ih =>
    have hp := ih (fun i hi => h i (by omega))
    have ht := h K (by omega)
    simp only [total]
    grind

end Kernel

section Oscillation

variable {A : Type} [CommRing A] [LE A] [LT A] [Std.IsLinearOrder A]
    [Std.LawfulOrderLT A] [OrderedRing A]

theorem total_le (n : Nat) (f g : Nat → A) (h : ∀ i < n, f i ≤ g i) :
    total n f ≤ total n g := by
  induction n with
  | zero => simp only [total]; grind
  | succ n ih =>
    have hp := ih (fun i hi => h i (by omega))
    have ht := h n (by omega)
    simp only [total]
    grind

/-- Drop factors between zero and one from a sum of nonnegative paired
coefficient bounds. In the application a i = 1 - (i+1)/H. -/
theorem drop_weights (n : Nat) (a X : Nat → A)
    (ha : ∀ i < n, a i ≤ 1) (hx : ∀ i < n, 0 ≤ X i) :
    total n (fun i => a i * X i) ≤ total n X := by
  apply total_le
  intro i hi
  have h := OrderedRing.mul_le_mul_of_nonneg_right (ha i hi) (hx i hi)
  grind

/-- A monotone lifted count c, after subtraction of N times the abscissa. -/
theorem one_sided (N x t c₀ c₁ : A) (h : c₀ ≤ c₁) :
    (c₀-N*x)-N*t ≤ c₁-N*(x+t) := by
  grind

/-- An inequality for any two values U,V before taking the supremum.
This also covers a jump whose upper trace is only approached. -/
theorem shifted_pair (U V M m P Q μ B E α : A)
    (ha : 0 ≤ α) (he : 0 ≤ E)
    (hp : (1-α)*(U-8*E) + α*m ≤ P) (hq : Q ≤ (1-α)*(V+8*E) + α*M)
    (hu : P ≤ μ+B) (hl : μ-B ≤ Q) :
    (1-α)*(U-V) - α*(M-m) ≤ 2*B + 16*E := by
  have h := OrderedRing.mul_nonneg ha he
  grind

/-- M and m are the upper and lower extrema. E is N/H. P and Q denote
the convolutions at the shifts +4/H and -4/H. -/
theorem shifted_extrema (M m P Q μ B E α : A)
    (ha : 0 ≤ α) (he : 0 ≤ E)
    (hp : (1-α)*(M-8*E) + α*m ≤ P) (hq : Q ≤ (1-α)*(m+8*E) + α*M)
    (hu : P ≤ μ+B) (hl : μ-B ≤ Q) :
    (1-2*α)*(M-m) ≤ 2*B + 16*E := by
  have h := OrderedRing.mul_nonneg ha he
  grind

theorem tail_absorption (Ω α C : A) (ho : 0 ≤ Ω) (ht : 8*α ≤ 1)
    (h : (1-2*α)*Ω ≤ C) : 3*Ω ≤ 4*C := by
  have hm := OrderedRing.mul_le_mul_of_nonneg_right ht ho
  grind

theorem oscillation_bound (M m P Q μ B E α : A)
    (hor : m ≤ M) (ha : 0 ≤ α) (ht : 8*α ≤ 1) (he : 0 ≤ E)
    (hp : (1-α)*(M-8*E) + α*m ≤ P) (hq : Q ≤ (1-α)*(m+8*E) + α*M)
    (hu : P ≤ μ+B) (hl : μ-B ≤ Q) :
    3*(M-m) ≤ 8*B + 64*E := by
  have hb := shifted_extrema M m P Q μ B E α ha he hp hq hu hl
  have hs := tail_absorption (M-m) α (2*B+16*E) (by grind) ht hb
  grind

/-- The angular count in [a,b) is c₁-c₀. Both endpoints use the
same left trace, including when a or b is itself observed. -/
theorem sector_bound (a b N c₀ c₁ M m B E : A)
    (h₀ : m ≤ c₀-N*a ∧ c₀-N*a ≤ M)
    (h₁ : m ≤ c₁-N*b ∧ c₁-N*b ≤ M)
    (h : 3*(M-m) ≤ 8*B + 64*E) :
    -(8*B + 64*E) ≤ 3*((c₁-c₀)-N*(b-a)) ∧
    3*((c₁-c₀)-N*(b-a)) ≤ 8*B + 64*E := by
  grind

end Oscillation

#print axioms total_add
#print axioms total_mul
#print axioms geometric_step
#print axioms geometric_difference
#print axioms side_step
#print axioms triangular_expansion
#print axioms kernel_difference
#print axioms kernel_origin
#print axioms symmetric
#print axioms remove_ramp
#print axioms clear_frequency
#print axioms total_le
#print axioms drop_weights
#print axioms one_sided
#print axioms shifted_pair
#print axioms shifted_extrema
#print axioms tail_absorption
#print axioms oscillation_bound
#print axioms sector_bound

end Primorial.Fejer
