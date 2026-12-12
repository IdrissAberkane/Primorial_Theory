import Std

/-!
CH05 · The truncated convolution and the zero-padded shift identity.
In the first two results multiplication represents Dirichlet convolution.
In the shift calculations multiplication represents ordinary scalar products.
-/

namespace Primorial.Vaughan

open Lean.Grind
attribute [local instance] Lean.Grind.Semiring.natCast

variable {R : Type} [CommRing R]

/-- z is the constant arithmetic function 1, whereas the ring unit is the
    identity for convolution. mu0 and L0 may use distinct cutoffs. -/
theorem truncated (z mu mu0 mu1 L L0 L1 logN : R)
    (inv : mu * z = 1) (logs : L * z = logN)
    (splitMu : mu0 + mu1 = mu) (splitL : L0 + L1 = L) :
    L = mu0 * logN + L0 - mu0 * L0 * z + (mu1 * z) * L1 := by
  calc
    _ = L0 + (mu * z) * L1 := by rw [inv]; grind
    _ = _ := by rw [← logs, ← splitL, ← splitMu]; grind

theorem long_coefficient (z mu mu0 mu1 : R)
    (inv : mu * z = 1) (splitMu : mu0 + mu1 = mu) :
    mu1 * z = 1 - mu0 * z := by
  rw [← inv, ← splitMu]
  grind

/-- Conditions for the two columns at distance d to occur in the same
    open-left product strip, intersected with the row block (M,N]. -/
def cell (M N Y Z m k : Nat) : Prop :=
  M < m ∧ m ≤ N ∧ Y < m*k ∧ m*k ≤ Z

theorem moving_interval (M N Y Z m k d : Nat) (hk : 0 < k) :
    (cell M N Y Z m k ∧ cell M N Y Z m (k+d)) ↔
      max M (Y/k) < m ∧ m ≤ min N (Z/(k+d)) := by
  have he : m*k ≤ m*(k+d) := Nat.mul_le_mul_left m (by omega)
  rw [Nat.max_lt, Nat.le_min, Nat.div_lt_iff_lt_mul hk, Nat.le_div_iff_mul_le (by omega)]
  unfold cell
  omega

theorem common_columns (K J k d : Nat) :
    (K < k ∧ k ≤ J ∧ K < k+d ∧ k+d ≤ J) ↔ K < k ∧ k+d ≤ J := by
  omega

theorem short_support {d k U V : Nat} (hd : d ≤ U) (hk : k ≤ V) :
    d*k ≤ U*V := Nat.mul_le_mul hd hk

/-- Clearing denominators in 1/(k+d) - 1/k = -d/(k(k+d)). -/
theorem reciprocal_step (m k d : Int) :
    m*k - m*(k+d) = -(m*d) := by grind

def acc : Nat → (Nat → R) → R
  | 0, _ => 0
  | n+1, f => acc n f + f n

theorem acc_back (n : Nat) (f : Nat → R) :
    acc (n+1) f = acc n f + f n := rfl

theorem acc_front (n : Nat) (f : Nat → R) :
    acc (n+1) f = f 0 + acc n (fun j => f (j+1)) := by
  induction n with
  | zero => simp only [acc]; grind
  | succ n ih =>
    rw [acc_back, ih, acc_back n]
    grind

theorem acc_eq {n : Nat} {f g : Nat → R} (h : ∀ i, i < n → f i = g i) :
    acc n f = acc n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [acc_back, acc_back, h n (by omega), ih (fun i hi => h i (by omega))]

theorem acc_const (n : Nat) (a : R) :
    acc n (fun _ => a) = (n:R) * a := by
  induction n with
  | zero => simp only [acc, Semiring.natCast_zero]; grind
  | succ n ih => rw [acc_back, ih, Semiring.natCast_succ]; grind

theorem acc_add (n : Nat) (f g : Nat → R) :
    acc n (fun i => f i + g i) = acc n f + acc n g := by
  induction n with
  | zero => simp only [acc]; grind
  | succ n ih => simp only [acc_back, ih]; grind

theorem acc_scale (n : Nat) (f : Nat → R) (a : R) :
    acc n (fun i => a * f i) = a * acc n f := by
  induction n with
  | zero => simp only [acc]; grind
  | succ n ih => simp only [acc_back, ih]; grind

