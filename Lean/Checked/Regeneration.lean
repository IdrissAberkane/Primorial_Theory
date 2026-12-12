import Std

/-! CH07. Finite regeneration. Integer units clear all rational denominators.
    A positive part is measured in those units. -/
namespace Primorial.Regeneration

def pos (a : Int) := max a 0

def mass (f : Nat → Int) : List Nat → Int
  | [] => 0
  | i :: is => f i + mass f is

def up (p q : Nat → Int) (s : List Nat) := mass (fun i => pos (p i - q i)) s

def dilate (W : Int) (p : Nat → Int) := fun i => W * p i

theorem pos_difference (x y : Int) : pos (x-y) - pos (y-x) = x-y := by
  unfold pos
  omega

theorem mass_difference (p q : Nat → Int) (s : List Nat) :
    up p q s - up q p s = mass p s - mass q s := by
  induction s with
  | nil => simp [up, mass]
  | cons i is ih =>
    unfold up at *
    rw [mass, mass, mass, mass]
    have h := pos_difference (p i) (q i)
    omega

theorem scaled_pos (x y W L : Int) (_hL : 0 ≤ L) (hw : L ≤ W) (hy : 0 ≤ y) :
    W * pos (x-y) ≤ pos (W*x-L*y) := by
  have h := Int.mul_nonneg (show 0 ≤ W-L by omega) hy
  unfold pos
  by_cases a : x ≤ y
  · rw [show max (x-y) 0 = 0 by omega, Int.mul_zero]
    omega
  · rw [show max (x-y) 0 = x-y by omega]
    have b : W*(x-y) ≤ W*x-L*y := by grind
    omega

theorem scaled_mass (p q : Nat → Int) (s : List Nat) (W L : Int)
    (hL : 0 ≤ L) (hw : L ≤ W) (hq : ∀ i ∈ s, 0 ≤ q i) :
    W * up p q s ≤ up (dilate W p) (dilate L q) s := by
  induction s with
  | nil => simp [up, mass]
  | cons i is ih =>
    have step := scaled_pos (p i) (q i) W L hL hw (hq i List.mem_cons_self)
    have tail := ih (fun j hj => hq j (List.mem_cons_of_mem _ hj))
    unfold up at *
    rw [mass, mass, Int.mul_add]
    exact Int.add_le_add step tail

/-- p and q have equal total after normalization. The raw measures
    have been scaled by W and L respectively. -/
theorem normalized_tv (p q : Nat → Int) (s : List Nat) (W L : Int)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hq : ∀ i ∈ s, 0 ≤ q i)
    (hn : mass p s = mass q s) (hw : 0 ≤ W) (hl : 0 ≤ L) :
    max W L * up p q s ≤
      max (up (dilate W p) (dilate L q) s) (up (dilate L q) (dilate W p) s) := by
  have h := mass_difference p q s
  by_cases k : L ≤ W
  · rw [show max W L = W by omega]
    have := scaled_mass p q s W L hl k hq
    omega
  · rw [show max W L = L by omega, show up p q s = up q p s by omega]
    have := scaled_mass q p s L W hw (by omega) hp
    omega

theorem projection (a b : Int) : pos (a+b) ≤ pos a + pos b := by
  unfold pos
  omega

theorem cell_error (n D Q t : Int) (ht : 0 ≤ t) (hd : t ≤ D*Q) :
    let L := n*(D*Q)+t
    pos (D*Q*(n+1)-L) = D*Q-t ∧ pos (L-D*Q*n) = t ∧
    pos (D*Q*n-L) = 0 ∧ pos (L-D*Q*(n+1)) = 0 := by
  dsimp [pos]
  have h1 : D*Q*(n+1)-(n*(D*Q)+t) = D*Q-t := by grind
  have h2 : n*(D*Q)+t-D*Q*n = t := by grind
  omega

theorem signed_row (h D Q t : Int) :
    h * (D*Q-t) - (Q-h)*t = Q*(D*h-t) := by grind

