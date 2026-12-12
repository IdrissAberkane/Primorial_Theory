import Std

/-! CH06. Discrete summation by parts on a finite box in any dimension.
All weights and tests are integer-valued, allowing rational data by scaling.
The last difference on each axis sees the zero outside the rectangle. -/

namespace Primorial.AbelBox

def total : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n+1, f => total n f + f n

theorem total_congr (n : Nat) (f g : Nat → Int) (h : ∀ i < n, f i = g i) :
    total n f = total n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [total, total, ih (fun i hi => h i (by omega)), h n (by omega)]

theorem total_zero (n : Nat) : total n (fun _ => 0) = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [total, ih, Int.add_zero]

theorem total_add (n : Nat) (f g : Nat → Int) :
    total n (fun i => f i + g i) = total n f + total n g := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [total, total, total, ih]
    omega

theorem total_scale (n : Nat) (c : Int) (f : Nat → Int) :
    total n (fun i => c * f i) = c * total n f := by
  induction n with
  | zero => rw [total, total, Int.mul_zero]
  | succ n ih => rw [total, total, ih, Int.mul_add]

theorem total_mul (n : Nat) (c : Int) (f : Nat → Int) :
    total n (fun i => f i * c) = total n f * c := by
  simp only [Int.mul_comm _ c, total_scale]

def mag (a : Int) : Int := a.natAbs

theorem mag_mul (x y : Int) : mag (x*y) = mag x * mag y := by
  simp [mag, Int.natAbs_mul]

theorem mag_add (x y : Int) : mag (x+y) ≤ mag x + mag y := by
  have h := Int.natAbs_add_le x y
  unfold mag
  omega

theorem mag_total (n : Nat) (f g : Nat → Int) (h : ∀ i < n, mag (f i) ≤ g i) :
    mag (total n f) ≤ total n g := by
  induction n with
  | zero => exact Int.le_refl 0
  | succ n ih =>
    rw [total, total]
    exact Int.le_trans (mag_add _ _) (Int.add_le_add (ih (fun i hi => h i (by omega)))
      (h n (by omega)))

/-- Zero extension forces the last difference to equal the terminal value. -/
def pad (n : Nat) (w : Nat → Int) (i : Nat) : Int := if i < n then w i else 0
def drop (n : Nat) (w : Nat → Int) (i : Nat) : Int := pad n w i - pad n w (i+1)

theorem telescope (n : Nat) (w : Nat → Int) :
    total n (fun i => w i - w (i+1)) = w 0 - w n := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [total, ih]; omega

theorem drop_sum (n : Nat) (w : Nat → Int) (hn : 0 < n) :
    total n (drop n w) = w 0 := by
  unfold drop
  rw [telescope]
  simp [pad, hn]

theorem abel_edge (n : Nat) (f w : Nat → Int) :
    total n (fun i => f i * w i) =
    total n (fun i => total (i+1) f * (w i - w (i+1))) + total n f * w n := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [total, ih, total, total]
    grind

theorem abel (n : Nat) (f w : Nat → Int) :
    total n (fun i => f i * w i) = total n (fun i => total (i+1) f * drop n w i) := by
  have h := total_congr n (fun i => f i * w i) (fun i => f i * pad n w i)
    (fun i hi => by simp [pad, hi])
  rw [h, abel_edge n f (pad n w)]
  have he : pad n w n = 0 := by simp [pad]
  rw [he, Int.mul_zero, Int.add_zero]
  rfl

theorem drops_nonneg (n : Nat) (w : Nat → Int)
    (hp : ∀ i < n, 0 ≤ w i) (hd : ∀ i, i+1 < n → w (i+1) ≤ w i) :
    ∀ i < n, 0 ≤ drop n w i := by
  intro i hi
  simp only [drop, pad, ite_eq_left hi]
  split
  · exact Int.sub_nonneg_of_le (hd i (by omega))
  · simpa using hp i hi

