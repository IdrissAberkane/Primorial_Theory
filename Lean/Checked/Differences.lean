import Std

/-!
CH05 · Finite differencing on a product window.

All sums run from zero up to but excluding the indicated natural number.
Use rows with zero padding to retain the moving endpoints when shifting.
Pairs of ordered ring elements represent real and imaginary components.
-/

namespace Primorial.Differences
open Lean.Grind
attribute [local instance] Lean.Grind.Semiring.natCast

variable {A : Type} [CommRing A]

def total : Nat → (Nat → A) → A
  | 0, _ => 0
  | n+1, f => total n f + f n

theorem distribute (n : Nat) (f g : Nat → A) :
    total n (fun i => f i + g i) = total n f + total n g := by
  induction n with
  | zero => simp only [total]; grind
  | succ n ih => rw [total, total, total, ih]; grind

theorem scale (n : Nat) (b : A) (f : Nat → A) :
    total n (fun i => b * f i) = b * total n f := by
  induction n with
  | zero => simp only [total]; grind
  | succ n ih => rw [total, total, ih]; grind

theorem constant (n : Nat) (b : A) : total n (fun _ => b) = (n:A)*b := by
  induction n with
  | zero => rw [total, Semiring.natCast_zero]; grind
  | succ n ih => rw [total, ih, Semiring.natCast_succ]; grind

theorem transpose (n r : Nat) (f : Nat → Nat → A) :
    total n (fun i => total r (f i)) = total r (fun j => total n (fun i => f i j)) := by
  induction n with
  | zero => simp only [total, constant]; grind
  | succ n ih => simp only [total, distribute, ih]

theorem telescope (n : Nat) (f : Nat → A) :
    total n (fun i => f (i+1)) + f 0 = total n f + f n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [total, total]; grind

theorem no_boundary (n : Nat) (f : Nat → A) (h : f 0 = f n) :
    total n (fun i => f (i+1)) = total n f := by
  have ht := telescope n f
  grind

/-- Each gap d=1,...,r-1 is represented r-d times. The final weight is zero. -/
def triangle (r : Nat) (g : Nat → A) :=
  total r (fun i => total i (fun j => g (j+1)))

theorem multiplicity (r : Nat) (g : Nat → A) :
    triangle r g = total r (fun j => ((r:A) - (j:A) - 1) * g (j+1)) := by
  induction r with
  | zero => rfl
  | succ r ih =>
    have he (j : Nat) :
        (((r+1:Nat):A) - (j:A) - 1)*g (j+1) =
        ((r:A) - (j:A) - 1)*g (j+1) + g (j+1) := by
      rw [Semiring.natCast_succ]
      grind
    unfold triangle at *
    rw [total, ih, total]
    simp only [he, distribute]
    grind

def sliding (r : Nat) (f : Nat → A) (i : Nat) := total r (fun j => f (i+j))

theorem first_term (r : Nat) (f : Nat → A) (i : Nat) :
    sliding (r+1) f i = f i + sliding r f (i+1) := by
  have ht := telescope r (fun j => f (i+j))
  simp only [Nat.add_zero, ← Nat.add_assoc, Nat.add_right_comm i _ 1] at ht
  simp only [sliding, total]
  grind

def Padded (n r : Nat) (f : Nat → A) :=
  ∀ j, j+1 < r → f j = 0 ∧ f (n+j) = 0

theorem shorter {n r : Nat} {f : Nat → A} (h : Padded n (r+1) f) : Padded n r f :=
  fun i hi => h i (by omega)

theorem padded_edge {n r : Nat} {f : Nat → A} (h : Padded n (r+1) f) :
    sliding r f 0 = sliding r f n := by
  induction r with
  | zero => rfl
  | succ r ih =>
    have hh := h r (by omega)
    have hsub := ih (shorter h)
    simp only [sliding, total, Nat.zero_add] at *
    rw [hsub, hh.1, hh.2]

theorem copies {n r : Nat} {f : Nat → A} (h : Padded n r f) :
    total n (sliding r f) = (r:A)*total n f := by
  induction r with
  | zero => rw [show sliding 0 f = (fun _ => 0) from rfl, constant, Semiring.natCast_zero]; grind
  | succ r ih =>
    rw [show sliding (r+1) f = (fun i => f i + sliding r f (i+1)) from
          funext (first_term r f), distribute, no_boundary n _ (padded_edge h),
          ih (shorter h), Semiring.natCast_succ]
    grind