theorem acc_scale_right (n : Nat) (f : Nat → R) (a : R) :
    acc n (fun i => f i * a) = acc n f * a := by
  induction n with
  | zero => simp only [acc]; grind
  | succ n ih => simp only [acc_back, ih]; grind

theorem acc_swap (n m : Nat) (f : Nat → Nat → R) :
    acc n (fun i => acc m (f i)) = acc m (fun j => acc n (fun i => f i j)) := by
  induction n with
  | zero => simp only [acc, acc_const]; grind
  | succ n ih => simp only [acc_back, ih, acc_add]

def supported (N : Nat) (f : Nat → R) := ∀ i, N ≤ i → f i = 0

def shift (i : Nat) (f : Nat → R) (u : Nat) :=
  if u < i then 0 else f (u-i)

def corr (N d : Nat) (f g : Nat → R) :=
  acc N (fun j => f j * g (j+d))

theorem acc_extend {N L : Nat} {f : Nat → R} (hf : supported N f) (hL : N ≤ L) :
    acc L f = acc N f := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hL
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [← Nat.add_assoc, acc_back, ih (by omega), hf (N+k) (by omega)]
    grind

theorem shifted_sum (N i : Nat) (f : Nat → R) :
    acc (N+i) (shift i f) = acc N f := by
  induction i with
  | zero => apply acc_eq; intro j _; simp [shift]
  | succ i ih =>
    rw [← Nat.add_assoc, acc_front]
    have hs : (fun j => shift (i+1) f (j+1)) = shift i f := by
      funext j
      simp only [shift, Nat.succ_lt_succ_iff, Nat.succ_sub_succ_eq_sub]
    rw [hs, ih]
    have hz : shift (i+1) f 0 = 0 := by simp [shift]
    rw [hz]
    grind

theorem padded_sum {N L : Nat} {f : Nat → R} (hf : supported N f)
    (i : Nat) (hi : N + i ≤ L) :
    acc L (shift i f) = acc N f := by
  have hs : supported (N+i) (shift i f) := by
    intro j hj
    rw [shift, ite_eq_right (by omega), hf (j-i) (by omega)]
  rw [acc_extend hs hi, shifted_sum]

theorem shift_product (i d u : Nat) (f g : Nat → R) :
    shift (i+d) f u * shift i g u = shift (i+d) (fun j => f j * g (j+d)) u := by
  by_cases hu : u < i+d
  · simp only [shift, ite_eq_left hu]
    grind
  · simp only [shift, ite_eq_right hu, ite_eq_right (show ¬ u < i from by omega),
          show u - (i+d) + d = u-i from by omega]

theorem paired_shift {N L : Nat} {f : Nat → R} (hf : supported N f)
    (g : Nat → R) (i d : Nat) (hi : N+(i+d) ≤ L) :
    acc L (fun u => shift (i+d) f u * shift i g u) = corr N d f g := by
  have hp : supported N (fun j => f j * g (j+d)) := by
    intro j hj
    dsimp only
    rw [hf j hj]
    grind
  simp only [shift_product]
  exact padded_sum hp (i+d) hi

/-- The window length is H. The coefficient at distance d+1 is H-1-d. -/
def triangle (H : Nat) (A : Nat → R) :=
  acc H (fun d => ((H-(d+1) : Nat) : R) * A (d+1))

theorem more_shifts (H : Nat) (A : Nat → R) :
    triangle (H+1) A = triangle H A + acc H (fun d => A (d+1)) := by
  unfold triangle
  rw [acc_back, ← acc_add]
  simp only [Nat.sub_self, Semiring.natCast_zero]
  have hw : acc H (fun d => ((H+1-(d+1) : Nat) : R) * A (d+1)) =
      acc H (fun i => ((H-(i+1) : Nat) : R) * A (i+1) + A (i+1)) := by
    apply acc_eq
    intro i hi
    rw [show H+1-(i+1) = H-(i+1)+1 from by omega, Semiring.natCast_succ]
    grind
  rw [hw]
  grind

theorem square_split (H : Nat) (P : Nat → Nat → R) :
    acc (H+1) (fun i => acc (H+1) (P i)) =
    P 0 0 + acc H (fun j => P 0 (j+1) + P (j+1) 0) +
    acc H (fun i => acc H (fun j => P (i+1) (j+1))) := by
  simp only [acc_front, acc_add]
  grind

