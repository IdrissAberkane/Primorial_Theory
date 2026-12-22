import Std

/-! Finite algebra of the terminal charge.

Index the log bands by 0,...,n-1 and give each selected prime q the
rational weight 1/q. The chapter's common positive scale factors can
be restored after summation. The exact ordered sum keeps the diagonal
of the band indices, excluding just repetitions of the same prime.
The second calculation applies to pretest paired and individual
readings at any chosen directions. The prime counting estimates,
the population hypothesis and the limits are treated in the text.
-/

namespace Primorial.Edition.TerminalCharge

-- A sum over indices 0,...,n-1. Empty bands remain in the index set.
def total (n : Nat) (f : Nat → Rat) : Rat :=
  ((List.range n).map f).sum

private theorem next (n : Nat) (f : Nat → Rat) :
    total (n+1) f = total n f + f n := by
  simp [total, List.range_succ, List.sum_append, Rat.add_zero]

private theorem additive (n : Nat) (f g : Nat → Rat) :
    total n (fun i => f i + g i) = total n f + total n g := by
  induction n with
  | zero => simp [total, Rat.add_zero]
  | succ n ih => rw [next, next n f, next n g, ih]; grind

private theorem scale (n : Nat) (x : Rat) (f : Nat → Rat) :
    total n (fun i => x * f i) = x * total n f := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [next, next n f, ih, Rat.mul_add]

private theorem mono (n : Nat) {f g : Nat → Rat} (h : ∀ i, f i ≤ g i) :
    total n f ≤ total n g := by
  induction n with
  | zero => exact Rat.le_refl
  | succ n ih => rw [next, next]; have hn := h n; grind

private theorem zero (n : Nat) : total n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [next, ih, Rat.add_zero]

private theorem transpose (m n : Nat) (f : Nat → Nat → Rat) :
    total m (fun i => total n (f i)) =
    total n (fun j => total m (fun i => f i j)) := by
  induction m with
  | zero => exact (zero n).symm
  | succ m ih => rw [next, ih]; simp only [next, additive]

private theorem diagonal (n : Nat) (f : Nat → Rat) :
    total n (fun i => total n (fun j => if i = j then f i else 0)) = total n f := by
  suffices single : ∀ i, i < n →
      total n (fun j => if i = j then f i else 0) = f i by
    unfold total at *
    exact congrArg List.sum (List.map_congr_left (fun i hi => single i (List.mem_range.mp hi)))
  intro i hi
  induction n with
  | zero => omega
  | succ n ih =>
    rw [next]
    by_cases h : i = n
    · have h0 : total n (fun j => if i = j then f i else 0) = total n (fun _ => 0) := by
        unfold total
        apply congrArg List.sum
        apply List.map_congr_left
        intro j hj
        have hji := List.mem_range.mp hj
        simp [show i ≠ j by omega]
      rw [h0, zero, ite_eq_left h]
      grind
    · rw [ih (by omega), ite_eq_right h]
      grind

private theorem sq (x : Rat) : 0 ≤ x*x := by
  rcases Rat.le_total (a:=0) (b:=x) with h|h
  · exact Rat.mul_nonneg h h
  · have hn : 0 ≤ -x := by grind
    have := Rat.mul_nonneg hn hn
    grind

private theorem midpoint (x : Rat) (h : 0 ≤ x) :
    1/((x+1)*(x+1)) ≤ 2/(2*x+1)-2/(2*(x+1)+1) := by
  let a := (x+1)*(x+1)
  let b := 2*x+1
  let c := 2*(x+1)+1
  have ha : 0 < a := Rat.mul_pos (by grind) (by grind)
  have hb : 0 < b := by unfold b; grind
  have hc : 0 < c := by unfold c; grind
  have step : (2/b-2/c)*(b*c) = 4 := by
    calc
      _ = 2/b*b*c - 2/c*c*b := by grind
      _ = 2*c - 2*b := by
        rw [Rat.div_mul_cancel (show b ≠ 0 by grind),
            Rat.div_mul_cancel (show c ≠ 0 by grind)]
      _ = 4 := by unfold b c; grind
  refine Rat.le_of_mul_le_mul_right ?_ (Rat.mul_pos ha (Rat.mul_pos hb hc))
  change 1/a*(a*(b*c)) ≤ (2/b-2/c)*(a*(b*c))
  rw [← Rat.mul_assoc, Rat.div_mul_cancel (show a ≠ 0 by grind),
      Rat.mul_comm a (b*c), ← Rat.mul_assoc _ (b*c) a, step]
  unfold a b c
  grind

