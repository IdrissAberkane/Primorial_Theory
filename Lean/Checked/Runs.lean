import Std

/-!
CH03. Chronological SG words on positive odds, using z = (x-1)/2.
The letter S is true and G is false. A nonempty reduced word starts with S.
-/

namespace Primorial.Runs

def readBits (p : Nat) : List Bool → Nat
  | [] => p
  | b :: w => readBits (2*p + b.toNat) w

def odd (w : List Bool) := 2 * readBits 0 w + 1

def reduced : List Bool → Prop
  | [] => True
  | b :: _ => b = true

theorem read_append (p : Nat) (w u : List Bool) :
    readBits p (w ++ u) = readBits (readBits p w) u := by
  induction w generalizing p with
  | nil => rfl
  | cons b w ih => exact ih _

theorem actions (w : List Bool) :
    odd (w ++ [true]) = 2 * odd w + 1 ∧
    odd (w ++ [false]) + 1 = 2 * odd w ∧
    odd (w ++ [true,false]) = 4 * odd w + 1 := by
  simp only [odd, read_append, readBits, Bool.toNat_true, Bool.toNat_false]
  exact ⟨trivial, by omega, by omega⟩

theorem read_bounds (p : Nat) (w : List Bool) :
    p * 2^w.length ≤ readBits p w ∧ readBits p w < (p+1) * 2^w.length := by
  induction w generalizing p with
  | nil => simp [readBits]
  | cons b w ih =>
    rw [List.length_cons, Nat.pow_succ, Nat.mul_comm (2^w.length),
      ← Nat.mul_assoc, ← Nat.mul_assoc, readBits]
    specialize ih (2*p + b.toNat)
    constructor
    · exact Nat.le_trans (Nat.mul_le_mul_right _ (by cases b <;> simp <;> omega)) ih.1
    · exact Nat.lt_of_lt_of_le ih.2 (Nat.mul_le_mul_right _ (by cases b <;> simp <;> omega))

/-- The empty address has endpoint 1. The same dyadic window applies at length zero. -/
theorem odd_bounds (w : List Bool) (h : reduced w) :
    2^w.length ≤ odd w ∧ odd w < 2^(w.length+1) := by
  cases w with
  | nil => decide
  | cons b w =>
    change b = true at h
    subst b
    have hu := read_bounds 1 w
    change 2^(w.length+1) ≤ 2 * readBits 1 w + 1 ∧ 2 * readBits 1 w + 1 < 2^(w.length+1+1)
    rw [Nat.pow_succ _ (w.length+1), Nat.pow_succ _ w.length]
    omega

theorem read_injective (p q : Nat) (w u : List Bool) (hl : w.length = u.length)
    (hr : readBits p w = readBits q u) : p = q ∧ w = u := by
  induction w generalizing p q u with
  | nil => cases u <;> simp_all [readBits]
  | cons b w ih =>
    cases u with
    | nil => simp at hl
    | cons c u =>
      simp only [List.length_cons, Nat.succ.injEq] at hl
      obtain ⟨hb,rfl⟩ := ih (2*p + b.toNat) (2*q + c.toNat) u hl hr
      cases b <;> cases c <;> simp_all <;> omega

theorem unique_address (w u : List Bool) (hw : reduced w) (hu : reduced u)
    (he : odd w = odd u) : w = u := by
  have wu := odd_bounds w hw
  have uu := odd_bounds u hu
  have hl : w.length = u.length := by
    rcases Nat.lt_trichotomy w.length u.length with a|a|a
    · have := Nat.pow_le_pow_right (n:=2) (by decide) a
      omega
    · exact a
    · have := Nat.pow_le_pow_right (n:=2) (by decide) a
      omega
  unfold odd at he
  exact (read_injective 0 0 w u hl (by omega)).2

theorem exists_address (z : Nat) : ∃ w, reduced w ∧ odd w = 2*z+1 := by
  induction z using Nat.strongRecOn with
  | ind z ih =>
    by_cases hz : z = 0
    · subst z; exact ⟨[], trivial, rfl⟩
    obtain ⟨w, hw, he⟩ := ih (z/2) (by omega)
    have h := actions w
    by_cases ho : z % 2 = 1
    · refine ⟨w ++ [true], ?_, by omega⟩
      cases w <;> simp_all [reduced]
    · refine ⟨w ++ [false], ?_, by omega⟩
      cases w with
      | nil => change 1 = _ at he; omega
      | cons b w => exact hw

def changes (b : Bool) : List Bool → Nat
  | [] => 0
  | c :: w => (if b = c then 0 else 1) + changes c w

def runs : List Bool → Nat
  | [] => 0
  | b :: w => changes b w + 1