def correlate (n : Nat) (f : Nat → A) (d : Nat) := total n (fun i => f i * f (i+d))

theorem mixed_terms (n r : Nat) (f : Nat → A) :
    total n (fun i => f i * sliding r f (i+1)) =
      total r (fun j => correlate n f (j+1)) := by
  unfold sliding correlate
  simp only [← scale, Nat.add_assoc, Nat.add_comm 1]
  exact transpose n r (fun i j => f i * f (i+(j+1)))

theorem square_sum {n r : Nat} {f : Nat → A} (h : Padded n r f) :
    total n (fun i => (sliding r f i)^2) =
      (r:A) * correlate n f 0 + 2 * triangle r (correlate n f) := by
  induction r with
  | zero => simp only [triangle, sliding, total, constant, Semiring.natCast_zero]; grind
  | succ r ih =>
    have hs := no_boundary n (fun i => (sliding r f i)^2) (by rw [padded_edge h])
    have he (i : Nat) : (sliding (r+1) f i)^2 =
        f i * f (i+0) + (sliding r f (i+1))^2 + 2 * (f i * sliding r f (i+1)) := by
      rw [first_term, Nat.add_zero]
      grind
    have hc : total n (fun i => f i * f (i+0)) = correlate n f 0 := rfl
    have hp : triangle (r+1) (correlate n f) = triangle r (correlate n f) +
        total r (fun j => correlate n f (j+1)) := rfl
    simp only [he, distribute, scale, hs, hc, mixed_terms, hp, ih (shorter h),
      Semiring.natCast_succ]
    grind

theorem lagrange (n : Nat) (f g : Nat → A) :
    total n (fun i => total n (fun j => (f i * g j - g i * f j)^2)) =
      2 * (total n (fun i => (f i)^2) * total n (fun i => (g i)^2) -
           (total n (fun i => f i * g i))^2) := by
  have he (i j : Nat) : (f i * g j - g i * f j)^2 =
      (f i)^2 * (g j)^2 + (g i)^2 * (f j)^2 + (-2 * (f i * g i)) * (f j * g j) := by
    grind
  have hs (b : A) (z : Nat → A) :
      total n (fun i => z i * b) = total n z * b := by
    induction n with
    | zero => simp only [total]; grind
    | succ k ih => rw [total, total, ih]; grind
  simp only [he, distribute, scale, hs]
  grind

/-- Cleared denominator identity for the phase shift in the short variable. -/
theorem reciprocal_difference (a m l d z w : A)
    (hz : z * (m*l) = a) (hw : w * (m*(l+d)) = a) :
    (w-z) * (m*l*(l+d)) = -a*d := by
  have h1 := congrArg (fun x => x * (l+d)) hz
  have h2 := congrArg (fun x => x * l) hw
  grind

theorem general_difference (a m l b z w : A)
    (hz : z * (m*l) = a) (hw : w * (m*b) = a) :
    (w-z) * (m*l*b) = -a*(b-l) := by
  have h1 := congrArg (fun x => x * b) hz
  have h2 := congrArg (fun x => x * l) hw
  grind

section Ordered
variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedRing A]

theorem total_nonnegative (n : Nat) {g : Nat → A} (h : ∀ i, 0 ≤ g i) :
    0 ≤ total n g := by
  induction n with
  | zero => rw [total]; grind
  | succ n ih =>
    have hg := h n
    rw [total]
    grind

theorem cauchy (n : Nat) (f g : Nat → A) :
    (total n (fun i => f i * g i))^2 ≤
      total n (fun i => (f i)^2) * total n (fun i => (g i)^2) := by
  have hh : 0 ≤ total n (fun i => total n (fun j => (f i * g j - g i * f j)^2)) :=
    total_nonnegative n (fun _ => total_nonnegative n (fun _ => OrderedRing.sq_nonneg))
  rw [lagrange] at hh
  grind

theorem average_bound (n : Nat) (f : Nat → A) :
    (total n f)^2 ≤ (n:A) * total n (fun i => (f i)^2) := by
  have hh := cauchy n (fun _ => 1) f
  simp only [constant, Semiring.one_mul, Semiring.one_pow] at hh
  grind

