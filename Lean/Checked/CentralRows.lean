import Std

/-! CH05. Exact finite bridges from angular sector errors to the mean and
spin, with any common denominator. Every bound is in count units after
clearing denominators. No estimate for a prime sum is assumed by default. -/

namespace Primorial.CentralRows

def Within (e B : Int) : Prop := -B ≤ e ∧ e ≤ B

theorem Within.add {e f B C : Int} (h : Within e B) (k : Within f C) :
    Within (e + f) (B + C) := by
  unfold Within at *
  omega

theorem Within.sub {e f B C : Int} (h : Within e B) (k : Within f C) :
    Within (e - f) (B + C) := by
  unfold Within at *
  omega

def total : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | k+1, f => total k f + f k

theorem total_add (k : Nat) (f g : Nat → Int) :
    total k (fun t => f t + g t) = total k f + total k g := by
  induction k with
  | zero => rfl
  | succ k ih => simp only [total, ih]; omega

theorem total_bound (k : Nat) (f : Nat → Int) (B : Int)
    (h : ∀ t < k, Within (f t) B) :
    Within (total k f) ((k : Int) * B) := by
  induction k with
  | zero => simp [total, Within]
  | succ k ih =>
    rw [total, Int.natCast_succ, Int.add_mul, Int.one_mul]
    exact (ih (fun t ht => h t (by omega))).add (h k (by omega))

/-- Number of numerators strictly below the cut t. -/
def below : List Nat → Nat → Int
  | [], _ => 0
  | x :: xs, t => (if x < t then 1 else 0) + below xs t

def mass : List Nat → Int
  | [] => 0
  | x :: xs => (x : Int) + mass xs

/-- Count error for a sector of width w/d, multiplied by d. -/
def err (d w K N : Int) := d*N - w*K

/-- The two CDF errors at the same abscissa t/Q, multiplied by Q. -/
def left (Q : Nat) (xs : List Nat) (t : Nat) :=
  err Q t xs.length (below xs t)

def right (Q : Nat) (xs : List Nat) (t : Nat) :=
  err Q t xs.length (below xs (t+1))

theorem sector (Q : Nat) (xs : List Nat) (a b : Nat) :
    err Q ((b : Int)-a) xs.length (below xs b - below xs a) =
      left Q xs b - left Q xs a := by
  unfold left err
  grind

/-- The contribution of one angle x/Q to the two traces. -/
def pair (Q x t : Nat) : Int :=
  (if x < t then (Q : Int) else 0) + (if x < t+1 then (Q : Int) else 0) - 2*t