theorem monotone_bound (n : Nat) (f w : Nat → Int) (B : Int) (hn : 0 < n)
    (hp : ∀ i < n, 0 ≤ w i) (hd : ∀ i, i+1 < n → w (i+1) ≤ w i)
    (hb : ∀ i < n, mag (total (i+1) f) ≤ B) :
    mag (total n (fun i => f i * w i)) ≤ B * w 0 := by
  rw [abel]
  have h := drops_nonneg n w hp hd
  calc
    _ ≤ total n (fun i => B * drop n w i) := by
      apply mag_total
      intro i hi
      have ha : mag (drop n w i) = drop n w i := Int.natAbs_of_nonneg (h i hi)
      rw [mag_mul, ha]
      exact Int.mul_le_mul_of_nonneg_right (hb i hi) (h i hi)
    _ = _ := by rw [total_scale, drop_sum n w hn]

/-- Every prefix error is attained by a decreasing step. -/
theorem step_attains (n m : Nat) (f : Nat → Int) (hm : m ≤ n) :
    total n (fun i => f i * (if i < m then 1 else 0)) = total m f := by
  induction n with
  | zero =>
    have : m = 0 := by omega
    subst m
    rfl
  | succ n ih =>
    by_cases h : m = n+1
    · subst m
      exact total_congr _ _ _ (fun i hi => by simp [hi])
    · have h' : m ≤ n := by omega
      rw [total, ih h']
      simp [Nat.not_lt_of_ge h']

/-- In a final partial permutation of Q cells, r are visited and h of those
fall into a test set of size t. The full cycles cancel after centring. -/
theorem permutation_test (Q r t h k : Int) (hr : 0 ≤ r) (hr' : r ≤ Q)
    (hp : 0 ≤ h) (hh : h ≤ r) (ht : h ≤ t) (hf : r-h ≤ Q-t) :
    mag (Q*(k*t+h) - (k*Q+r)*t) ≤ r*(Q-r) := by
  have ha := Int.mul_nonneg (Int.sub_nonneg_of_le hr') (Int.sub_nonneg_of_le hh)
  have hb := Int.mul_nonneg hr (Int.sub_nonneg_of_le ht)
  have hc := Int.mul_nonneg (Int.sub_nonneg_of_le hr') hp
  have hd := Int.mul_nonneg hr (Int.sub_nonneg_of_le hf)
  have h₁ : Q*(k*t+h) - (k*Q+r)*t ≤ r*(Q-r) := by grind
  have h₂ : -(Q*(k*t+h) - (k*Q+r)*t) ≤ r*(Q-r) := by grind
  unfold mag
  omega

theorem permutation_peak (Q r : Int) : r*(Q-r) ≤ Q^2 / 4 := by
  have h : 0 ≤ (Q-2*r)*(Q-2*r) := by
    by_cases hp : 0 ≤ Q-2*r
    · exact Int.mul_nonneg hp hp
    · have hn : 0 ≤ -(Q-2*r) := by omega
      rw [← Int.neg_mul_neg]
      exact Int.mul_nonneg hn hn
  rw [Int.le_ediv_iff_mul_le (by decide : (0 : Int) < 4)]
  grind

/-- The selected set of the r visited cells attains this bound. -/
theorem visited_peak (Q r k : Int) : Q*(k*r+r) - (k*Q+r)*r = r*(Q-r) := by
  grind

/-- For an arbitrary period with k copies per cell use the actual subset size. -/
theorem balanced_test (Q t k r h : Int) (ht : 0 ≤ t) (ht' : t ≤ Q)
    (hp : 0 ≤ h) (hh : h ≤ r) (ha : h ≤ k*t) (hc : r-h ≤ k*(Q-t)) :
    mag (Q*h - r*t) ≤ k*(t*(Q-t)) := by
  have ha₁ := Int.mul_nonneg (Int.sub_nonneg_of_le ht') (Int.sub_nonneg_of_le ha)
  have ha₂ := Int.mul_nonneg ht (Int.sub_nonneg_of_le hh)
  have hc₁ := Int.mul_nonneg (Int.sub_nonneg_of_le ht') hp
  have hc₂ := Int.mul_nonneg ht (Int.sub_nonneg_of_le hc)
  have hu : Q*h - r*t ≤ k*(t*(Q-t)) := by grind
  have hl : -(Q*h - r*t) ≤ k*(t*(Q-t)) := by grind
  unfold mag
  omega

theorem grouped_attains (Q t k : Int) : Q*(k*t) - (k*t)*t = k*(t*(Q-t)) := by
  grind

/-- Prefix data need only describe the final partial period. -/
theorem balanced_weighted (n : Nat) (f w : Nat → Int) (Q t k : Int)
    (hn : 0 < n) (ht : 0 ≤ t) (ht' : t ≤ Q) (hk : 0 ≤ k)
    (hp : ∀ i < n, 0 ≤ w i) (hd : ∀ i, i+1 < n → w (i+1) ≤ w i)
    (hb : ∀ i < n, ∃ r h : Int, total (i+1) f = Q*h - r*t ∧
        0 ≤ h ∧ h ≤ r ∧ h ≤ k*t ∧ r-h ≤ k*(Q-t)) :
    mag (total n (fun i => f i * w i)) ≤ k*(Q^2 / 4) * w 0 := by
  apply monotone_bound n f w _ hn hp hd
  intro i hi
  obtain ⟨r,h,he,h₁,h₂,h₃,h₄⟩ := hb i hi
  rw [he]
  exact Int.le_trans (balanced_test Q t k r h ht ht' h₁ h₂ h₃ h₄)
    (Int.mul_le_mul_of_nonneg_left (permutation_peak Q t) hk)

/-- Entries are the centred zero test multiplied by two. -/
def clump (i : Nat) : Int := if i % 8 < 4 then 1 else -1

theorem clumped :
    total 8 clump = 0 ∧ total 4 clump = 4 ∧
    total 8 (fun i => clump i * (if i < 4 then 1 else 0)) = 4 := by
  decide

abbrev Grid := List Nat → Int

def inside : List Nat → List Nat → Prop
  | [], [] => True
  | n::ds, i::is => i < n ∧ inside ds is
  | _, _ => False

def box : List Nat → Grid → Int
  | [], f => f []
  | n::ds, f => total n (fun i => box ds (fun j => f (i::j)))

theorem box_zero (ds : List Nat) : box ds (fun _ => 0) = 0 := by
  induction ds with
  | nil => rfl
  | cons n ds ih => simp only [box, ih, total_zero]

theorem box_add (ds : List Nat) (f g : Grid) :
    box ds (fun i => f i + g i) = box ds f + box ds g := by
  induction ds generalizing f g with
  | nil => rfl
  | cons n ds ih => simp only [box, ih, total_add]

theorem box_scale (ds : List Nat) (c : Int) (f : Grid) :
    box ds (fun i => c * f i) = c * box ds f := by
  induction ds generalizing f with
  | nil => rfl
  | cons n ds ih => simp only [box, ih, total_scale]

theorem mag_box (ds : List Nat) (f g : Grid)
    (h : ∀ i, inside ds i → mag (f i) ≤ g i) :
    mag (box ds f) ≤ box ds g := by
  induction ds generalizing f g with
  | nil => exact h [] trivial
  | cons n ds ih =>
    rw [box, box]
    apply mag_total
    intro i hi
    apply ih
    intro j hj
    exact h (i::j) ⟨hi, hj⟩

theorem peel (n : Nat) (ds : List Nat) (f : Nat → Grid) :
    total n (fun i => box ds (f i)) = box ds (fun j => total n (fun i => f i j)) := by
  induction n with
  | zero => rw [total]; simp only [total, box_zero]
  | succ n ih => simp only [total, ih, box_add]

/-- At address i, pref i f includes the top corner i itself. -/
def pref : List Nat → Grid → Int
  | [], f => f []
  | i::is, f => pref is (fun j => total (i+1) (fun u => f (u::j)))

theorem pref_box (i : List Nat) (f : Grid) :
    pref i f = box (i.map (·+1)) f := by
  induction i generalizing f with
  | nil => rfl
  | cons i is ih =>
    simp only [List.map_cons, box, pref, ih]
    exact (peel _ _ (fun u j => f (u::j))).symm

def mixed : List Nat → Grid → Grid
  | [], w, i => w i
  | n::ds, w, i::is => mixed ds (fun j => drop n (fun u => w (u::j)) i) is
  | _::_, _, [] => 0

/-- All terminal faces are included by zero extension, even at a corner. -/
theorem rectangle (ds : List Nat) (f w : Grid) :
    box ds (fun i => f i * w i) =
    box ds (fun i => pref i f * mixed ds w i) := by
  induction ds generalizing f w with
  | nil => rfl
  | cons n ds ih =>
    rw [box, box, peel]
    calc
      _ = box ds (fun j => total n (fun i =>
          total (i+1) (fun u => f (u::j)) * drop n (fun u => w (u::j)) i)) := by
        apply congrArg (box ds)
        funext j
        exact abel n (fun u => f (u::j)) (fun u => w (u::j))
      _ = total n (fun i => box ds (fun j =>
          total (i+1) (fun u => f (u::j)) * drop n (fun u => w (u::j)) i)) :=
        (peel n ds (fun i j => total (i+1) (fun u => f (u::j)) *
          drop n (fun u => w (u::j)) i)).symm
      _ = _ := by
        apply total_congr
        intro i _
        exact ih (fun j => total (i+1) (fun u => f (u::j))) (fun j =>
          drop n (fun u => w (u::j)) i)

theorem rectangle_bound (ds : List Nat) (f w B : Grid)
    (hb : ∀ i, inside ds i → mag (pref i f) ≤ B i) :
    mag (box ds (fun i => f i * w i)) ≤
    box ds (fun i => B i * mag (mixed ds w i)) := by
  rw [rectangle]
  apply mag_box
  intro i hi
  rw [mag_mul]
  exact Int.mul_le_mul_of_nonneg_right (hb i hi) (by unfold mag; omega)

def tensor : List (Nat → Int) → Grid
  | [], _ => 1
  | f::fs, i::is => f i * tensor fs is
  | _::_, [] => 0

def scan (f : Nat → Int) (i : Nat) := total (i+1) f

theorem tensor_box (ds : List Nat) (fs : List (Nat → Int))
    (hl : ds.length = fs.length) :
    box ds (tensor fs) = ((ds.zip fs).map (fun p => total p.1 p.2)).prod := by
  induction ds generalizing fs with
  | nil => cases fs with
    | nil => rfl
    | cons f fs => simp at hl
  | cons n ds ih =>
    cases fs with
    | nil => simp at hl
    | cons f fs =>
      simp only [List.length_cons, Nat.succ.injEq] at hl
      simp only [box, tensor, box_scale, total_mul, ih fs hl, List.zip_cons_cons,
        List.map_cons, List.prod_cons]

theorem tensor_prefix (i : List Nat) (fs : List (Nat → Int))
    (hl : i.length = fs.length) :
    pref i (tensor fs) = tensor (fs.map scan) i := by
  rw [pref_box]
  induction i generalizing fs with
  | nil => cases fs with
    | nil => rfl
    | cons f fs => simp at hl
  | cons i is ih =>
    cases fs with
    | nil => simp at hl
    | cons f fs =>
      simp only [List.length_cons, Nat.succ.injEq] at hl
      simp only [List.map_cons, box, tensor, box_scale, total_mul, ih fs hl, scan]

theorem inside_length {ds i : List Nat} (h : inside ds i) : i.length = ds.length := by
  induction ds generalizing i with
  | nil => cases i <;> simp_all [inside]
  | cons n ds ih =>
    cases i with
    | nil => contradiction
    | cons k ks =>
      simp only [List.length_cons, Nat.succ.injEq]
      exact ih h.2

theorem product_bound (ds : List Nat) (fs : List (Nat → Int)) (w : Grid)
    (hl : ds.length = fs.length) :
    mag (box ds (fun i => tensor fs i * w i)) ≤
    box ds (fun i => mag (tensor (fs.map scan) i) * mag (mixed ds w i)) := by
  apply rectangle_bound
  intro i hi
  rw [tensor_prefix i fs ((inside_length hi).trans hl)]
  exact Int.le_refl _

/-- A complete zero-sum first axis kills its terminal face with any tail. -/
theorem terminal_zero (n : Nat) (f : Nat → Int) (fs : List (Nat → Int))
    (h : total (n+1) f = 0) (is : List Nat) :
    tensor ((f::fs).map scan) (n::is) = 0 := by
  simp [tensor, scan, h]

theorem mixed_sum (ds : List Nat) (w : Grid) (hp : ∀ n ∈ ds, 0 < n) :
    box ds (mixed ds w) = w (List.replicate ds.length 0) := by
  induction ds generalizing w with
  | nil => rfl
  | cons n ds ih =>
    have hn := hp n (by simp)
    have hd : ∀ m ∈ ds, 0 < m := fun m hm => hp m (by simp [hm])
    simp only [box, mixed, ih _ hd, List.length_cons, List.replicate_succ]
    exact drop_sum n (fun u => w (u :: List.replicate ds.length 0)) hn

theorem positive_mixed_bound (ds : List Nat) (f w : Grid) (B : Int)
    (hp : ∀ n ∈ ds, 0 < n) (hw : ∀ i, inside ds i → 0 ≤ mixed ds w i)
    (hb : ∀ i, inside ds i → mag (pref i f) ≤ B) :
    mag (box ds (fun i => f i * w i)) ≤ B * w (List.replicate ds.length 0) := by
  rw [rectangle]
  calc
    _ ≤ box ds (fun i => B * mixed ds w i) := by
      apply mag_box
      intro i hi
      have ha : mag (mixed ds w i) = mixed ds w i := Int.natAbs_of_nonneg (hw i hi)
      rw [mag_mul, ha]
      exact Int.mul_le_mul_of_nonneg_right (hb i hi) (hw i hi)
    _ = _ := by rw [box_scale, mixed_sum ds w hp]

/-- A rectangular step includes all addresses below or equal to its corner. -/
def stair : List Nat → Grid
  | [], _ => 1
  | m::ms, i::is => if i ≤ m then stair ms is else 0
  | _::_, [] => 0

theorem mixed_zero (ds i : List Nat) : mixed ds (fun _ => 0) i = 0 := by
  induction ds generalizing i with
  | nil => rfl
  | cons n ds ih =>
    cases i with
    | nil => rfl
    | cons i is =>
      simp only [mixed]
      have h : drop n (fun _ => 0) i = 0 := by simp [drop, pad]
      simp only [h, ih]

theorem stair_drop (n m i : Nat) (x : Int) (hm : m < n) (hi : i < n) :
    drop n (fun u => if u ≤ m then x else 0) i = if i = m then x else 0 := by
  simp only [drop, pad, ite_eq_left hi]
  split <;> split <;> split <;> try split <;> omega
  all_goals omega

theorem stair_mixed (ds m i : List Nat) (hm : inside ds m) (hi : inside ds i) :
    mixed ds (stair m) i = if i = m then 1 else 0 := by
  induction ds generalizing m i with
  | nil =>
    cases m with
    | cons _ _ => contradiction
    | nil =>
      cases i with
      | cons _ _ => contradiction
      | nil => rfl
  | cons n ds ih =>
    cases m with
    | nil => contradiction
    | cons m ms =>
      cases i with
      | nil => contradiction
      | cons i is =>
        simp only [mixed, stair, stair_drop n m i _ hm.1 hi.1]
        by_cases h : i = m
        · simp only [h, ite_true, ih ms is hm.2 hi.2, List.cons.injEq, true_and]
        · simp [h, mixed_zero]

theorem total_point (n m : Nat) (f : Nat → Int) (hm : m < n) :
    total n (fun i => if i = m then f i else 0) = f m := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [total]
    by_cases h : n = m
    · have hzero := total_congr n (fun i => if i = m then f i else 0) (fun _ => 0)
        (fun i hi => by rw [ite_eq_right (by omega : i ≠ m)])
      rw [hzero, total_zero, h]
      simp
    · rw [ih (by omega), ite_eq_right h, Int.add_zero]

theorem box_point (ds m : List Nat) (f : Grid) (hm : inside ds m) :
    box ds (fun i => if i = m then f i else 0) = f m := by
  induction ds generalizing m f with
  | nil =>
    cases m with
    | nil => rfl
    | cons _ _ => contradiction
  | cons n ds ih =>
    cases m with
    | nil => contradiction
    | cons m ms =>
      rw [box, ← total_point n m (fun i => f (i::ms)) hm.1]
      apply total_congr
      intro i _
      by_cases h : i = m
      · simp only [h, List.cons.injEq, true_and, ite_true]
        exact ih ms (fun j => f (m::j)) hm.2
      · simp [h, box_zero]

theorem box_congr (ds : List Nat) (f g : Grid) (h : ∀ i, inside ds i → f i = g i) :
    box ds f = box ds g := by
  induction ds generalizing f g with
  | nil => exact h [] trivial
  | cons n ds ih =>
    simp only [box]
    apply total_congr
    intro i hi
    apply ih
    intro j hj
    exact h (i::j) ⟨hi,hj⟩

theorem stair_attains (ds m : List Nat) (f : Grid) (hm : inside ds m) :
    box ds (fun i => f i * stair m i) = pref m f := by
  rw [rectangle, ← box_point ds m (fun i => pref i f) hm]
  apply box_congr
  intro i hi
  rw [stair_mixed ds m i hm hi]
  split <;> simp

/-- Coordinatewise monotonicity alone does not ensure a positive mixed drop. -/
def elbow : Grid
  | [i,j] => if i+j ≤ 1 then 1 else 0
  | _ => 0

theorem elbow_mixed :
    mixed [2,2] elbow [0,0] = -1 ∧ mixed [2,2] elbow [1,0] = 1 ∧
    mixed [2,2] elbow [0,1] = 1 ∧ mixed [2,2] elbow [1,1] = 0 := by
  decide

def reciprocal : Grid
  | [i,j] => 6 / ((i : Int) + j + 1)
  | _ => 0

def alternating (i : Nat) : Int := if i % 2 = 0 then 1 else -1

theorem checker :
    mixed [2,2] reciprocal [0,0] = 2 ∧
    box [2,2] (fun i => tensor [alternating,alternating] i * reciprocal i) = 2 := by
  decide

#print axioms total_congr
#print axioms total_zero
#print axioms total_add
#print axioms total_scale
#print axioms total_mul
#print axioms mag_mul
#print axioms mag_add
#print axioms mag_total
#print axioms telescope
#print axioms drop_sum
#print axioms abel_edge
#print axioms abel
#print axioms drops_nonneg
#print axioms monotone_bound
#print axioms step_attains
#print axioms permutation_test
#print axioms permutation_peak
#print axioms visited_peak
#print axioms balanced_test
#print axioms grouped_attains
#print axioms balanced_weighted
#print axioms clumped
#print axioms box_zero
#print axioms box_add
#print axioms box_scale
#print axioms mag_box
#print axioms peel
#print axioms pref_box
#print axioms rectangle
#print axioms rectangle_bound
#print axioms tensor_box
#print axioms tensor_prefix
#print axioms inside_length
#print axioms product_bound
#print axioms terminal_zero
#print axioms mixed_sum
#print axioms positive_mixed_bound
#print axioms mixed_zero
#print axioms stair_drop
#print axioms stair_mixed
#print axioms total_point
#print axioms box_point
#print axioms box_congr
#print axioms stair_attains
#print axioms elbow_mixed
#print axioms checker

end Primorial.AbelBox
