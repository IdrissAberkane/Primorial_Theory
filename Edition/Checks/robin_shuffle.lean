import Std

/-! The shuffled Robin pair, HARM.THM009. Exact rational optimization.

An exchangeable array assigns weight w i to *each word* with i zeros.
For a fixed prefix with i zeros, sum over all completions of length k.
the first branch appends one and the second appends zero. This counts
every completion, with multiplicity for words of the same type.
-/
namespace Primorial.Edition.RobinShuffle

def total (w : Nat → Rat) : Nat → Nat → Rat
  | 0, i => w i
  | k+1, i => total w k i + total w k (i+1)

-- Tail length n means a total length of n+2. The three equalities
-- prescribe 11, either of 10 and 01, and 00 respectively.
def extendsPair (n : Nat) (b : Rat) (w : Nat → Rat) : Prop :=
  total w n 0 = b ∧ 2 * total w n 1 = 1-b ∧ total w n 2 = 0

def debt (x : Rat) := max 0 (-x)
def negative (n : Nat) (w : Nat → Rat) :=
  total (fun i => debt (w i)) (n+2) 0

def minimum (n : Nat) (b cost : Rat) : Prop :=
  (∀ w, extendsPair n b w → cost ≤ negative n w) ∧
  (∃ w, extendsPair n b w ∧ negative n w = cost)

def N₃ (b : Rat) := max 0 ((1-3*b)/2)
def N₄ (b : Rat) := max (N₃ b) ((1-2*b)/3)

theorem normalized (n : Nat) (b : Rat) (w : Nat → Rat)
    (h : extendsPair n b w) : total w (n+2) 0 = 1 := by
  unfold extendsPair at h
  rw [total, total, total]
  grind

private theorem bounds (x : Rat) : 0 ≤ debt x ∧ -x ≤ debt x := by
  simp [debt, Rat.max_def]
  grind

theorem lowerThree (b : Rat) (w : Nat → Rat) (h : extendsPair 1 b w) :
    N₃ b ≤ negative 1 w := by
  have a := bounds (w 0)
  have c := bounds (w 1)
  have d := bounds (w 2)
  have e := bounds (w 3)
  simp [extendsPair, total] at h
  simp [negative, total, N₃, Rat.max_def]
  grind

theorem lowerFour (b : Rat) (w : Nat → Rat) (h : extendsPair 2 b w) :
    N₄ b ≤ negative 2 w := by
  have a := bounds (w 0)
  have c := bounds (w 1)
  have d := bounds (w 2)
  have e := bounds (w 3)
  have f := bounds (w 4)
  simp [extendsPair, total] at h
  simp [negative, total, N₄, N₃, Rat.max_def]
  grind

-- Weights per word at zero counts 0,1,2,3,4.
def row (a b c d e : Rat) : Nat → Rat
  | 0 => a
  | 1 => b
  | 2 => c
  | 3 => d
  | 4 => e
  | _ => 0

theorem three (b : Rat) (lo : 0 ≤ b) (hi : b ≤ 1) : minimum 1 b (N₃ b) := by
  refine ⟨lowerThree b, ?_⟩
  by_cases h : 1 ≤ 3*b
  · refine ⟨row ((3*b-1)/2) ((1-b)/2) 0 0 0, ?_⟩
    simp [extendsPair, negative, total, row, debt, N₃, Rat.max_def]
    grind
  · refine ⟨row 0 b ((1-3*b)/2) ((3*b-1)/2) 0, ?_⟩
    simp [extendsPair, negative, total, row, debt, N₃, Rat.max_def]
    grind

theorem four (b : Rat) (_lo : 0 ≤ b) (hi : b ≤ 1) : minimum 2 b (N₄ b) := by
  refine ⟨lowerFour b, ?_⟩
  by_cases h : 1 ≤ 2*b
  · refine ⟨row (2*b-1) ((1-b)/2) 0 0 0, ?_⟩
    simp [extendsPair, negative, total, row, debt, N₄, N₃, Rat.max_def]
    grind
  by_cases g : 1 ≤ 5*b
  · refine ⟨row 0 ((5*b-1)/6) ((1-2*b)/3) 0 ((2*b-1)/3), ?_⟩
    simp [extendsPair, negative, total, row, debt, N₄, N₃, Rat.max_def]
    grind
  · refine ⟨row ((5*b-1)/4) 0 ((1-b)/4) 0 ((b-1)/4), ?_⟩
    simp [extendsPair, negative, total, row, debt, N₄, N₃, Rat.max_def]
    grind