def weight (i j : Nat) : Rat :=
  let t := (↑(i+j) : Rat)+1
  1/(t*t)

private theorem symm (i j : Nat) : weight i j = weight j i := by
  simp only [weight, Nat.add_comm]

private theorem positive (i j : Nat) : 0 < weight i j := by
  have h : 0 ≤ (↑(i+j) : Rat) := Rat.natCast_nonneg
  have h₁ : 0 < (↑(i+j) : Rat)+1 := by grind
  unfold weight
  dsimp only
  rw [Rat.div_def, Rat.one_mul]
  exact Rat.inv_pos.mpr (Rat.mul_pos h₁ h₁)

def edge (i : Nat) : Rat := 2/(2*(i:Rat)+1)

-- The midpoint estimate sums to a difference, keeping the far endpoint.
theorem rowBound (i n : Nat) :
    total n (weight i) ≤ edge i - edge (i+n) := by
  induction n with
  | zero => simp [total, Rat.sub_self]
  | succ n ih =>
    rw [next]
    have h : weight i n ≤ edge (i+n) - edge ((i+n)+1) := by
      unfold weight edge
      rw [Rat.natCast_add (i+n) 1]
      exact midpoint (↑(i+n)) Rat.natCast_nonneg
    rw [← Nat.add_assoc]
    grind

-- Symmetry under swapping the two band labels. The kernel is positive.
def bill (n : Nat) (c : Nat → Rat) : Rat :=
  total n fun i => total n fun j => weight i j * c i * c j

def defect (n : Nat) (c : Nat → Rat) : Rat :=
  total n fun i => total n fun j => weight i j * ((c i - c j)^2/2)

def rows (n : Nat) (c : Nat → Rat) : Rat :=
  total n fun i => (c i)^2 * total n (weight i)

theorem exchange (n : Nat) (c : Nat → Rat) :
    bill n c + defect n c = rows n c := by
  let f (i j : Nat) := (c i)^2 * weight i j
  have H : total n (fun i => total n (f i)) = rows n c := by simp only [rows, f, scale]
  have G : total n (fun i => total n (fun j => f j i)) = rows n c :=
    (transpose n n f).symm.trans H
  have h : 2 * (bill n c + defect n c) = rows n c + rows n c := by
    conv => rhs; lhs; rw [← H]
    conv => rhs; rhs; rw [← G]
    unfold bill defect
    simp only [← additive, ← scale]
    apply congrArg (total n)
    funext i
    apply congrArg (total n)
    funext j
    unfold f
    rw [symm j i]
    grind
  grind

theorem defectNonneg (n : Nat) (c : Nat → Rat) : 0 ≤ defect n c := by
  have h (i j : Nat) : 0 ≤ weight i j * ((c i-c j)^2/2) := by
    apply Rat.mul_nonneg (Rat.le_of_lt (positive i j))
    have := sq (c i-c j)
    grind
  unfold defect
  rw [← zero n]
  apply mono
  intro i
  rw [← zero n]
  exact mono n (h i)

-- Each entry is one weight per selected prime. Equal numerical weights
-- at distinct positions still count as two separate primes.
abbrev Bands := Nat → List Rat

def mass (b : Bands) (i : Nat) := (b i).sum

def offDiag : List Rat → Rat
  | [] => 0
  | x :: xs => 2*x*xs.sum + offDiag xs

def squares (xs : List Rat) := (xs.map (fun x => x*x)).sum

private theorem split (xs : List Rat) :
    offDiag xs + squares xs = xs.sum * xs.sum := by
  induction xs with
  | nil => simp [offDiag, squares]; grind
  | cons x xs ih =>
    simp only [squares, List.map_cons, List.sum_cons, offDiag] at *
    grind

def twoPrime (n : Nat) (b : Bands) : Rat :=
  total n fun i => total n fun j =>
    if i = j then weight i i * offDiag (b i)
    else weight i j * mass b i * mass b j

def samePrime (n : Nat) (b : Bands) : Rat :=
  total n fun i => weight i i * squares (b i)

theorem restore (n : Nat) (b : Bands) :
    twoPrime n b + samePrime n b = bill n (mass b) := by
  unfold twoPrime samePrime bill
  rw [← diagonal n (fun i => weight i i * squares (b i))]
  simp only [← additive]
  apply congrArg (total n)
  funext i
  apply congrArg (total n)
  funext j
  by_cases h : i = j
  · subst j
    simp only [↓reduceIte, ← Rat.mul_add, split, mass, Rat.mul_assoc]
  · simp [h, Rat.add_zero]