/-- The ceiling of Q/2 maximizes the integer parabola. -/
theorem discrete_peak (D Q h : Int) (hd : 1 ≤ D) :
    let k := (Q+1)/2
    h * (D*(Q+1-h)-1) ≤ k * (D*(Q+1-k)-1) := by
  let k := (Q+1)/2
  have hk : Q ≤ 2*k ∧ 2*k ≤ Q+1 := by unfold k; omega
  have s : 0 ≤ (k-h)*(D*(Q+1-k-h)-1) := by
    by_cases c : h < k
    · have r := Int.mul_nonneg (show 0 ≤ D-1 by omega)
        (show 0 ≤ Q+1-k-h by omega)
      have t : 1 ≤ D*(Q+1-k-h) := by grind
      exact Int.mul_nonneg (by omega) (by omega)
    · by_cases e : k = h
      · rw [e, Int.sub_self, Int.zero_mul]; omega
      · have r := Int.mul_nonneg (show 0 ≤ D by omega) (show 0 ≤ k+h-Q-1 by omega)
        have t : D*(Q+1-k-h) ≤ 0 := by grind
        have u := Int.mul_nonneg (show 0 ≤ h-k by omega)
          (show 0 ≤ 1-D*(Q+1-k-h) by omega)
        grind
  change h * (D*(Q+1-h)-1) ≤ k * (D*(Q+1-k)-1)
  grind

theorem row_upper (D Q h t : Int) (hd : 1 ≤ D) (hh : 0 ≤ h)
    (step : D*(h-1)+1 ≤ t) :
    let k := (Q+1)/2
    h * (D*Q-t) ≤ k * (D*(Q+1-k)-1) := by
  have upper := Int.mul_nonneg hh (show 0 ≤ t-(D*(h-1)+1) by omega)
  have fine : h * (D*Q-t) ≤ h * (D*(Q+1-h)-1) := by grind
  exact Int.le_trans fine (discrete_peak D Q h hd)

theorem row_envelope (D Q h t : Int) (hd : 1 ≤ D) (hh : 0 ≤ h) (hq : h ≤ Q)
    (near : -D < D*h-t ∧ D*h-t < D) :
    let k := (Q+1)/2
    max (h * (D*Q-t)) ((Q-h)*t) ≤ k * (D*(Q+1-k)-1) := by
  have a := row_upper D Q h t hd hh (by grind)
  have b := row_upper D Q (Q-h) (D*Q-t) hd (by omega) (by grind)
  rw [show D*Q-(D*Q-t)=t by omega] at b
  omega

/-- Sum over D consecutive starting phases. H is the sum of the
    exceptional cell counts h on these D rows. -/
theorem averaged (D Q t H : Int) (h : H = t) :
    H*(D*Q-t) = t*(D*Q-t) ∧ (D*Q-H)*t = t*(D*Q-t) := by
  constructor <;> grind

theorem quadratic (A t : Int) : 4*t*(A-t) ≤ A*A := by
  have h : 0 ≤ (A-2*t)*(A-2*t) := by
    by_cases h : 0 ≤ A-2*t
    · exact Int.mul_nonneg h h
    · have r : 0 ≤ 2*t-A := by omega
      have := Int.mul_nonneg r r
      grind
  grind

/-- Auxiliary digit code in inverse reading order. -/
inductive Letter | a | c | v

def bits : Letter → List Nat
  | .a => [0]
  | .c => [1,0]
  | .v => [1,1]

def consumed : Letter → Nat
  | .a | .c => 1
  | .v => 0

def zeros : List Nat → Nat
  | [] => 0
  | i :: is => (if i=0 then 1 else 0) + zeros is

theorem zeros_append (s t : List Nat) : zeros (s ++ t) = zeros s + zeros t := by
  induction s with
  | nil => simp [zeros]
  | cons i s ih => rw [List.cons_append, zeros, ih, zeros, Nat.add_assoc]

theorem digit_count (s : List Letter) :
    zeros (s.flatMap bits) = (s.map consumed).sum := by
  induction s with
  | nil => rfl
  | cons i s ih =>
    rw [List.flatMap_cons, zeros_append, ih, List.map_cons, List.sum_cons]
    cases i <;> rfl