theorem two (b : Rat) (lo : 0 ≤ b) (hi : b ≤ 1) : minimum 0 b 0 := by
  constructor
  · intro w _
    have a := bounds (w 0)
    have c := bounds (w 1)
    have d := bounds (w 2)
    simp [negative, total]
    grind
  · refine ⟨row b ((1-b)/2) 0 0 0, ?_⟩
    simp [extendsPair, negative, total, row, debt, Rat.max_def]
    grind

theorem fourStrict (b b₀ : Rat) (bench : 2*b₀ < 1) :
    N₄ b < N₄ b₀ ↔ b₀ < b := by
  simp [N₄, N₃, Rat.max_def]
  grind

/-- Rational comparison after clearing the two positive denominators.
    The input r is the ratio to the Robin threshold. -/
theorem fourComparison (a r b b₀ : Rat) (ha : 0 < a) (small : 3*a < 2)
    (le : a ≤ r) (obs : b*(1+r-a) = a) (bench : b₀*(2-a) = a) :
    N₄ b < N₄ b₀ ↔ r < 1 := by
  have pos : 0 < 2-a := by grind
  have ok : 2*b₀ < 1 := by
    apply (Rat.mul_lt_mul_right pos).mp
    grind
  rw [fourStrict b b₀ ok]
  have pos' : 0 < 1+r-a := by grind
  rw [← Rat.mul_lt_mul_right pos', ← Rat.mul_lt_mul_right pos]
  have e : b₀*(1+r-a)*(2-a) = a*(1+r-a) := by grind
  rw [e, obs]
  rw [Rat.mul_lt_mul_left ha]
  grind

theorem threeFails (a b₀ : Rat) (high : 1 < 2*a) (lo : 3*a < 2)
    (bench : b₀*(2-a) = a) :
    b₀ < a ∧ N₃ a = 0 ∧ N₃ b₀ = 0 ∧ N₄ a < N₄ b₀ := by
  have h := fourComparison a a a b₀ (by grind) lo (by grind) (by grind) bench
  have pos : 0 < 2-a := by grind
  have ok : 2*b₀ < 1 := by apply (Rat.mul_lt_mul_right pos).mp; grind
  have bound : 1 < 3*b₀ := by apply (Rat.mul_lt_mul_right pos).mp; grind
  simp [N₃, Rat.max_def]
  grind

theorem lowBranch (b b₀ : Rat) (h : 5*b ≤ 1) (h₀ : 5*b₀ ≤ 1) :
    N₄ b₀ - N₄ b = N₃ b₀ - N₃ b ∧
    4*(N₄ b₀ - N₄ b) = 3*((1-2*b₀) - (1-2*b)) := by
  simp [N₄, N₃, Rat.max_def]
  grind

/-- Nonnegative extensions at all lengths. -/
def possible (n : Nat) (b : Rat) : Prop :=
  ∃ w, (∀ i, 0 ≤ w i) ∧ extendsPair n b w

private theorem totalNonneg (w : Nat → Rat) (hw : ∀ i, 0 ≤ w i) (n i : Nat) :
    0 ≤ total w n i := by
  induction n generalizing i with
  | zero => exact hw i
  | succ n ih =>
    rw [total]
    exact Rat.add_nonneg (ih i) (ih (i+1))

private theorem noDouble (w : Nat → Rat) (hw : ∀ i, 0 ≤ w i)
    (n : Nat) (h : total w n 2 = 0) :
    total w n 1 = w 1 ∧ total w n 0 = w 0 + (n : Rat)*w 1 := by
  induction n with
  | zero => simp [total, Rat.add_zero]
  | succ n ih =>
    rw [total] at h
    have u := totalNonneg w hw n 2
    have v := totalNonneg w hw n (2+1)
    have z : total w n 2 = 0 := by grind
    obtain ⟨hl, hr⟩ := ih z
    rw [total, total]
    grind

private theorem sparse (x y : Rat) (n : Nat) :
    total (row x y 0 0 0) n 0 = x + (n:Rat)*y ∧
    total (row x y 0 0 0) n 1 = y ∧
    ∀ i, total (row x y 0 0 0) n (i+2) = 0 := by
  induction n with
  | zero =>
    simp [total, row, Rat.add_zero]
    intro i
    match i with
    | 0 | 1 | 2 | _+3 => rfl
  | succ n ih =>
    obtain ⟨hx, hy, hz⟩ := ih
    refine ⟨?_, ?_, ?_⟩
    · rw [total, hx, hy]
      grind
    · rw [total, hy, hz 0]
      grind
    · intro i
      rw [total, hz i, hz (i+1)]
      grind

theorem positiveCriterion (n : Nat) (b : Rat) (hb : b ≤ 1) :
    possible n b ↔ ((n : Rat)+2)*(1-b) ≤ 2 := by
  constructor
  · rintro ⟨w, hw, h₀, h₁, h₂⟩
    have h := hw 0
    obtain ⟨u, v⟩ := noDouble w hw n h₂
    have e : ((n:Rat)+2)*(1-b) = 2-2*w 0 := by grind
    rw [e]
    grind
  · intro test
    let x := b - (n:Rat)*((1-b)/2)
    let y := (1-b)/2
    have hx : 0 ≤ x := by unfold x; grind
    have hy : 0 ≤ y := by unfold y; grind
    refine ⟨row x y 0 0 0, ?_, ?_⟩
    · intro i
      match i with
      | 0 => exact hx
      | 1 => exact hy
      | 2 | 3 | 4 | _+5 => exact Rat.le_refl
    · obtain ⟨u, v, z⟩ := sparse x y n
      unfold extendsPair
      rw [u, v, z 0]
      unfold x y
      grind

/-! HARM.LEM002. A finite list of signed rational masses and rational
Bernoulli parameters. Its three moment sums characterize the same pair.
The written proof also allows arbitrary finite signed measures. -/

abbrev Mix := List (Rat × Rat)

def mass (xs : Mix) := (xs.map fun p => p.1).sum
def first (xs : Mix) := (xs.map fun p => p.1 * p.2).sum
def second (xs : Mix) := (xs.map fun p => p.1 * p.2 * p.2).sum
def charge (xs : Mix) := (xs.map fun p => debt p.1).sum

def valid (xs : Mix) := ∀ p ∈ xs, 0 ≤ p.2 ∧ p.2 ≤ 1

def mixPair (b : Rat) (xs : Mix) : Prop :=
  valid xs ∧ mass xs = 1 ∧ 2*first xs = 1+b ∧ second xs = b

def mixMinimum (b cost : Rat) : Prop :=
  (∀ xs, mixPair b xs → cost ≤ charge xs) ∧
  (∃ xs, mixPair b xs ∧ charge xs = cost)

private theorem atom (w x m : Rat) (lo : 0 ≤ x) (hi : x ≤ m) :
    0 ≤ w*x + m*debt w := by
  by_cases h : 0 ≤ w
  · have a := Rat.mul_nonneg h lo
    simp [debt, Rat.max_def]
    grind
  · have a := Rat.mul_le_mul_of_nonneg_right hi (show 0 ≤ -w by grind)
    have e : debt w = -w := by simp [debt, Rat.max_def]; grind
    rw [e]
    grind

theorem dual (xs : Mix) (h : valid xs) (a c d m : Rat)
    (test : ∀ t : Rat, 0 ≤ t → t ≤ 1 →
      0 ≤ a + c*t + d*t*t ∧ a + c*t + d*t*t ≤ m) :
    0 ≤ a*mass xs + c*first xs + d*second xs + m*charge xs := by
  induction xs with
  | nil => simp [mass, first, second, charge]; grind
  | cons p xs ih =>
    have hv := h p (by simp)
    have ht := test p.2 hv.1 hv.2
    have single := atom p.1 _ m ht.1 ht.2
    have rest := ih (fun q hq => h q (by simp [hq]))
    simp only [mass, first, second, charge, List.map_cons, List.sum_cons] at *
    grind

private theorem square (x : Rat) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Rat.mul_nonneg h h
  · have n : 0 ≤ -x := by grind
    have a := Rat.mul_nonneg n n
    grind

theorem linearLower (b : Rat) (xs : Mix) (h : mixPair b xs) :
    1-2*b ≤ charge xs := by
  obtain ⟨hv, hm, hf, hs⟩ := h
  have bound := dual xs hv 1 (-4) 4 1 (by
    intro t ht ht'
    have h₁ := square (1-2*t)
    have h₂ := Rat.mul_nonneg ht (show 0 ≤ 1-t by grind)
    grind)
  grind

theorem linearMinimum (b : Rat) (_lo : 0 ≤ b) (hi : 3*b ≤ 1) :
    mixMinimum b (1-2*b) := by
  refine ⟨linearLower b, ⟨[(2*(1-b),1/2), ((b-1)/2,0), ((3*b-1)/2,1)], ?_⟩⟩
  simp [mixPair, valid, mass, first, second, charge, debt, Rat.max_def]
  grind

theorem curvedLower (b s z : Rat) (big : 1 ≤ 3*b) (_hi : b ≤ 1)
    (a : 2*s = 1+b) (e : 2*z = 1-b)
    (xs : Mix) (h : mixPair b xs) : z*z/b ≤ charge xs := by
  obtain ⟨hv, hm, hf, hs⟩ := h
  have bound := dual xs hv (b*b) (-2*b*s) (s*s) (b*b) (by
    intro t ht ht'
    have h₁ := square (b-s*t)
    have h₂ := Rat.mul_nonneg (show 0 ≤ s by grind) ht
    have h₃ := Rat.mul_le_mul_of_nonneg_left ht' (show 0 ≤ s by grind)
    have h₄ := Rat.mul_nonneg h₂ (show 0 ≤ 2*b-s*t by grind)
    grind)
  have eq : b*b*mass xs + (-2*b*s)*first xs + s*s*second xs = -b*z*z := by grind
  rw [eq] at bound
  have pos : 0 < b := by grind
  apply Classical.byContradiction
  intro hn
  have lt : charge xs < z*z/b := by grind
  have less := Rat.mul_lt_mul_of_pos_right lt pos
  rw [Rat.div_mul_cancel (by grind : b ≠ 0)] at less
  have strict := Rat.mul_lt_mul_of_pos_right less pos
  grind

private theorem curvedWitness (b s z w t n : Rat)
    (a : 2*s = 1+b) (e : 2*z = 1-b)
    (hw : w*b = s*s) (ht : t*s = b) (hn : n*b = z*z)
    (big : 1 ≤ 3*b) (hi : b ≤ 1) :
    mixPair b [(w,t),(-n,0)] ∧ charge [(w,t),(-n,0)] = n := by
  have pos : 0 < b := by grind
  have sp : 0 < s := by grind
  have low : 0 ≤ t := by
    by_cases h : t < 0
    · have step := Rat.mul_lt_mul_of_pos_right h sp
      grind
    · grind
  have high : t ≤ 1 := by
    by_cases h : 1 < t
    · have step := Rat.mul_lt_mul_of_pos_right h sp
      grind
    · grind
  have cost : 0 ≤ n := by
    by_cases h : n < 0
    · have step := Rat.mul_lt_mul_of_pos_right h pos
      have sq := square z
      grind
    · grind
  have unit : w-n = 1 := by
    have hh : (w-n)*b = 1*b := by grind
    have step := congrArg (fun x : Rat => x / b) hh
    simpa only [Rat.mul_div_cancel (by grind : b ≠ 0)] using step
  have avg : w*t = s := by
    have hh : w*t*s = s*s := by grind
    have step := congrArg (fun x : Rat => x / s) hh
    simpa only [Rat.mul_div_cancel (by grind : s ≠ 0)] using step
  simp [mixPair, valid, mass, first, second, charge, debt, Rat.max_def]
  grind

theorem curvedMinimum (b s z : Rat) (big : 1 ≤ 3*b) (hi : b ≤ 1)
    (a : 2*s = 1+b) (e : 2*z = 1-b) :
    mixMinimum b (z*z/b) := by
  refine ⟨curvedLower b s z big hi a e, ⟨[(s*s/b,b/s),(- (z*z/b),0)], ?_⟩⟩
  exact curvedWitness b s z _ _ _ a e
    (Rat.div_mul_cancel (by grind)) (Rat.div_mul_cancel (by grind))
    (Rat.div_mul_cancel (by grind)) big hi

def curve (b : Rat) := ((1-b)/2) * ((1-b)/2) / b
def independentCost (b : Rat) := if 3*b ≤ 1 then 1-2*b else curve b

theorem independentMinimum (b : Rat) (lo : 0 ≤ b) (hi : b ≤ 1) :
    mixMinimum b (independentCost b) := by
  unfold independentCost
  split
  · exact linearMinimum b lo (by grind)
  · exact curvedMinimum b ((1+b)/2) ((1-b)/2) (by grind) hi (by grind) (by grind)

private theorem curveStrict (x y : Rat) (lo : 0 < x) (lt : x < y) (hi : y ≤ 1) :
    curve y < curve x := by
  have pos : 0 < y := by grind
  have a : curve x * x = ((1-x)/2) * ((1-x)/2) :=
    Rat.div_mul_cancel (by grind)
  have b : curve y * y = ((1-y)/2) * ((1-y)/2) :=
    Rat.div_mul_cancel (by grind)
  have eq : 4*((curve x - curve y)*(x*y)) = (y-x)*(1-x*y) := by grind
  have cap := Rat.mul_le_mul_of_nonneg_left hi (show 0 ≤ x by grind)
  have test := Rat.mul_pos (show 0 < y-x by grind) (show 0 < 1-x*y by grind)
  rw [← eq] at test
  apply (Rat.mul_lt_mul_right (Rat.mul_pos lo pos)).mp
  grind

theorem independentStrict (x y : Rat) (lt : x < y) (hi : y ≤ 1) :
    independentCost y < independentCost x := by
  unfold independentCost
  by_cases small : 3*y ≤ 1
  · rw [ite_eq_left small, ite_eq_left (by grind)]
    grind
  rw [ite_eq_right small]
  split
  · have u := curveStrict (1/3) y (by decide +kernel) (by grind) hi
    rw [show curve (1/3) = 1/3 by decide +kernel] at u
    grind
  · exact curveStrict x y (by grind) lt hi

theorem independentComparison (a r b b₀ : Rat) (ha : 0 < a) (small : 3*a < 2)
    (le : a ≤ r) (obs : b*(1+r-a) = a) (bench : b₀*(2-a) = a) :
    independentCost b < independentCost b₀ ↔ r < 1 := by
  have pos : 0 < 2-a := by grind
  have ok : 2*b₀ < 1 := by apply (Rat.mul_lt_mul_right pos).mp; grind
  have upper : b < 1 := by
    apply (Rat.mul_lt_mul_right (show 0 < 1+r-a by grind)).mp
    grind
  rw [← fourComparison a r b b₀ ha small le obs bench, fourStrict b b₀ ok]
  constructor
  · intro test
    by_cases h : b < b₀
    · have h' := independentStrict b b₀ h (by grind)
      grind
    · grind
  · intro h
    exact independentStrict b₀ b h (by grind)

theorem tieAt10080 :
    N₃ (105/311) = 0 ∧ N₄ (105/311) = 101/933 ∧
    independentCost (105/311) = 103^2/(311*105) := by decide +kernel

/-- Marginalizing one position cannot increase negative mass. -/
def project (w : Nat → Rat) (i : Nat) := w i + w (i+1)

private theorem projectedTotal (w : Nat → Rat) (k i : Nat) :
    total (project w) k i = total w (k+1) i := by
  induction k generalizing i with
  | zero => rfl
  | succ k ih =>
    rw [total, ih, ih, ← total]

private theorem projectedDebt (w : Nat → Rat) (k i : Nat) :
    total (fun j => debt (project w j)) k i ≤
      total (fun j => debt (w j)) (k+1) i := by
  induction k generalizing i with
  | zero =>
    simp [project, total, debt, Rat.max_def]
    grind
  | succ k ih =>
    have u := ih i
    have v := ih (i+1)
    rw [total, total]
    grind

theorem marginal (w : Nat → Rat) (n : Nat) (b : Rat)
    (h : extendsPair (n+1) b w) :
    extendsPair n b (project w) ∧ negative n (project w) ≤ negative (n+1) w := by
  refine ⟨?_, projectedDebt w (n+2) 0⟩
  unfold extendsPair
  rw [projectedTotal, projectedTotal, projectedTotal]
  exact h

/-- An independent atom of parameter t has per-word probabilities
    t², t(1−t), (1−t)² at the three zero counts. -/
def mixedWord (xs : Mix) (i : Nat) : Rat :=
  (xs.map fun p =>
    p.1 * row (p.2*p.2) (p.2*(1-p.2)) ((1-p.2)*(1-p.2)) 0 0 i).sum

private theorem mixedEntries (xs : Mix) :
    mixedWord xs 0 = second xs ∧
    mixedWord xs 1 = first xs - second xs ∧
    mixedWord xs 2 = mass xs - 2*first xs + second xs := by
  induction xs with
  | nil => simp [mixedWord, mass, first, second]; grind
  | cons p xs ih =>
    simp only [mixedWord, mass, first, second, List.map_cons, List.sum_cons, row] at *
    grind

theorem pairOfMoments (xs : Mix) (b : Rat) :
    mixPair b xs ↔ valid xs ∧ extendsPair 0 b (mixedWord xs) := by
  obtain ⟨u, v, t⟩ := mixedEntries xs
  simp [mixPair, extendsPair, total, u, v, t]
  grind

end Primorial.Edition.RobinShuffle
