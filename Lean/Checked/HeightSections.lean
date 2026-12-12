import Std

/-! CH08. Integer certificates for physical height and final binary sections.
    Variables u are positive integers and Z(u) = 6u − 2. -/
namespace Primorial.HeightSections

def Z (u : Nat) := 6*u-2

def allowed (u : Nat) : Prop := 3 ≤ u ∧ u % 3 ≤ 1

def rank (u : Nat) := 2*(u/3) + u%3 - 1

theorem rank_bound {u : Nat} (h : allowed u) :
    0 < rank u ∧ 9 * rank u + 4 ≤ Z u := by
  unfold allowed at h
  unfold rank Z
  omega

theorem rank_step {u v : Nat} (hu : allowed u) (hv : allowed v) (hlt : u < v) :
    rank u < rank v := by
  unfold allowed at hu hv
  unfold rank
  omega

/-- The number of distinct admissible inputs no larger than a given rank. -/
theorem capacity (s : List Nat) (hs : s.Pairwise (· ≥ ·)) (hd : s.Nodup)
    (ha : ∀ u ∈ s, allowed u) (m : Nat) (hm : ∀ u ∈ s, rank u ≤ m) :
    s.length ≤ m := by
  induction s generalizing m with
  | nil => simp
  | cons u s ih =>
    obtain ⟨le, tail⟩ := List.pairwise_cons.mp hs
    obtain ⟨fresh, nd⟩ := List.nodup_cons.mp hd
    have hu := ha u List.mem_cons_self
    have htail := fun v hv => ha v (List.mem_cons_of_mem u hv)
    have cap : ∀ v ∈ s, rank v ≤ rank u - 1 := by
      intro v hv
      have lv := le v hv
      have ne : v ≠ u := fun h => fresh (h ▸ hv)
      have := rank_step (htail v hv) hu (by omega)
      omega
    have short := ih tail nd htail (rank u - 1) cap
    have pos := (rank_bound hu).1
    have top := hm u List.mem_cons_self
    rw [List.length_cons]
    omega

/-- The tangent estimate for a positive integral argument. -/
theorem power_gap (z n : Nat) (hz : 1 ≤ z) :
    z^(n+1) ≤ (z-1)^(n+1) + (n+1)*z^n := by
  induction n with
  | zero => simp; omega
  | succ n ih =>
    have first := Nat.mul_le_mul_right z ih
    have second := Nat.pow_le_pow_left (Nat.sub_le z 1) (n+1)
    rw [Nat.add_mul, Nat.mul_assoc, ← Nat.pow_succ, ← Nat.pow_succ] at first
    change z^(n+1+1) ≤ (z-1)^(n+1)*z+(n+1)*z^(n+1) at first
    rw [Nat.pow_succ (z-1) (n+1), Nat.mul_sub, Nat.mul_one]
    rw [Nat.add_mul (n+1), Nat.one_mul]
    omega

/-- Move the entire ninth-power error onto two adjacent factors. -/
theorem one_launch (z a : Nat) (h : a+9 ≤ z) :
    a*z^9 ≤ (a+9)*(z-1)^9 := by
  have g : z^9 ≤ (z-1)^9 + 9*z^8 := power_gap z 8 (by omega)
  have bound := Nat.mul_le_mul_left (a+9) g
  have scale := Nat.mul_le_mul_right (z^8) h
  rw [Nat.mul_add, Nat.mul_left_comm (a+9) 9, Nat.add_mul a 9 (z^9)] at bound
  rw [Nat.mul_comm z, ← Nat.pow_succ] at scale
  change (a+9)*z^8 ≤ z^9 at scale
  omega

def product (f : Nat → Nat) : List Nat → Nat
  | [] => 1
  | a :: s => f a * product f s

theorem product_perm (f : Nat → Nat) {s t : List Nat} (h : s.Perm t) :
    product f s = product f t := by
  induction h with
  | nil => rfl
  | cons _ _ ih => simp only [product, ih]
  | swap => simp only [product]; ac_rfl
  | trans _ _ ih jh => exact ih.trans jh

def full (s : List Nat) := product Z s

def paid (s : List Nat) := product (fun u => Z u - 1) s