def words : Nat → List (List Bool)
  | 0 => [[]]
  | n + 1 => (words n).map (List.cons true) ++ (words n).map (List.cons false)

def row (n : Nat) := (words n).map (List.cons true)

theorem mem_words (n : Nat) (w : List Bool) : w ∈ words n ↔ w.length = n := by
  induction n generalizing w with
  | zero => simp [words]
  | succ n ih =>
    cases w with
    | nil => simp [words]
    | cons b w => cases b <;> simp [words, ih]

theorem mem_row (n : Nat) (w : List Bool) :
    w ∈ row n ↔ reduced w ∧ w.length = n+1 := by
  cases w with
  | nil => simp [row]
  | cons b w => cases b <;> simp [row, reduced, mem_words]

theorem words_nodup (n : Nat) : (words n).Nodup := by
  induction n with
  | zero => simp [words]
  | succ n ih =>
    rw [words, List.nodup_append]
    refine ⟨?_, ?_, ?_⟩
    · simpa [List.Nodup, List.pairwise_map] using ih
    · simpa [List.Nodup, List.pairwise_map] using ih
    · simp

theorem row_nodup (n : Nat) : (row n).Nodup := by
  simpa [row, List.Nodup, List.pairwise_map] using words_nodup n

/-- Binomial coefficients specified by the boundary values and Pascal recursion. -/
def binom : Nat → Nat → Nat
  | 0, k => if k = 0 then 1 else 0
  | _+1, 0 => 1
  | n+1, k+1 => binom n (k+1) + binom n k

theorem count_changes (b : Bool) (n k : Nat) :
    (words n).countP (fun w => changes b w == k) = binom n k := by
  induction n generalizing b k with
  | zero => cases k <;> simp [words, changes, binom]
  | succ n ih =>
    rw [words, List.countP_append, List.countP_map, List.countP_map]
    cases k with
    | zero =>
      have hz : binom n 0 = 1 := by cases n <;> rfl
      cases b <;> simp [Function.comp_def, changes, Nat.add_comm 1, ih, hz, binom]
    | succ k =>
      cases b <;> simp [Function.comp_def, changes, Nat.add_comm 1, ih, binom] <;> omega

theorem count_runs (n k : Nat) :
    (row n).countP (fun w => runs w == k+1) = binom n k := by
  rw [row, List.countP_map]
  simpa [Function.comp_def, runs] using count_changes true n k

def last (b : Bool) : List Bool → Bool
  | [] => b
  | c :: w => last c w

theorem changes_append (b : Bool) (w u : List Bool) :
    changes b (w ++ u) = changes b w + changes (last b w) u := by
  induction w generalizing b with
  | nil => simp [changes, last]
  | cons c w ih => simp only [List.cons_append, changes, last, ih, Nat.add_assoc]

theorem last_append (b : Bool) (w u : List Bool) :
    last b (w ++ u) = last (last b w) u := by
  induction w generalizing b with
  | nil => rfl
  | cons c w ih => exact ih _

theorem changes_bound (b : Bool) (w : List Bool) : changes b w ≤ w.length := by
  induction w generalizing b with
  | nil => exact Nat.le_refl _
  | cons c w ih =>
    rw [changes, List.length_cons]
    specialize ih c
    split <;> omega

theorem runs_bound (w : List Bool) : runs w ≤ w.length := by
  cases w with
  | nil => exact Nat.le_refl _
  | cons b w => exact Nat.succ_le_succ (changes_bound b w)

/-- The suffix forced by changing away from the previous letter at every step. -/
def alternating (b : Bool) : Nat → List Bool
  | 0 => []
  | n+1 => (!b) :: alternating (!b) n

theorem changes_zero (b : Bool) (w : List Bool) :
    changes b w = 0 ↔ w = List.replicate w.length b := by
  induction w generalizing b with
  | nil => simp [changes]
  | cons c w ih =>
    cases b <;> cases c <;> simp [changes, List.replicate_succ, ih]

theorem changes_full (b : Bool) (w : List Bool) :
    changes b w = w.length ↔ w = alternating b w.length := by
  induction w generalizing b with
  | nil => simp [changes, alternating]
  | cons c w ih =>
    have h := changes_bound c w
    cases b <;> cases c <;> simp [changes, alternating, Nat.add_comm 1, ih] <;> omega

theorem extrema (w : List Bool) :
    (runs (true :: w) = 1 ↔ w = List.replicate w.length true) ∧
    (runs (true :: w) = (true :: w).length ↔ w = alternating true w.length) := by
  simp [runs, changes_zero, changes_full]

