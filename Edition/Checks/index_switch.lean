import Std

/-! A transposition on a shared prime, then the two rows of (209).

For each fixed choice of all other digits take a row with its old mass
and the two success indicators at the phases to be exchanged. The prime
digit is uniform and independent of the old digits. The mass of a
successful cell is proportional to the row weight. The normalizer D is
the sum of cell weights over ALL successful cells at ALL phases.
All comparisons through "gap" are before division by D.
-/
namespace Primorial.Edition.IndexSwitch

structure Row where
  weight : Rat
  left : Bool
  right : Bool

def mass (x : Row) (b : Bool) : Rat := if b then x.weight else 0
def leftOnly (x : Row) : Rat := mass x (x.left && !x.right)
def rightOnly (x : Row) : Rat := mass x (x.right && !x.left)
def sumOf (xs : List Row) (f : Row → Rat) : Rat := (xs.map f).sum

-- Total variation on old outcomes and the prime digit counts the
-- absolute change at one column. The other column gives the same amount.
def fine (xs : List Row) : Rat :=
  sumOf xs (fun x => (mass x x.left - mass x x.right).abs)
def difference (xs : List Row) : Rat :=
  sumOf xs (fun x => mass x x.left) - sumOf xs (fun x => mass x x.right)
def coarse (xs : List Row) : Rat := (difference xs).abs

private theorem next (x : Row) (xs : List Row) (f : Row → Rat) :
    sumOf (x :: xs) f = f x + sumOf xs f := by
  simp [sumOf]

theorem signed (xs : List Row) :
    difference xs = sumOf xs leftOnly - sumOf xs rightOnly := by
  unfold difference
  induction xs with
  | nil => simp [sumOf]
  | cons x xs ih =>
    simp only [next]
    have h : mass x x.left - mass x x.right = leftOnly x - rightOnly x := by
      cases x with
      | mk w l r => cases l <;> cases r <;> simp [mass, leftOnly, rightOnly] <;> grind
    grind

theorem fineSum (xs : List Row) (ok : ∀ x ∈ xs, 0 ≤ x.weight) :
    fine xs = sumOf xs leftOnly + sumOf xs rightOnly := by
  unfold fine
  induction xs with
  | nil => simp [sumOf, Rat.zero_add]
  | cons x xs ih =>
    rw [next, next, next, ih (fun y hy => ok y (by simp [hy]))]
    have hx := ok x (by simp)
    have h : (mass x x.left - mass x x.right).abs = leftOnly x + rightOnly x := by
      cases x with
      | mk w l r =>
        change 0 ≤ w at hx
        cases l <;> cases r <;> simp [mass, leftOnly, rightOnly]
        all_goals first
          | rw [Rat.abs_of_nonneg (by grind)]; grind
          | rw [Rat.abs_of_nonpos (by grind)]; grind
    grind

theorem gap (xs : List Row) (ok : ∀ x ∈ xs, 0 ≤ x.weight) :
    fine xs = coarse xs + 2 * min (sumOf xs leftOnly) (sumOf xs rightOnly) := by
  unfold coarse
  rw [signed, fineSum xs ok, Rat.min_def]
  split
  next h => rw [Rat.abs_of_nonpos (by grind)]; grind
  next h => rw [Rat.abs_of_nonneg (by grind)]; grind

theorem conditionalGap (xs : List Row) (ok : ∀ x ∈ xs, 0 ≤ x.weight)
    (D : Rat) (hD : 0 < D) :
    (fine xs / D - coarse xs / D)*D = 2 * min (sumOf xs leftOnly) (sumOf xs rightOnly) := by
  have hne : D ≠ 0 := by grind
  have h₁ := Rat.div_mul_cancel (a := fine xs) hne
  have h₂ := Rat.div_mul_cancel (a := coarse xs) hne
  have h := gap xs ok
  grind

theorem preserves (xs : List Row) (ok : ∀ x ∈ xs, 0 ≤ x.weight) :
    fine xs = 0 ↔ ∀ x ∈ xs, 0 < x.weight → x.left = x.right := by
  unfold fine
  induction xs with
  | nil => simp [sumOf]
  | cons x xs ih =>
    rw [next]
    have hx := ok x (by simp)
    have ht := ih (fun y hy => ok y (by simp [hy]))
    have hsum (ys : List Row) : 0 ≤
        sumOf ys (fun y => (mass y y.left - mass y y.right).abs) := by
      induction ys with
      | nil => simp [sumOf]
      | cons y ys ih' => rw [next]; exact Rat.add_nonneg Rat.abs_nonneg ih'
    have h : (mass x x.left - mass x x.right).abs = 0 ↔
        (0 < x.weight → x.left = x.right) := by
      cases x with
      | mk w l r =>
        change 0 ≤ w at hx
        cases l <;> cases r <;> simp [mass] <;> grind
    have h₁ : 0 ≤ (mass x x.left - mass x x.right).abs := Rat.abs_nonneg
    have h₂ := hsum xs
    rw [List.forall_mem_cons]
    grind