theorem scalar_shift {n r : Nat} {f : Nat → A} (h : Padded n r f) :
    (r:A)^2 * (total n f)^2 ≤
      (n:A) * ((r:A) * correlate n f 0 + 2 * triangle r (correlate n f)) := by
  have hh := average_bound n (sliding r f)
  rw [copies h, square_sum h] at hh
  grind

def reCorr (n : Nat) (x y : Nat → A) (d : Nat) := correlate n x d + correlate n y d

/-- Finite van der Corput with all endpoint corrections absorbed by zero padding. -/
theorem shift_bound {n r : Nat} {x y : Nat → A} (hx : Padded n r x) (hy : Padded n r y) :
    (r:A)^2 * ((total n x)^2 + (total n y)^2) ≤ (n:A) *
      ((r:A) * reCorr n x y 0 + 2 * triangle r (reCorr n x y)) := by
  have h₁ := scalar_shift hx
  have h₂ := scalar_shift hy
  have ht : triangle r (reCorr n x y) =
      triangle r (correlate n x) + triangle r (correlate n y) := by
    simp only [triangle, reCorr, distribute]
  rw [ht, reCorr]
  grind

end Ordered

/-- For each fixed pair l,l+d the allowed m form an integer interval.
    The lower inequality is strict, the upper one is inclusive. -/
theorem product_window (L U M N m l d : Nat) (hl : 0 < l) :
    (M < m ∧ m ≤ N ∧ L < m*l ∧ m*l ≤ U ∧ L < m*(l+d) ∧ m*(l+d) ≤ U) ↔
      max M (L/l) < m ∧ m ≤ min N (U/(l+d)) := by
  have he := Nat.mul_le_mul_left m (Nat.le_add_right l d)
  have hd : 0 < l+d := by omega
  rw [Nat.max_lt, Nat.le_min, Nat.div_lt_iff_lt_mul hl, Nat.le_div_iff_mul_le hd]
  omega