/-- A full SG pair realizes one V. The initial S merges precisely after another S. -/
theorem append_pair (w : List Bool) :
    runs (w ++ [true,false]) = runs w + (if last false w then 1 else 2) := by
  cases w with
  | nil => rfl
  | cons b w =>
    rw [List.cons_append, runs, runs, changes_append, last]
    cases last b w <;> simp [changes] <;> omega

def vertical : Nat → List Bool
  | 0 => []
  | t+1 => vertical t ++ [true, false]

theorem vertical_last (t : Nat) : last false (vertical t) = false := by
  cases t with
  | zero => rfl
  | succ t => rw [vertical, last_append]; rfl

theorem append_vertical (w : List Bool) (t : Nat) :
    runs (w ++ vertical (t+1)) = runs w + 2*t + (if last false w then 1 else 2) := by
  induction t with
  | zero => simpa [vertical] using append_pair w
  | succ t ih =>
    rw [vertical, ← List.append_assoc, append_pair, ih, last_append]
    have h : last (last false w) (vertical (t+1)) = false := by
      rw [vertical, last_append]; rfl
    rw [h]
    simp only [Bool.false_eq_true, ite_false]
    omega

theorem vertical_extreme (t : Nat) :
    reduced (vertical t) ∧ (vertical t).length = 2*t ∧ runs (vertical t) = 2*t ∧
    3 * odd (vertical t) + 1 = 4^(t+1) := by
  induction t with
  | zero => exact ⟨trivial,rfl,rfl,rfl⟩
  | succ t ih =>
    rw [vertical, List.length_append, append_pair, vertical_last, (actions _).2.2,
      Nat.pow_succ _ (t+1)]
    refine ⟨?_, ?_⟩
    · have h := ih.1
      cases he : vertical t with
      | nil => rfl
      | cons b w => rw [he] at h; exact h
    · simp only [List.length_cons, List.length_nil, Bool.false_eq_true, ite_false]
      omega

theorem pure_read (m p : Nat) :
    readBits p (List.replicate m true) + 1 = 2^m * (p+1) := by
  induction m generalizing p with
  | zero => simp [readBits]
  | succ m ih =>
    rw [List.replicate_succ, readBits, ih, Nat.pow_succ, Nat.mul_assoc]
    simp only [Bool.toNat_true]
    congr 1

theorem pure_changes (m : Nat) : changes true (List.replicate m true) = 0 := by
  induction m with
  | zero => rfl
  | succ m ih => rw [List.replicate_succ, changes, ih]; rfl

theorem pure_extreme (m : Nat) :
    reduced (List.replicate m true) ∧ (List.replicate m true).length = m ∧
    runs (List.replicate m true) = (if m = 0 then 0 else 1) ∧
    odd (List.replicate m true) + 1 = 2^(m+1) := by
  refine ⟨?_, List.length_replicate, ?_, ?_⟩
  · cases m <;> simp [List.replicate_succ, reduced]
  · cases m <;> simp [List.replicate_succ, runs, pure_changes]
  · have h := pure_read m 0
    rw [Nat.pow_succ, odd]
    omega

theorem small_endpoints :
    odd [true,true,true,true] = 31 ∧ runs [true,true,true,true] = 1 ∧
    odd [true,true,false,true] = 27 ∧ runs [true,true,false,true] = 3 := by decide

end Primorial.Runs

#print axioms Primorial.Runs.read_append
#print axioms Primorial.Runs.actions
#print axioms Primorial.Runs.read_bounds
#print axioms Primorial.Runs.odd_bounds
#print axioms Primorial.Runs.read_injective
#print axioms Primorial.Runs.unique_address
#print axioms Primorial.Runs.exists_address
#print axioms Primorial.Runs.mem_words
#print axioms Primorial.Runs.mem_row
#print axioms Primorial.Runs.words_nodup
#print axioms Primorial.Runs.row_nodup
#print axioms Primorial.Runs.count_changes
#print axioms Primorial.Runs.count_runs
#print axioms Primorial.Runs.changes_append
#print axioms Primorial.Runs.last_append
#print axioms Primorial.Runs.changes_bound
#print axioms Primorial.Runs.runs_bound
#print axioms Primorial.Runs.changes_zero
#print axioms Primorial.Runs.changes_full
#print axioms Primorial.Runs.extrema
#print axioms Primorial.Runs.append_pair
#print axioms Primorial.Runs.vertical_last
#print axioms Primorial.Runs.append_vertical
#print axioms Primorial.Runs.vertical_extreme
#print axioms Primorial.Runs.pure_read
#print axioms Primorial.Runs.pure_changes
#print axioms Primorial.Runs.pure_extreme
#print axioms Primorial.Runs.small_endpoints