theorem preservesColumn (xs : List Row) :
    coarse xs = 0 ↔
      sumOf xs (fun x => mass x x.left) = sumOf xs (fun x => mass x x.right) := by
  simp [coarse, difference]
  grind

/-! Two index rows with one common prime.

The private hit indicators i,j are independent with rates a,b.
They are independent of the two shared hit indicators s,t on a single
prime digit. Those have rates u,v and joint hit probability d.
A single shared prime may serve either row, but can be used only once.
-/
def matched (i j s t : Bool) : Bool := (i && j) || (i && t) || (j && s)
def covered (i j s t : Bool) : Bool := (i || s) && (j || t)

theorem lost (i j s t : Bool) :
    (covered i j s t && !matched i j s t) = (!i && !j && s && t) := by
  cases i <;> cases j <;> cases s <;> cases t <;> rfl

def event (p : Bool) : Rat := if p then 1 else 0

def atDigit (a b : Rat) (s t : Bool) (f : Bool → Bool → Bool → Bool → Bool) : Rat :=
  a*b*event (f true true s t) + a*(1-b)*event (f true false s t) +
  (1-a)*b*event (f false true s t) + (1-a)*(1-b)*event (f false false s t)

def rate (a b u v d : Rat) (f : Bool → Bool → Bool → Bool → Bool) : Rat :=
  d*atDigit a b true true f + (u-d)*atDigit a b true false f +
  (v-d)*atDigit a b false true f + (1-u-v+d)*atDigit a b false false f

theorem matching (a b u v d : Rat) :
    rate a b u v d matched = a*b + u*(1-a)*b + v*a*(1-b) := by
  simp [rate, atDigit, event, matched]
  grind

theorem coverage (a b u v d : Rat) :
    rate a b u v d covered = rate a b u v d matched + (1-a)*(1-b)*d := by
  rw [matching]
  simp [rate, atDigit, event, covered]
  grind

theorem marginalProduct (a b u v d : Rat) :
    (a+(1-a)*u)*(b+(1-b)*v) =
      rate a b u v d matched + (1-a)*(1-b)*u*v := by
  rw [matching]
  grind

theorem covariance (a b u v d : Rat) :
    rate a b u v d covered - (a+(1-a)*u)*(b+(1-b)*v) =
      (1-a)*(1-b)*(d-u*v) := by
  rw [coverage, marginalProduct a b u v d]
  grind

-- Uniform digit. Initially the requests differ. Copying one onto
-- the other leaves the matching probability fixed and increases coverage.
theorem copy (a b w : Rat) :
    rate a b w w 0 matched = a*b + w*(a*(1-b)+b*(1-a)) ∧
    rate a b w w w matched = rate a b w w 0 matched ∧
    rate a b w w w covered = rate a b w w 0 covered + (1-a)*(1-b)*w := by
  rw [coverage, coverage, matching, matching]
  grind

-- For distinct requests the left phase gives the shared hit to
-- row two, the right phase to row one. At any other phase both miss.
theorem threeColumns (a b : Rat) :
    atDigit a b false true matched = a ∧
    atDigit a b true false matched = b ∧
    atDigit a b false false matched = a*b := by
  simp [atDigit, event, matched]
  grind

def pairCell (p : Rat) (i j : Bool) : Row :=
  ⟨p, matched i j false true, matched i j true false⟩

def phases (a b : Rat) : List Row :=
  [pairCell (a*b) true true, pairCell (a*(1-b)) true false,
   pairCell ((1-a)*b) false true, pairCell ((1-a)*(1-b)) false false]

theorem switchLoss (a b : Rat) :
    sumOf (phases a b) leftOnly = a*(1-b) ∧
    sumOf (phases a b) rightOnly = b*(1-a) := by
  simp [sumOf, phases, leftOnly, rightOnly, pairCell, matched, mass]
  grind

private theorem phasesOk (a b : Rat) (ha : 0 ≤ a) (ha' : a ≤ 1) (hb : 0 ≤ b) (hb' : b ≤ 1) :
    ∀ x ∈ phases a b, 0 ≤ x.weight := by
  intro x hx
  simp [phases] at hx
  rcases hx with rfl | rfl | rfl | rfl
  all_goals exact Rat.mul_nonneg (by grind) (by grind)

theorem switch (a b : Rat) (ha : 0 ≤ a) (ha' : a ≤ 1) (hb : 0 ≤ b) (hb' : b ≤ 1) :
    fine (phases a b) = a*(1-b)+b*(1-a) ∧ coarse (phases a b) = (a-b).abs := by
  have ok := phasesOk a b ha ha' hb hb'
  have h := switchLoss a b
  unfold coarse
  rw [fineSum _ ok, signed, h.1, h.2, show a*(1-b)-b*(1-a)=a-b by grind]
  exact ⟨rfl,rfl⟩