/-- The factor |f''| has denominator m^3*l*(l+d) before cancellation. -/
theorem curvature_scale (M K m l d : Nat)
    (hm : M ≤ m) (hm' : m ≤ 2*M) (hl : K ≤ l) (hl' : l+d ≤ 2*K) :
    M^3 * K^2 ≤ m^3 * (l*(l+d)) ∧ m^3 * (l*(l+d)) ≤ 32 * M^3 * K^2 := by
  have lo := Nat.mul_le_mul (Nat.pow_le_pow_left hm 3)
    (Nat.mul_le_mul hl (show K ≤ l+d by omega))
  have hi := Nat.mul_le_mul (Nat.pow_le_pow_left hm' 3)
    (Nat.mul_le_mul (show l ≤ 2*K by omega) hl')
  have e₁ : M^3 * K^2 = M^3 * (K*K) := by grind
  have e₂ : (2*M)^3 * (2*K*(2*K)) = 32 * M^3 * K^2 := by grind
  rw [e₁, ← e₂]
  exact ⟨lo,hi⟩

/-- Bounds for the factor from taking a shift of an inverse power. -/
theorem power_gap (l d a : Nat) :
    (a+1)*d*l^a + l^(a+1) ≤ (l+d)^(a+1) ∧
    (l+d)^(a+1) ≤ (a+1)*d*(l+d)^a + l^(a+1) := by
  induction a with
  | zero => simp [Nat.add_comm]
  | succ a ih =>
    have lo := Nat.mul_le_mul_left l ih.1
    have hi := Nat.mul_le_mul_left (l+d) ih.2
    have hd := Nat.mul_le_mul_left d (Nat.pow_le_pow_left (Nat.le_add_right l d) (a+1))
    simp only [Nat.pow_succ] at *
    grind

theorem power_curvature (M K m l d a : Nat)
    (hm : M ≤ m) (hm' : m ≤ 2*M) (hl : K ≤ l) (hl' : l+d ≤ 2*K) :
    M^(a+2) * (K^a * K^a) ≤ m^(a+2) * (l^a * (l+d)^a) ∧
    m^(a+2) * (l^a * (l+d)^a) ≤ (2*M)^(a+2) * ((2*K)^a * (2*K)^a) :=
  ⟨Nat.mul_le_mul (Nat.pow_le_pow_left hm (a+2))
     (Nat.mul_le_mul (Nat.pow_le_pow_left hl a)
       (Nat.pow_le_pow_left (show K ≤ l+d by omega) a)),
   Nat.mul_le_mul (Nat.pow_le_pow_left hm' (a+2))
     (Nat.mul_le_mul (Nat.pow_le_pow_left (show l ≤ 2*K by omega) a)
       (Nat.pow_le_pow_left hl' a))⟩

def clip (k : Nat) (f : Nat → A) (i : Nat) := if i < k then f i else 0

def pad (k t : Nat) (f : Nat → A) (i : Nat) := if i < t then 0 else clip k f (i-t)

theorem pad_ok (k t : Nat) (f : Nat → A) : Padded (t+k) (t+1) (pad k t f) := by
  intro j hj
  rw [pad, ite_eq_left (by omega), pad, ite_eq_right (by omega), clip, ite_eq_right (by omega)]
  exact ⟨rfl,rfl⟩

theorem pad_index (k t i : Nat) (f : Nat → A) : pad k t f (t+i) = clip k f i := by
  rw [pad, ite_eq_right (by omega), Nat.add_sub_cancel_left]

theorem total_ext {k : Nat} {f g : Nat → A} (h : ∀ i, i < k → f i = g i) :
    total k f = total k g := by
  induction k with
  | zero => rfl
  | succ k ih => rw [total, total, h k (by omega), ih (fun i hi => h i (by omega))]

theorem translate (k t : Nat) (f : Nat → A) (h : ∀ i, i < t → f i = 0) :
    total (t+k) f = total k (fun i => f (t+i)) := by
  induction k with
  | zero =>
    rw [Nat.add_zero, total, total_ext (g := fun _ => 0) h, constant]
    grind
  | succ k ih => rw [← Nat.add_assoc, total, total, ih]

theorem pad_sum (k t : Nat) (f : Nat → A) : total (t+k) (pad k t f) = total k f := by
  rw [translate k t _ (by intro i hi; rw [pad, ite_eq_left hi])]
  refine total_ext ?_
  intro i hi
  rw [pad_index, clip, ite_eq_left hi]

theorem pad_corr (k t : Nat) (f : Nat → A) :
    correlate (t+k) (pad k t f) = correlate k (clip k f) := by
  funext d
  unfold correlate
  rw [translate k t _ (by intro i hi; rw [pad, ite_eq_left hi]; grind)]
  simp only [Nat.add_assoc, pad_index]

section Ordered
variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedRing A]

/-- Every length-k row, with r=t+1 shifts and no hidden endpoint hypothesis. -/
theorem finite_shift (k t : Nat) (x y : Nat → A) :
    let c := reCorr k (clip k x) (clip k y)
    ((t:A)+1)^2 * ((total k x)^2 + (total k y)^2) ≤ ((t:A)+(k:A)) *
      (((t:A)+1) * c 0 + 2 * total (t+1) (fun j => ((t:A)-(j:A)) * c (j+1))) := by
  have hh := shift_bound (pad_ok k t x) (pad_ok k t y)
  have he : reCorr (t+k) (pad k t x) (pad k t y) = reCorr k (clip k x) (clip k y) := by
    funext d
    rw [reCorr, pad_corr, pad_corr]
    rfl
  have hw (j : Nat) : (t:A)+1-(j:A)-1 = (t:A)-(j:A) := by grind
  simp only [pad_sum, he, multiplicity, Semiring.natCast_succ, Semiring.natCast_add, hw] at hh
  exact hh

end Ordered

def rowCorr (k : Nat) (x y : Nat → Nat → A) (i : Nat) :=
  reCorr k (clip k (x i)) (clip k (y i))

def combined (m k : Nat) (x y : Nat → Nat → A) (d : Nat) :=
  total m (fun i => rowCorr k x y i d)

def shifted (t : Nat) (c : Nat → A) :=
  ((t:A)+1) * c 0 + 2 * total (t+1) (fun j => ((t:A)-(j:A)) * c (j+1))

theorem combine (m t : Nat) (f : Nat → Nat → A) :
    total m (fun i => shifted t (f i)) = shifted t (fun d => total m (fun i => f i d)) := by
  have he := transpose m (t+1) (fun i j => ((t:A)-(j:A)) * f i (j+1))
  simp only [scale] at he
  simp only [shifted, distribute, scale, he]

section Ordered
variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedRing A]

theorem total_le (m : Nat) {f g : Nat → A} (h : ∀ i, f i ≤ g i) :
    total m f ≤ total m g := by
  induction m with
  | zero => rw [total, total]; grind
  | succ m ih =>
    have hm := h m
    rw [total, total]
    grind

theorem summed_shift (m k t : Nat) (x y : Nat → Nat → A) :
    ((t:A)+1)^2 * total m (fun i => (total k (x i))^2 + (total k (y i))^2) ≤
      ((t:A)+(k:A)) * shifted t (combined m k x y) := by
  have hh (i : Nat) : ((t:A)+1)^2 * ((total k (x i))^2 + (total k (y i))^2) ≤
      ((t:A)+(k:A)) * shifted t (rowCorr k x y i) := finite_shift k t (x i) (y i)
  have he := total_le m hh
  rw [scale, scale, combine] at he
  exact he

theorem outer_cauchy (m : Nat) (a f g : Nat → A) :
    (total m (fun i => a i * f i))^2 + (total m (fun i => a i * g i))^2 ≤
      total m (fun i => (a i)^2) * total m (fun i => (f i)^2 + (g i)^2) := by
  rw [distribute]
  have hx := cauchy m a f
  have hy := cauchy m a g
  grind

/-- Shift before taking absolute values of the combined correlations.
    Real outer weights suffice for both factors in the arithmetic identity. -/
theorem bilinear_shift (m k t : Nat) (a : Nat → A) (x y : Nat → Nat → A) :
    ((t:A)+1)^2 * ((total m (fun i => a i * total k (x i)))^2 +
                   (total m (fun i => a i * total k (y i)))^2) ≤
      total m (fun i => (a i)^2) * (((t:A)+(k:A)) * shifted t (combined m k x y)) := by
  have hx := OrderedRing.mul_le_mul_of_nonneg_left
    (outer_cauchy m a (fun i => total k (x i)) (fun i => total k (y i)))
    (show 0 ≤ ((t:A)+1)^2 from OrderedRing.sq_nonneg)
  have hy := OrderedRing.mul_le_mul_of_nonneg_left (summed_shift m k t x y)
    (total_nonnegative m (fun i => (show 0 ≤ (a i)^2 from OrderedRing.sq_nonneg)))
  grind

end Ordered
end Primorial.Differences

#print axioms Primorial.Differences.distribute
#print axioms Primorial.Differences.scale
#print axioms Primorial.Differences.constant
#print axioms Primorial.Differences.transpose
#print axioms Primorial.Differences.telescope
#print axioms Primorial.Differences.no_boundary
#print axioms Primorial.Differences.multiplicity
#print axioms Primorial.Differences.first_term
#print axioms Primorial.Differences.shorter
#print axioms Primorial.Differences.padded_edge
#print axioms Primorial.Differences.copies
#print axioms Primorial.Differences.mixed_terms
#print axioms Primorial.Differences.square_sum
#print axioms Primorial.Differences.lagrange
#print axioms Primorial.Differences.reciprocal_difference
#print axioms Primorial.Differences.general_difference
#print axioms Primorial.Differences.total_nonnegative
#print axioms Primorial.Differences.cauchy
#print axioms Primorial.Differences.average_bound
#print axioms Primorial.Differences.scalar_shift
#print axioms Primorial.Differences.shift_bound
#print axioms Primorial.Differences.product_window
#print axioms Primorial.Differences.curvature_scale
#print axioms Primorial.Differences.power_gap
#print axioms Primorial.Differences.power_curvature
#print axioms Primorial.Differences.pad_ok
#print axioms Primorial.Differences.pad_index
#print axioms Primorial.Differences.total_ext
#print axioms Primorial.Differences.translate
#print axioms Primorial.Differences.pad_sum
#print axioms Primorial.Differences.pad_corr
#print axioms Primorial.Differences.finite_shift
#print axioms Primorial.Differences.combine
#print axioms Primorial.Differences.total_le
#print axioms Primorial.Differences.summed_shift
#print axioms Primorial.Differences.outer_cauchy
#print axioms Primorial.Differences.bilinear_shift