/-- Each upper or lower diagonal contributes with its exact multiplicity.
    The hypotheses need only hold inside the given square. -/
theorem difference_counts (H : Nat) (P : Nat → Nat → R) (A B : Nat → R)
    (lo : ∀ i d, i+d < H → P (i+d) i = A d)
    (hi : ∀ i d, i+d < H → P i (i+d) = B d) :
    acc H (fun i => acc H (P i)) =
      (H:R) * A 0 + triangle H (fun d => A d + B d) := by
  induction H generalizing P with
  | zero => simp only [acc, triangle, Semiring.natCast_zero]; grind
  | succ H ih =>
    let Q (i j : Nat) := P (i+1) (j+1)
    have hq := ih Q (by
      intro i d h
      unfold Q
      rw [show i+d+1 = i+1+d from by omega]
      exact lo (i+1) d (by omega)) (by
      intro i d h
      unfold Q
      rw [show i+d+1 = i+1+d from by omega]
      exact hi (i+1) d (by omega))
    have h0 : P 0 0 = A 0 := lo 0 0 (by omega)
    have h1 : acc H (fun j => P 0 (j+1) + P (j+1) 0) =
        acc H (fun j => A (j+1) + B (j+1)) := by
      apply acc_eq
      intro j hj
      have ha := lo 0 (j+1) (by omega)
      have hb := hi 0 (j+1) (by omega)
      simp only [Nat.zero_add] at ha hb
      grind
    unfold Q at hq
    rw [square_split, h0, h1, hq, more_shifts, Semiring.natCast_succ]
    grind

def window (H : Nat) (f : Nat → R) (u : Nat) :=
  acc H (fun i => shift i f u)

/-- Summing all windows gives H copies of every original value. -/
theorem window_sum {N L : Nat} {f : Nat → R} (hf : supported N f)
    (H : Nat) (hL : N+H ≤ L+1) :
    acc L (window H f) = (H:R) * acc N f := by
  unfold window
  rw [acc_swap L H (fun u i => shift i f u), ← acc_const H]
  apply acc_eq
  intro i hi
  exact padded_sum hf i (by omega)

/-- For g the conjugate of f the left side is the total energy of the
    windows. No periodic identification of the endpoints is made. -/
theorem window_pairs {N L : Nat} {f g : Nat → R}
    (hf : supported N f) (hg : supported N g) (H : Nat) (hL : N+H ≤ L+1) :
    acc L (fun u => window H f u * window H g u) =
      (H:R)*corr N 0 f g + triangle H (fun d => corr N d f g + corr N d g f) := by
  let P (i j : Nat) := acc L (fun u => shift i f u * shift j g u)
  have he : acc L (fun u => window H f u * window H g u) =
      acc H (fun i => acc H (P i)) := by
    unfold window
    simp only [← acc_scale_right]
    rw [acc_swap L H (fun u i => shift i f u * acc H (fun j => shift j g u))]
    apply acc_eq
    intro i _
    simp only [← acc_scale]
    exact acc_swap L H (fun u j => shift i f u * shift j g u)
  rw [he]
  refine difference_counts H P (fun d => corr N d f g) (fun d => corr N d g f) ?_ ?_
  · intro i d h
    exact paired_shift hf g i d (by omega)
  · intro i d h
    rw [← paired_shift hg f i d (L := L) (by omega)]
    apply acc_eq
    intro u _
    grind

theorem acc_sub (n : Nat) (f g : Nat → R) :
    acc n (fun i => f i - g i) = acc n f - acc n g := by
  induction n with
  | zero => simp only [acc]; grind
  | succ n ih => simp only [acc_back, ih]; grind

theorem squares (n : Nat) (f : Nat → R) :
    acc n (fun i => acc n (fun j => (f i-f j)^2)) =
       2 * ((n:R)*acc n (fun i => f i*f i) - (acc n f)^2) := by
  have he : ∀ i j, (f i-f j)^2 = (f i*f i + f j*f j) - 2*(f i * f j) := by
    intro i j
    grind
  simp only [he, acc_sub, acc_add, acc_const, acc_scale, acc_scale_right]
  grind

section Bound

variable [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]

theorem acc_nonneg (n : Nat) (f : Nat → R) (h : ∀ i, 0 ≤ f i) :
    0 ≤ acc n f := by
  induction n with
  | zero => simp only [acc]; grind
  | succ n ih =>
    rw [acc_back]
    have hl := OrderedAdd.add_le_add ih (h n)
    grind