-- After conditioning on a successful matching, divide by the total
-- mass D of successful cells. Here the prime has q equally likely digits.
def normalizer (a b q : Rat) : Rat := q * rate a b (1/q) (1/q) 0 matched

theorem cells (a b q : Rat) (hq : 0 < q) :
    normalizer a b q = a + b + (q-2)*a*b := by
  have inv : 1/q*q = 1 := Rat.div_mul_cancel (by grind)
  unfold normalizer
  rw [matching]
  grind

theorem conditioned (a b q : Rat) (ha : 0 ≤ a) (ha' : a ≤ 1) (hb : 0 ≤ b) (hb' : b ≤ 1)
    (hq : 0 < q) (hD : 0 < normalizer a b q) :
    let D := a+b+(q-2)*a*b
    fine (phases a b) / normalizer a b q = (a*(1-b)+b*(1-a))/D ∧
    coarse (phases a b) / normalizer a b q = (a-b).abs/D ∧
    (fine (phases a b)/D - coarse (phases a b)/D)*D =
      2 * min (a*(1-b)) (b*(1-a)) := by
  dsimp only
  rw [cells _ _ _ hq] at hD ⊢
  have h := switch a b ha ha' hb hb'
  have hgap := conditionalGap _ (phasesOk a b ha ha' hb hb') _ hD
  have hr := switchLoss a b
  rw [hr.1, hr.2] at hgap
  exact ⟨congrArg (· / _) h.1, congrArg (· / _) h.2, hgap⟩

-- With identical nondegenerate private rates the coarse symmetry is
-- exact, although the full experiment detects the switch.
theorem equalRates (a : Rat) (ha : 0 < a) (ha' : a < 1) :
    coarse (phases a a) = 0 ∧ 0 < fine (phases a a) := by
  have h := switch a a (by grind) (by grind) (by grind) (by grind)
  have hp := Rat.mul_pos ha (show 0 < 1-a by grind)
  rw [h.1, h.2]
  simp
  grind

/-! The two restricted Fibonacci rows of Chapter 25, equation (209). -/
def request (n p q t : Nat) : Bool := (n + 2*p*t) % q == 0
def first := request 514229 29
def second := request 433494437 43

theorem requests :
    (List.range 59).filter (first 59) = [44] ∧
    (List.range 173).filter (first 173) = [127] ∧
    (List.range 173).filter (second 173) = [66] ∧
    (List.range 257).filter (second 257) = [168] := by decide +kernel

-- Count the four private hit patterns. Each private digit has one hit.
def count (f : Bool → Bool → Bool) : Nat :=
  (if f true true then 1 else 0) + (if f true false then 256 else 0) +
  (if f false true then 58 else 0) + (if f false false then 58*256 else 0)

def accepts (t : Nat) (i j : Bool) := matched i j (first 173 t) (second 173 t)
def displaced (t u : Nat) := count (fun i j => accepts t i j && !accepts u i j)

theorem exchange173 :
    ((List.range 173).map (fun t => count (accepts t))).sum = 487 ∧
    count (accepts 66) = 257 ∧ count (accepts 127) = 59 ∧
    displaced 66 127 = 256 ∧ displaced 127 66 = 58 := by decide +kernel

theorem conditioned173 :
    let a : Rat := 1/59
    let b : Rat := 1/257
    let D := normalizer a b 173
    rate a b (1/173) (1/173) 0 matched = 487/2623199 ∧
    fine (phases a b)/D = 314/487 ∧ coarse (phases a b)/D = 198/487 ∧
    (fine (phases a b)-coarse (phases a b))/D = 116/487 := by decide +kernel

-- Exclude the two off-list requests, as in (215) and (217). Both
-- exclusions miss the actual private phase. Neither concerns 173.
theorem offList :
    (List.range 59).filter (second 59) = [8] ∧
    (List.range 257).filter (first 257) = [160] ∧
    (List.range 59).filter (fun t => !second 59 t && first 59 t) = [44] ∧
    (List.range 257).filter (fun t => !first 257 t && second 257 t) = [168] := by
  decide +kernel

theorem restricted173 :
    let a : Rat := 1/58
    let b : Rat := 1/256
    let D := normalizer a b 173
    rate a b (1/173) (1/173) 0 matched = 485/2568704 ∧
    fine (phases a b)/D = 312/485 ∧ coarse (phases a b)/D = 198/485 ∧
    (fine (phases a b)-coarse (phases a b))/D = 114/485 := by decide +kernel

end Primorial.Edition.IndexSwitch