theorem telescoping (s : List Nat) (hs : s.Pairwise (· ≥ ·)) (hd : s.Nodup)
    (ha : ∀ u ∈ s, allowed u) :
    4 * (full s)^9 ≤ (9*s.length+4) * (paid s)^9 := by
  induction s with
  | nil => decide
  | cons u s ih =>
    obtain ⟨le, tail⟩ := List.pairwise_cons.mp hs
    have hu := ha u List.mem_cons_self
    have htail := fun v hv => ha v (List.mem_cons_of_mem u hv)
    have top : ∀ v ∈ u :: s, rank v ≤ rank u := by
      intro v hv
      rcases List.mem_cons.mp hv with eq | hv
      · simp only [eq, Nat.le_refl]
      · have hvu := le v hv
        by_cases e : v = u
        · simp only [e, Nat.le_refl]
        · exact Nat.le_of_lt (rank_step (htail v hv) hu (by omega))
    have cap := capacity (u :: s) hs hd ha (rank u) top
    rw [List.length_cons] at cap
    have hZ := (rank_bound hu).2
    have step := one_launch (Z u) (9*s.length+4) (by omega)
    have old := ih tail (List.nodup_cons.mp hd).2 htail
    change 4*(Z u * full s)^9 ≤ (9*(s.length+1)+4)*((Z u-1)*paid s)^9
    rw [Nat.mul_pow, Nat.mul_pow, show 9*(s.length+1)+4 = 9*s.length+4+9 by omega]
    calc
      _ = (Z u)^9 * (4 * (full s)^9) := by ac_rfl
      _ ≤ (Z u)^9 * ((9*s.length+4) * (paid s)^9) := Nat.mul_le_mul_left _ old
      _ = ((9*s.length+4) * (Z u)^9) * (paid s)^9 := by ac_rfl
      _ ≤ ((9*s.length+4+9) * (Z u-1)^9) * (paid s)^9 := Nat.mul_le_mul_right _ step
      _ = _ := by ac_rfl

theorem logarithmic_loss (s : List Nat) (hd : s.Nodup) (ha : ∀ u ∈ s, allowed u) :
    4 * (full s)^9 ≤ (9*s.length+4) * (paid s)^9 := by
  let cmp := fun a b : Nat => decide (b ≤ a)
  have perm := List.mergeSort_perm s cmp
  have hs : (s.mergeSort cmp).Pairwise (· ≥ ·) := by
    have tr : ∀ a b c, cmp a b = true → cmp b c = true → cmp a c = true := by
      simp only [cmp, decide_eq_true_eq]; omega
    have tot : ∀ a b, (cmp a b || cmp b a) = true := by
      simp only [cmp, Bool.or_eq_true, decide_eq_true_eq]; omega
    simpa only [cmp, decide_eq_true_eq, ge_iff_le] using List.pairwise_mergeSort tr tot s
  have h := telescoping _ hs (perm.nodup_iff.mpr hd)
    (fun u hu => ha u (perm.mem_iff.mp hu))
  unfold full paid at *
  rw [product_perm _ perm, product_perm _ perm, perm.length_eq] at h
  exact h

/-- A path starts at a, ends at b, uses k horizontal actions, v vertical
    actions and has numerator multiplier M. Its X sources are listed
    most recent first. Disallow the C step at 1. -/
inductive Path (a : Nat) : Nat → Nat → Nat → Nat → List Nat → Prop
  | start (h : 0 < a) : Path a a 0 0 1 []
  | wait {u k v M s} (p : Path a u k v M s) : Path a (4*u-1) k (v+1) (4*M) s
  | left {u w k v M s} (p : Path a u k v M s) (h : 3*w = 2*u) :
      Path a w (k+1) v (2*M) (u::s)
  | right {u w k v M s} (p : Path a u k v M s) (h : 3*w+1 = 4*u) (hr : 1 < u) :
      Path a w (k+1) v (4*M) (u::s)

variable {a b k v M : Nat} {s : List Nat}

theorem positive (p : Path a b k v M s) : 0 < b := by
  induction p <;> omega

theorem launches (p : Path a b k v M s) : s.length = k ∧ ∀ u ∈ s, allowed u := by
  induction p with
  | start => simp
  | wait _ ih => exact ih
  | left p h ih =>
    have := positive p
    rw [List.length_cons, ih.1]
    constructor
    · rfl
    · intro u hu
      rcases List.mem_cons.mp hu with e | hu
      · unfold allowed; omega
      · exact ih.2 u hu
  | right p h hr ih =>
    rw [List.length_cons, ih.1]
    constructor
    · rfl
    · intro u hu
      rcases List.mem_cons.mp hu with e | hu
      · unfold allowed; omega
      · exact ih.2 u hu