theorem cauchy (n : Nat) (f : Nat → R) :
    (acc n f)^2 ≤ (n:R) * acc n (fun i => f i * f i) := by
  have he : 0 ≤ acc n (fun i => acc n (fun j => (f i-f j)^2)) := by
    apply acc_nonneg
    intro i
    apply acc_nonneg
    intro j
    exact OrderedRing.sq_nonneg
  rw [squares] at he
  grind

/-- Finite van der Corput inequality for one real component of a sequence.
    Here L can be chosen to be N+H-1, and H=1 gives ordinary Cauchy. -/
theorem shift_bound {N L : Nat} {f : Nat → R} (hf : supported N f)
    (H : Nat) (hL : N+H ≤ L+1) :
    ((H:R) * acc N f)^2 ≤
      (L:R) * ((H:R)*corr N 0 f f + triangle H (fun d => corr N d f f + corr N d f f)) := by
  have h := cauchy L (window H f)
  rw [window_sum hf H hL, window_pairs hf hf H hL] at h
  exact h

end Bound

section TwoComponents

variable [LE R] [LT R] [Std.LawfulOrderLT R] [Std.IsLinearOrder R] [OrderedRing R]

def dotLag (N d : Nat) (f g : Nat → R) := corr N d f f + corr N d g g

/-- Two real components give the complex inequality with the real part
    taken after the inner products. Each cross term retains its sign. -/
theorem complex_shift {N L : Nat} {f g : Nat → R}
    (hf : supported N f) (hg : supported N g) (H : Nat) (hL : N+H ≤ L+1) :
    (H:R)^2 * ((acc N f)^2 + (acc N g)^2) ≤
      (L:R) * ((H:R)*dotLag N 0 f g + 2 * triangle H (fun d => dotLag N d f g)) := by
  have he := OrderedAdd.add_le_add (shift_bound hf H hL) (shift_bound hg H hL)
  have hc : ∀ a : Nat → R, triangle H (fun d => a d + a d) = 2 * triangle H a := by
    intro a
    unfold triangle
    rw [← acc_scale]
    apply acc_eq
    intro i _
    grind
  have hd : triangle H (fun d => dotLag N d f g) =
      triangle H (fun d => corr N d f f) + triangle H (fun d => corr N d g g) := by
    unfold triangle dotLag
    rw [← acc_add]
    apply acc_eq
    intro i _
    grind
  rw [hc (fun d => corr N d f f), hc (fun d => corr N d g g)] at he
  rw [hd, dotLag]
  grind

end TwoComponents

end Primorial.Vaughan

#print axioms Primorial.Vaughan.truncated
#print axioms Primorial.Vaughan.long_coefficient
#print axioms Primorial.Vaughan.moving_interval
#print axioms Primorial.Vaughan.common_columns
#print axioms Primorial.Vaughan.short_support
#print axioms Primorial.Vaughan.reciprocal_step
#print axioms Primorial.Vaughan.acc_back
#print axioms Primorial.Vaughan.acc_front
#print axioms Primorial.Vaughan.acc_eq
#print axioms Primorial.Vaughan.acc_const
#print axioms Primorial.Vaughan.acc_add
#print axioms Primorial.Vaughan.acc_scale
#print axioms Primorial.Vaughan.acc_scale_right
#print axioms Primorial.Vaughan.acc_swap
#print axioms Primorial.Vaughan.acc_extend
#print axioms Primorial.Vaughan.shifted_sum
#print axioms Primorial.Vaughan.padded_sum
#print axioms Primorial.Vaughan.shift_product
#print axioms Primorial.Vaughan.paired_shift
#print axioms Primorial.Vaughan.more_shifts
#print axioms Primorial.Vaughan.square_split
#print axioms Primorial.Vaughan.difference_counts
#print axioms Primorial.Vaughan.window_sum
#print axioms Primorial.Vaughan.window_pairs
#print axioms Primorial.Vaughan.acc_sub
#print axioms Primorial.Vaughan.squares
#print axioms Primorial.Vaughan.acc_nonneg
#print axioms Primorial.Vaughan.cauchy
#print axioms Primorial.Vaughan.shift_bound
#print axioms Primorial.Vaughan.complex_shift