theorem overshoot (s : List Letter) (u v : List Nat)
    (h : s.flatMap bits = u ++ v) (hv : v.length ≤ 1) :
    zeros u ≤ (s.map consumed).sum ∧ (s.map consumed).sum ≤ zeros u + 1 := by
  rw [← digit_count, h, zeros_append]
  cases v with
  | nil => simp [zeros]
  | cons i v =>
    cases v with
    | nil => simp only [zeros]; split <;> omega
    | cons j v => simp at hv

/-- 2^(m+1) times the mean denominator in the ACV stopping family. -/
def budget : Nat → Int
  | 0 => 2
  | 1 => 10
  | n+2 => 3*budget (n+1) + 4*budget n

theorem closed_budget (m : Nat) :
    5 * budget m = 12 * 4^m - 2 * (-1)^m := by
  have both : 5 * budget m = 12 * 4^m - 2 * (-1)^m ∧
      5 * budget (m+1) = 12 * 4^(m+1) - 2 * (-1)^(m+1) := by
    induction m with
    | zero => decide
    | succ m ih =>
      refine ⟨ih.2, ?_⟩
      change 5 * budget (m+2) = 12 * 4^(m+2) - 2 * (-1)^(m+2)
      rcases ih with ⟨h₀,h₁⟩
      rw [Int.pow_succ (4:Int) m, Int.pow_succ (-1:Int) m] at h₁
      rw [budget, Int.pow_succ (4:Int) (m+1), Int.pow_succ (4:Int) m,
        Int.pow_succ (-1:Int) (m+1), Int.pow_succ (-1:Int) m]
      grind
  exact both.1


/-- Low-cell overlap when W ≥ L, in units of W. -/
theorem overlap_large (P Y W L : Int) (hp : 0 ≤ P) (hw : L ≤ W) :
    let e := max (Y-L*P) (L*P-Y)
    L*P-e ≤ min (W*P) Y ∧ min (W*P) Y ≤ L*P+e := by
  have b := Int.mul_nonneg (show 0 ≤ W-L by omega) hp
  have b' : L*P ≤ W*P := by grind
  omega

/-- Low-cell overlap when W ≤ L, with denominators cleared. -/
theorem overlap_small (P Y W L : Int) (hy : 0 ≤ Y) (hw : 0 ≤ W) (hl : W ≤ L) :
    L * (W*P-min (W*P) Y) ≤ W * max (Y-L*P) (L*P-Y) := by
  have a := Int.mul_nonneg (show 0 ≤ L-W by omega) hy
  have b := Int.mul_nonneg hw (show 0 ≤ max (Y-L*P) (L*P-Y) - (L*P-Y) by omega)
  have c := Int.mul_nonneg hw (show 0 ≤ max (Y-L*P) (L*P-Y) by omega)
  by_cases k : W*P ≤ Y
  · rw [show min (W*P) Y = W*P by omega]
    grind
  · rw [show min (W*P) Y = Y by omega]
    grind

theorem acv_coupling (i j : Nat) (h : i ≤ j) (h' : j ≤ i+1) :
    (3:Nat)^i ≤ 3^j ∧ (3:Nat)^j ≤ 3 * 3^i := by
  have a : j = i ∨ j = i+1 := by omega
  rcases a with rfl|rfl
  · omega
  · rw [Nat.pow_succ]; omega

end Primorial.Regeneration
#print axioms Primorial.Regeneration.pos_difference
#print axioms Primorial.Regeneration.mass_difference
#print axioms Primorial.Regeneration.scaled_pos
#print axioms Primorial.Regeneration.scaled_mass
#print axioms Primorial.Regeneration.normalized_tv
#print axioms Primorial.Regeneration.projection
#print axioms Primorial.Regeneration.cell_error
#print axioms Primorial.Regeneration.signed_row
#print axioms Primorial.Regeneration.discrete_peak
#print axioms Primorial.Regeneration.row_upper
#print axioms Primorial.Regeneration.row_envelope
#print axioms Primorial.Regeneration.averaged
#print axioms Primorial.Regeneration.quadratic
#print axioms Primorial.Regeneration.zeros_append
#print axioms Primorial.Regeneration.digit_count
#print axioms Primorial.Regeneration.overshoot
#print axioms Primorial.Regeneration.closed_budget
#print axioms Primorial.Regeneration.overlap_large
#print axioms Primorial.Regeneration.overlap_small
#print axioms Primorial.Regeneration.acv_coupling