theorem sameNonneg (n : Nat) (b : Bands) : 0 ≤ samePrime n b := by
  have sqs (xs : List Rat) : 0 ≤ squares xs := by
    induction xs with
    | nil => exact Rat.le_refl
    | cons x xs ih =>
      have := sq x
      simp only [squares, List.map_cons, List.sum_cons] at *
      grind
  unfold samePrime
  rw [← zero n]
  exact mono n fun i => Rat.mul_nonneg (Rat.le_of_lt (positive i i)) (sqs (b i))

-- The left hand side includes both the omitted prime diagonal and the
-- exact loss paid when interchanging two unequally loaded bands.
theorem finiteBound (n : Nat) (b : Bands) :
    twoPrime n b + samePrime n b + defect n (mass b) ≤
    total n (fun i => (mass b i)^2 * (edge i - edge (i+n))) := by
  rw [restore, exchange]
  unfold rows
  exact mono n fun i => Rat.mul_le_mul_of_nonneg_left (rowBound i n)
    (show 0 ≤ (mass b i)^2 by have := sq (mass b i); grind)

theorem supportBound (n : Nat) (b : Bands) :
    twoPrime n b ≤ total n (fun i => (mass b i)^2 * (edge i - edge (i+n))) := by
  have removed := sameNonneg n b
  have loss := defectNonneg n (mass b)
  have := finiteBound n b
  grind

-- Three readings, weights 1 and 2 at row 0, and a single 1 at row 1.
-- The within-band contribution to the ordered distinct-pair sum is 4.
private def sample : Bands
  | 0 => [1,2]
  | 1 => [1]
  | _ => []

example : twoPrime 2 sample = 11/2 ∧ samePrime 2 sample = 46/9 ∧
    defect 2 (mass sample) = 1 ∧ rows 2 (mass sample) = 209/18 := by
  decide +kernel

-- Normalize both oriented arrays by the same positive row total. For
-- nonnegative band masses x,y the candidate w*x*y/R is then exactly
-- the nonnegative square root of the product of the swapped entries.
theorem affinityTerm (w x y : Rat) (hw : 0 ≤ w) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ w*x*y ∧ (w*x*y)^2 = (w*x^2)*(w*y^2) := by
  exact ⟨Rat.mul_nonneg (Rat.mul_nonneg hw hx) hy, by grind⟩

-- For c_i ≥ 0 this is R times the squared Hellinger distance. The
-- equality is homogeneous and also applies to an empty population.
theorem affinityLoss (n : Nat) (b : Bands) :
    rows n (mass b) - (twoPrime n b + samePrime n b) = defect n (mass b) := by
  rw [restore]
  have := exchange n (mass b)
  grind

-- A reading uses the pretest fractions b = F/R and p = E/N at its
-- chosen direction. These directions may vary between blocks.
structure Reading where
  b : Rat
  p : Rat
  peak : Rat
  hb : 0 ≤ b
  hp : 0 ≤ p
  hx : 0 ≤ peak
  hmax : b - 2*p ≤ peak

def signed (r : Reading) := r.b - 2*r.p
def clipped (r : Reading) := max (signed r) 0
def negative (r : Reading) := max (-signed r) 0

def tally (rs : List Reading) (f : Reading → Rat) := (rs.map f).sum

private theorem pointwise (r : Reading) :
    signed r = clipped r - negative r ∧ clipped r ≤ r.b ∧
    0 ≤ clipped r ∧ clipped r ≤ r.peak ∧ negative r ≤ 2*r.p := by
  have hb := r.hb
  have hp := r.hp
  have peak := r.hx
  have hmax := r.hmax
  simp only [clipped, negative, signed, Rat.max_def]
  split <;> split <;> grind

-- Total loss against the peaks restores precisely the negative mass
-- omitted by clipping. The excess over the peaks is at most twice
-- the total individual-endpoint reading, even with adaptive choices.
theorem directions (rs : List Reading) :
    tally rs (fun r => r.peak - signed r) =
      tally rs (fun r => r.peak - clipped r) + tally rs negative ∧
    tally rs (·.peak) - tally rs (·.b) ≤ tally rs (fun r => r.peak - clipped r) ∧
    0 ≤ tally rs (fun r => r.peak - clipped r) ∧
    tally rs (fun r => r.peak - clipped r) ≤ tally rs (·.peak) ∧
    tally rs negative ≤ 2*tally rs (·.p) := by
  induction rs with
  | nil => simp only [tally, List.map_nil, List.sum_nil]; grind
  | cons r rs ih =>
    have row := pointwise r
    simp only [tally, List.map_cons, List.sum_cons] at *
    grind

end Primorial.Edition.TerminalCharge