theorem z_vertical (u : Nat) (h : 0 < u) : Z (4*u-1) = 4 * Z u := by
  unfold Z; omega

theorem z_left {u w : Nat} (h : 3*w = 2*u) : 3 * Z w = 2 * (Z u - 1) := by
  unfold Z; omega

theorem z_right {u w : Nat} (h : 3*w+1 = 4*u) : 3 * Z w = 4 * (Z u - 1) := by
  unfold Z; omega

theorem charge {u w m : Nat}
    (ih : 3^k * Z u * full s = M * Z a * paid s)
    (h : 3 * Z w = m * (Z u - 1)) :
    3^(k+1) * Z w * full (u::s) = m*M * Z a * paid (u::s) := by
  change 3^(k+1) * Z w * (Z u * full s) = m*M * Z a * ((Z u-1) * paid s)
  rw [Nat.pow_succ]
  calc
    _ = (3^k * Z u * full s) * (3 * Z w) := by ac_rfl
    _ = _ := by rw [ih, h]; ac_rfl

theorem physical (p : Path a b k v M s) :
    3^k * Z b * full s = M * Z a * paid s := by
  induction p with
  | start => simp [full, paid, product]
  | wait p ih => rw [z_vertical _ (positive p)]; grind
  | left _ h ih => exact charge ih (z_left h)
  | right _ h _ ih => exact charge ih (z_right h)

theorem charges_pos (ha : ∀ u ∈ s, allowed u) : 0 < full s := by
  induction s with
  | nil => decide
  | cons u s ih =>
    have h := (rank_bound (ha u List.mem_cons_self)).2
    exact Nat.mul_pos (show 0 < Z u by omega)
      (ih (fun v hv => ha v (List.mem_cons_of_mem u hv)))

theorem charges_le (s : List Nat) : paid s ≤ full s := by
  induction s with
  | nil => decide
  | cons u s ih => exact Nat.mul_le_mul (Nat.sub_le (Z u) 1) ih

theorem upper (p : Path a b k v M s) : 3^k * Z b ≤ M * Z a := by
  apply Nat.le_of_mul_le_mul_right _ (charges_pos (launches p).2)
  rw [physical p]
  exact Nat.mul_le_mul_left _ (charges_le s)

theorem height_loss (p : Path a b k v M s) (hd : s.Nodup) :
    4 * (M * Z a)^9 ≤ (9*k+4) * (3^k * Z b)^9 := by
  have ha := launches p
  have hc := logarithmic_loss s hd ha.2
  rw [ha.1] at hc
  apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (n := 9) (charges_pos ha.2))
  calc
    _ = (M * Z a)^9 * (4 * (full s)^9) := by ac_rfl
    _ ≤ (M * Z a)^9 * ((9*k+4) * (paid s)^9) := Nat.mul_le_mul_left _ hc
    _ = (9*k+4) * (M * Z a * paid s)^9 := by rw [Nat.mul_pow (M * Z a) (paid s)]; ac_rfl
    _ = _ := by rw [← physical p, Nat.mul_pow]; ac_rfl

/-- Positive u-growth with an arbitrary final X budget. -/
theorem growth (p : Path a b k v M s) : 2^k * 3^v * a ≤ 3^k * b := by
  induction p with
  | start => simp
  | @wait u k v _ _ p ih =>
    have hu := positive p
    have hu' : 3*u ≤ 4*u-1 := by omega
    rw [Nat.pow_succ]
    calc
      _ = 3 * (2^k * 3^v * a) := by ac_rfl
      _ ≤ 3 * (3^k * u) := Nat.mul_le_mul_left _ ih
      _ = 3^k * (3*u) := by ac_rfl
      _ ≤ _ := Nat.mul_le_mul_left _ hu'
  | @left u w k v _ _ p h ih =>
    rw [Nat.pow_succ 2, Nat.pow_succ 3]
    calc
      _ = 2 * (2^k * 3^v * a) := by ac_rfl
      _ ≤ 2 * (3^k * u) := Nat.mul_le_mul_left _ ih
      _ = 3^k * (2*u) := by ac_rfl
      _ = _ := by rw [← h]; ac_rfl
  | @right u w k v _ _ p h hr ih =>
    rw [Nat.pow_succ 2, Nat.pow_succ 3]
    calc
      _ = 2 * (2^k * 3^v * a) := by ac_rfl
      _ ≤ 2 * (3^k * u) := Nat.mul_le_mul_left _ ih
      _ = 3^k * (2*u) := by ac_rfl
      _ ≤ 3^k * (3*w) := Nat.mul_le_mul_left _ (by omega)
      _ = _ := by ac_rfl