theorem pair_partial (Q x k : Nat) :
    total k (pair Q x) =
      2*(Q : Int)*((k-x : Nat) : Int) - (if x < k then (Q : Int) else 0)
      - (k : Int)*((k : Int)-1) := by
  induction k with
  | zero => simp [total]
  | succ k ih =>
    rw [total, ih]
    unfold pair
    by_cases h : x < k
    · have h' : x < k+1 := by omega
      have he : k+1-x = k-x+1 := by omega
      simp only [h, h', he, ite_true, Int.natCast_succ]
      grind
    · by_cases he : x = k
      · subst x
        simp
        grind
      · have hk : ¬ x < k+1 := by omega
        have h₁ : k+1-x = 0 := by omega
        have h₂ : k-x = 0 := by omega
        simp only [hk, h, h₁, h₂, ite_false, Int.natCast_succ]
        grind

theorem pair_total (Q x : Nat) (hx : x < Q) :
    total Q (pair Q x) = (Q : Int)*((Q : Int)-2*x) := by
  rw [pair_partial, ite_eq_left hx, Int.ofNat_sub (Nat.le_of_lt hx)]
  grind

theorem trace_cons (Q x : Nat) (xs : List Nat) :
    (fun t => left Q (x::xs) t + right Q (x::xs) t) =
      fun t => pair Q x t + (left Q xs t + right Q xs t) := by
  funext t
  simp only [left, right, err, below, List.length_cons, Int.natCast_succ, pair]
  split <;> split <;> grind

theorem trace_identity (Q : Nat) (xs : List Nat) (hx : ∀ x ∈ xs, x < Q) :
    total Q (fun t => left Q xs t + right Q xs t) =
      (Q : Int)*((Q : Int)*xs.length - 2*mass xs) := by
  induction xs with
  | nil =>
    suffices h : total Q (fun _ => 0) = 0 by simpa [left, right, err, below, mass]
    clear hx
    induction Q with
    | zero => rfl
    | succ k ih => simp [total, ih]
  | cons x xs ih =>
    rw [trace_cons, total_add, pair_total Q x (hx x (by simp)),
        ih (fun y h => hx y (by simp [h]))]
    simp only [mass, List.length_cons, Int.natCast_succ]
    grind

theorem mean_from_sectors (Q : Nat) (xs : List Nat) (B : Int)
    (hq : 0 < Q) (hx : ∀ x ∈ xs, x < Q)
    (h : ∀ t < Q, Within (left Q xs t) B ∧ Within (right Q xs t) B) :
    Within ((Q : Int)*xs.length - 2*mass xs) (2*B) := by
  have hb := total_bound Q (fun t => left Q xs t + right Q xs t) (B+B)
    (fun t ht => (h t ht).1.add (h t ht).2)
  rw [trace_identity Q xs hx, ← Int.two_mul] at hb
  have hpos : (0 : Int) < Q := by omega
  unfold Within at *
  rw [← Int.mul_neg] at hb
  exact ⟨Int.le_of_mul_le_mul_left hb.1 hpos, Int.le_of_mul_le_mul_left hb.2 hpos⟩

/-- For odd axes multiply a common denominator by two, hence Q = 2m. -/
def spin (m x : Nat) : Int := if x = 0 then 0 else if x ≤ m then 1 else -1

def spins (m : Nat) : List Nat → Int
  | [] => 0
  | x :: xs => spin m x + spins m xs

theorem odd_no_half (q r : Nat) (hq : q%2 = 1) : 2*r ≠ q := by omega

theorem spin_identity (m : Nat) (xs : List Nat) (hx : ∀ x ∈ xs, x ≠ m) :
    spins m xs = below xs m + (below xs m - below xs 1) - xs.length := by
  induction xs with
  | nil => simp [spins, below]
  | cons x xs ih =>
    have hn := hx x (by simp)
    rw [spins, ih (fun y h => hx y (by simp [h]))]
    simp only [spin, below, List.length_cons, Int.natCast_succ]
    split <;> split <;> split <;> omega

theorem spin_from_sectors (m : Nat) (xs : List Nat) (B : Int)
    (hx : ∀ x ∈ xs, x ≠ m)
    (hl : Within (2*below xs m - xs.length) (2*B))
    (hr : Within (2*(below xs m - below xs 1) - xs.length) (2*B)) :
    Within (spins m xs) (2*B) := by
  rw [spin_identity m xs hx]
  unfold Within at *
  omega

theorem spins_append (m : Nat) (xs ys : List Nat) :
    spins m (xs ++ ys) = spins m xs + spins m ys := by
  induction xs with
  | nil => simp [spins]
  | cons x xs ih => simp [spins, ih, Int.add_assoc]

theorem spin_band (m : Nat) (xs ys : List Nat) (B C : Int)
    (hu : Within (spins m (xs ++ ys)) B) (hl : Within (spins m xs) C) :
    Within (spins m ys) (B+C) := by
  rw [spins_append] at hu
  unfold Within at *
  omega

theorem err_add (d w K N M P : Int) :
    err d w (K+M) (N+P) = err d w K N + err d w M P := by
  unfold err
  grind

theorem band_from_prefixes (d w K N M P B C : Int)
    (hu : Within (err d w (K+M) (N+P)) B)
    (hl : Within (err d w K N) C) :
    Within (err d w M P) (B+C) := by
  rw [err_add] at hu
  unfold Within at *
  omega

theorem extra_axes (d w K N M P B : Int)
    (h : Within (err d w K N) B)
    (hw : 0 ≤ w) (hd : w ≤ d) (hp : 0 ≤ P) (hm : P ≤ M) :
    Within (err d w (K+M) (N+P)) (B + d*M) := by
  rw [err_add]
  apply h.add
  have ha := Int.mul_nonneg (show 0 ≤ d by omega) hp
  have hb := Int.mul_nonneg hw (show 0 ≤ M by omega)
  have hc := Int.mul_le_mul_of_nonneg_left hm (show 0 ≤ d by omega)
  have he := Int.mul_le_mul_of_nonneg_right hd (show 0 ≤ M by omega)
  unfold Within err
  omega

theorem square_cut (q n : Nat) :
    q*q ≤ n ∧ ¬ q*q < n ↔ n = q*q := by omega

theorem square_phase (q n : Nat) (h : n = q*q) : n%q = 0 := by
  subst n
  exact Nat.mul_mod_right q q

theorem square_update (Q : Nat) (xs : List Nat) (t : Nat) :
    left Q (0 :: xs) t = left Q xs t + (if 0 < t then (Q : Int) else 0) - t ∧
    mass (0 :: xs) = mass xs ∧
    (0 :: xs).length = xs.length + 1 := by
  simp only [left, err, below, mass, List.length_cons, Int.natCast_succ]
  split <;> grind

theorem square_spin (m : Nat) (xs : List Nat) : spins m (0 :: xs) = spins m xs := by
  simp [spins, spin]

/-- Pull a phase from modulus q^a to q^b by the torus map
x ↦ {q^(a-b)x}, where a = b+c. -/
theorem power_pullback (q n b c : Nat) :
    n % q^(b+c) % q^b = n % q^b := by
  rw [Nat.pow_add]
  exact Nat.mod_mod_of_dvd _ (Nat.dvd_mul_right _ _)

/-- The union of P equal angular pullback intervals. Each width and the
total width are expressed in units of 1/d. -/
theorem folded_errors (P : Nat) (d w K B : Int) (N : Nat → Int)
    (h : ∀ i < P, Within (err d w K (N i)) B) :
    Within (err d (P*w) K (total P N)) (P*B) := by
  induction P with
  | zero => simp [err, total, Within]
  | succ P ih =>
    rw [total]
    have h₀ := ih (fun t ht => h t (by omega))
    have h₁ := h P (by omega)
    rw [Int.natCast_succ, Int.add_mul, Int.one_mul, Int.add_mul, Int.one_mul]
    have h₂ : err d ((P : Int)*w + w) K (total P N + N P) =
        err d (P*w) K (total P N) + err d w K (N P) := by
      unfold err
      grind
    rw [h₂]
    exact h₀.add h₁

/-- Numerators on a common grid, with its divisibility checked separately. -/
def grid (n Q : Nat) (qs : List Nat) := qs.map fun q => n%q * (Q/q)

theorem grid_exact (n Q q : Nat) (hq : q ∣ Q) :
    n%q*(Q/q)*q = n%q*Q := by
  rw [Nat.mul_assoc, Nat.div_mul_cancel hq]

theorem grid_range (n Q q : Nat) (hq : q ∣ Q) (hQ : 0 < Q) :
    n%q*(Q/q) < Q := by
  have hp := Nat.pos_of_dvd_of_pos hq hQ
  have hd := Nat.div_pos (Nat.le_of_dvd hQ hq) hp
  have h := Nat.mul_lt_mul_of_pos_right (Nat.mod_lt n hp) hd
  rwa [Nat.mul_div_cancel' hq] at h

theorem row_49 :
    grid 49 210 [2,3,5,7] = [105,70,168,0] ∧
    90*mass (grid 49 210 [2,3,5]) = 49*3*210 ∧
    120*mass (grid 49 210 [2,3,5,7]) = 49*4*210 ∧
    spins 105 (grid 49 210 [3,5,7]) = 0 := by decide

theorem row_209 :
    grid 209 30030 [2,3,5,7,11,13] = [15015,20020,24024,25740,0,2310] ∧
    16380*mass (grid 209 30030 [2,3,5,7,11,13]) = 7919*6*30030 ∧
    spins 15015 (grid 209 30030 [3,5,7]) = -3 ∧
    spins 15015 (grid 209 30030 [3,5,7,11,13]) = -2 := by decide

theorem row_1000 :
    mass (grid 1000 200560490130 [2,3,5,7,11,13,17,19,23,29,31]) = 1142560298200 ∧
    spins 100280245065 (grid 1000 200560490130 [3,5,7,11,13,17,19,23,29,31]) = -1 := by decide

theorem power_row_209 :
    grid 209 72 [4,8,9] = [18,9,16] ∧
    mass (grid 209 72 [4,8,9]) = 43 := by decide

#print axioms Within.add
#print axioms Within.sub
#print axioms total_add
#print axioms total_bound
#print axioms sector
#print axioms pair_partial
#print axioms pair_total
#print axioms trace_cons
#print axioms trace_identity
#print axioms mean_from_sectors
#print axioms odd_no_half
#print axioms spin_identity
#print axioms spin_from_sectors
#print axioms spins_append
#print axioms spin_band
#print axioms err_add
#print axioms band_from_prefixes
#print axioms extra_axes
#print axioms square_cut
#print axioms square_phase
#print axioms square_update
#print axioms square_spin
#print axioms power_pullback
#print axioms folded_errors
#print axioms grid_exact
#print axioms grid_range
#print axioms row_49
#print axioms row_209
#print axioms row_1000
#print axioms power_row_209

end Primorial.CentralRows
