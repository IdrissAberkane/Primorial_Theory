import Std

/-! CH10 (1)–(6). Integer coefficients in formal log sums and the exact
rounding obstruction for two equally likely rows and an odd number of columns. -/
namespace Primorial.CRTEntropy

variable {α : Type}

/-- Cells are repeated with integer multiplicity. A test reads a single
coefficient from the formal log expansion. -/
def score (w : α → Nat) (f : α → Int) (xs : List α) : Int :=
  (xs.map fun x => (w x : Int) * f x).sum

theorem score_add (w : α → Nat) (f g : α → Int) (xs : List α) :
    score w (fun x => f x + g x) xs = score w f xs + score w g xs := by
  induction xs with
  | nil => simp [score]
  | cons x xs ih =>
    simp only [score, List.map_cons, List.sum_cons] at *
    rw [Int.mul_add, ih]
    omega

theorem score_const (w : α → Nat) (t : Int) (xs : List α) :
    score w (fun _ => t) xs = ((xs.map w).sum : Int) * t := by
  induction xs with
  | nil => simp [score]
  | cons x xs ih =>
    simp only [score, List.map_cons, List.sum_cons, Int.natCast_add] at *
    rw [ih, Int.add_mul]

theorem score_chain (w : α → Nat) (f g : α → Int) (xs : List α) :
    score w f xs = score w g xs + score w (fun x => f x - g x) xs := by
  rw [← score_add]
  apply congrArg (fun f => score w f xs)
  funext x
  omega

theorem chain_kl (w : α → Nat) (p q a b : α → Int) (xs : List α) :
    score w (fun x => p x - q x) xs =
      score w (fun x => a x - b x) xs +
      score w (fun x => (p x - a x) - (q x - b x)) xs := by
  rw [← score_add]
  apply congrArg (fun f => score w f xs)
  funext x
  omega

theorem capacity (w : α → Nat) (p : α → Int) (c : Int) (xs : List α) :
    score w (fun x => -p x) xs + score w (fun x => p x + c) xs =
      ((xs.map w).sum : Int) * c := by
  rw [← score_add, ← score_const]
  apply congrArg (fun f => score w f xs)
  funext x
  omega

theorem total_correlation (w : α → Nat) (p m : α → Int) (c : Int) (xs : List α) :
    score w (fun x => p x + c) xs = score w (fun x => m x + c) xs +
      score w (fun x => p x - m x) xs := by
  rw [← score_add]
  apply congrArg (fun f => score w f xs)
  funext x
  omega

/-- A column has mass M and assigns x units to row zero. -/
def distance (M : Nat) (xs : List Nat) : Nat :=
  (xs.map fun x => min x (M-x)).sum

def rounded (M : Nat) (xs : List Nat) : Nat :=
  (xs.map fun x => if x ≤ M-x then 0 else 1).sum

theorem near_grid (M : Nat) (xs : List Nat) (h : ∀ x ∈ xs, x ≤ M) :
    xs.sum ≤ rounded M xs * M + distance M xs ∧
    rounded M xs * M ≤ xs.sum + distance M xs := by
  induction xs with
  | nil => simp [rounded, distance]
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht := ih (fun y hy => h y (by simp [hy]))
    simp only [List.sum_cons, rounded, distance, List.map_cons] at *
    rw [Nat.add_mul]
    by_cases hr : x ≤ M-x
    · simp only [hr, ite_true, Nat.zero_mul, Nat.min_eq_left hr]
      omega
    · simp only [hr, ite_false, Nat.one_mul, Nat.min_eq_right (by omega : M-x ≤ x)]
      omega

theorem odd_gap (M n k s d : Nat) (hs : 2*s = (2*n+1)*M)
    (hu : s ≤ k*M+d) (hl : k*M ≤ s+d) : M ≤ 2*d := by
  rw [Nat.add_mul, Nat.one_mul, Nat.mul_assoc] at hs
  by_cases hk : k ≤ n
  · have := Nat.mul_le_mul_right M hk
    omega
  · have he := Nat.mul_le_mul_right M (show n+1 ≤ k by omega)
    rw [Nat.add_mul, Nat.one_mul] at he
    omega

theorem minority (M n : Nat) (xs : List Nat) (h : ∀ x ∈ xs, x ≤ M)
    (hs : 2 * xs.sum = (2*n+1)*M) : M ≤ 2 * distance M xs := by
  obtain ⟨hu,hl⟩ := near_grid M xs h
  exact odd_gap M n (rounded M xs) xs.sum (distance M xs) hs hu hl

def sharpRow (m n : Nat) : List Nat :=
  List.replicate n 0 ++ [m] ++ List.replicate n (2*m)

theorem sharp_length (m n : Nat) : (sharpRow m n).length = 2*n+1 := by
  simp [sharpRow]
  omega

theorem sharp_balance (m n : Nat) : 2 * (sharpRow m n).sum = (2*n+1)*(2*m) := by
  simp [sharpRow]
  grind

theorem sharp_distance (m n : Nat) : distance (2*m) (sharpRow m n) = m := by
  have he : 2*m-m=m := by omega
  simp [distance, sharpRow, he]

theorem six_cells :
    ([0,0,1,4,5,5].map (· % 2)).count 0 = 3 ∧
    ([0,0,1,4,5,5].map (· % 3)).count 0 = 2 ∧
    ([0,0,1,4,5,5].map (· % 3)).count 1 = 2 := by decide

end Primorial.CRTEntropy
#print axioms Primorial.CRTEntropy.score_add
#print axioms Primorial.CRTEntropy.score_const
#print axioms Primorial.CRTEntropy.score_chain
#print axioms Primorial.CRTEntropy.chain_kl
#print axioms Primorial.CRTEntropy.capacity
#print axioms Primorial.CRTEntropy.total_correlation
#print axioms Primorial.CRTEntropy.near_grid
#print axioms Primorial.CRTEntropy.odd_gap
#print axioms Primorial.CRTEntropy.minority
#print axioms Primorial.CRTEntropy.sharp_length
#print axioms Primorial.CRTEntropy.sharp_balance
#print axioms Primorial.CRTEntropy.sharp_distance
#print axioms Primorial.CRTEntropy.six_cells