theorem ceiling {K B : Nat} (p : Path a b k v M s) (hk : k ≤ K) (hb : b ≤ B) :
    2^K * 3^v * a ≤ 3^K * B := by
  have g := growth p
  have h := Nat.mul_le_mul g (Nat.pow_le_pow_left (show 2 ≤ 3 by decide) (K-k))
  have hk' : k + (K-k) = K := by omega
  calc
    _ = 2^(k+(K-k)) * 3^v * a := by rw [hk']
    _ = 2^k * 3^v * a * 2^(K-k) := by rw [Nat.pow_add]; ac_rfl
    _ ≤ 3^k * b * 3^(K-k) := h
    _ = 3^(k+(K-k)) * b := by rw [Nat.pow_add]; ac_rfl
    _ ≤ _ := by rw [hk']; exact Nat.mul_le_mul_left _ hb

theorem band_wait (p : Path 1 b k v M s) (hk : k ≤ 7) (hb : b ≤ 32) : v ≤ 5 := by
  have h := ceiling p hk hb
  by_cases hv : v ≤ 5
  · exact hv
  have h6 : 3^6 ≤ 3^v := Nat.pow_le_pow_right (by decide) (by omega)
  omega

/-- For odd q, one rail contributes at most (q²-1)/(4q)
    unnormalized total variation, in cleared units. -/
theorem rail (m j : Int) :
    let q := 2*m+1
    4*j*(q-j)+1 ≤ q*q := by
  dsimp
  have h : 0 ≤ (m-j)*(m-j+1) := by
    by_cases h : j ≤ m
    · exact Int.mul_nonneg (by omega) (by omega)
    · have h' := Int.mul_nonneg (show 0 ≤ j-m by omega) (show 0 ≤ j-m-1 by omega)
      grind
  grind

/-- Exhaust the legal reduced tree down to a fixed amount of fuel.
    All decisions to include a value are made locally, before extending. -/
def visit (fuel k v u : Nat) : List Nat :=
  let now := if 17 ≤ u ∧ u ≤ 32 then [2*u-1] else []
  match fuel with
  | 0 => now
  | t+1 =>
      now ++
      (if 0 < v then visit t k (v-1) (4*u-1) else []) ++
      (if 0 < k ∧ u%3 = 0 then visit t (k-1) v (2*u/3) else []) ++
      (if 0 < k ∧ 1 < u ∧ u%3 = 1 then visit t (k-1) v ((4*u-1)/3) else [])

theorem band_six : visit 12 7 5 1 = [53, 35, 61, 45, 51, 33, 37, 49] := by
  decide +kernel

theorem excursion : Path 1 26 6 4 32768 [39,15,6,9,7,3] := by
  have p := Path.wait (Path.start (a := 1) (by decide))
  have q := Path.wait (Path.left (w := 2) p (by decide))
  have r := Path.right (w := 9) q (by decide) (by decide)
  have s := Path.left (w := 4) (Path.left (w := 6) r (by decide)) (by decide)
  have t := Path.wait (Path.left (w := 10) (Path.wait s) (by decide))
  exact Path.left t (by decide)

#print axioms rank_bound
#print axioms rank_step
#print axioms capacity
#print axioms power_gap
#print axioms one_launch
#print axioms product_perm
#print axioms telescoping
#print axioms logarithmic_loss
#print axioms positive
#print axioms launches
#print axioms z_vertical
#print axioms z_left
#print axioms z_right
#print axioms charge
#print axioms physical
#print axioms charges_pos
#print axioms charges_le
#print axioms upper
#print axioms height_loss
#print axioms growth
#print axioms ceiling
#print axioms band_wait
#print axioms rail
#print axioms band_six
#print axioms excursion

end Primorial.HeightSections
