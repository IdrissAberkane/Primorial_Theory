import Std

/-!
CH02 · A partial midpoint reflection on consecutive integers.
The interval is translated to [0,L). Modulo Q the reflected residue of x
is L−1−x. Modulo R it is x. The pair of tests below avoids subtraction
on the reflected input. For coprime Q,R the CRT identifies a unique
reflected cell modulo Q*R.
-/

namespace Primorial.MirrorWindow

abbrev matchesCell (Q R L x y : Nat) : Prop :=
  (x+y) % Q = (L-1) % Q ∧ x % R = y % R

/-- Count starting positions whose reflected cell occurs in the window. -/
def overlap (Q R L : Nat) : Nat :=
  ((List.range L).filter fun x =>
    (List.range L).any fun y => decide (matchesCell Q R L x y)).length

/-- Translation preserves and reflects equality of residues. -/
theorem cancel_shift {x y d : Nat} (hd : 0 < d) (z : Nat) :
    (x+z)%d = (y+z)%d ↔ x%d = y%d := by
  constructor
  · intro h
    rw [← Nat.add_mod_mod x, ← Nat.add_mod_mod y] at h
    have hh := Nat.add_mod_eq_add_mod_right (d-z%d) h
    have he : z%d + (d-z%d) = d := by have := Nat.mod_lt z hd; omega
    rw [Nat.add_assoc, Nat.add_assoc, he, Nat.add_mod_right, Nat.add_mod_right] at hh
    exact hh
  · exact Nat.add_mod_eq_add_mod_right z

/-- The complementary partial mirror lands at the globally reversed target. -/
theorem complementary_pair {Q R L x y : Nat} (hq : 0 < Q) (hr : 0 < R) (hy : y < L) :
    matchesCell Q R L x y ↔ matchesCell R Q L x (L-1-y) := by
  have he : (L-1-y)+y = L-1 := by omega
  have hf : y+(L-1-y) = L-1 := by omega
  have a := cancel_shift (x:=x) (y:=L-1-y) hq y
  have b := cancel_shift (x:=x) (y:=y) hr (L-1-y)
  rw [he] at a
  rw [hf] at b
  unfold matchesCell
  rw [a,b,and_comm]

/-- Equality of overlaps for complementary factors holds for every length.
    For lengths exceeding QR this checks the presence of partner cells only. -/
theorem complement {Q R : Nat} (hq : 0 < Q) (hr : 0 < R) (L : Nat) :
    overlap Q R L = overlap R Q L := by
  unfold overlap
  apply congrArg List.length
  apply List.filter_congr
  intro x _
  rw [Bool.eq_iff_iff, List.any_eq_true, List.any_eq_true]
  simp only [List.mem_range, decide_eq_true_eq]
  constructor
  · rintro ⟨y,hy,h⟩
    exact ⟨L-1-y, by omega, (complementary_pair hq hr hy).mp h⟩
  · rintro ⟨y,hy,h⟩
    exact ⟨L-1-y, by omega, (complementary_pair hr hq hy).mp h⟩

/-- The held residue determines the point in a window of length at most R. -/
theorem short_pair {Q R L x y : Nat} (hs : L ≤ R) (hx : x < L) (hy : y < L) :
    matchesCell Q R L x y ↔ x = y ∧ (2*x) % Q = (L-1) % Q := by
  unfold matchesCell
  rw [Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le hx hs), Nat.mod_eq_of_lt (Nat.lt_of_lt_of_le hy hs)]
  by_cases h : x = y
  · subst y
    simp [Nat.two_mul]
  · simp [h]

theorem short_overlap {Q R L : Nat} (hs : L ≤ R) :
    overlap Q R L = ((List.range L).filter fun x => decide ((2*x) % Q = (L-1) % Q)).length := by
  unfold overlap
  apply congrArg List.length
  apply List.filter_congr
  intro x hx
  have hx' := List.mem_range.mp hx
  rw [Bool.eq_iff_iff, List.any_eq_true]
  simp only [List.mem_range, decide_eq_true_eq]
  constructor
  · rintro ⟨y, hy, h⟩
    exact ((short_pair hs hx' hy).mp h).2
  · intro h
    exact ⟨x, hx', (short_pair hs hx' hx').mpr ⟨rfl,h⟩⟩

/-- Exact count at a single residue r in [0,L). -/
theorem one_residue (Q r L : Nat) (hr : r < Q) :
    ((List.range L).filter fun x => decide (x % Q = r)).length =
      L/Q + if r < L%Q then 1 else 0 := by
  have hq : 0 < Q := by omega
  induction L with
  | zero => simp
  | succ L ih =>
    rw [List.range_succ, List.filter_append, List.length_append, ih]
    have he : L.succ = (L%Q+1) + Q*(L/Q) := by
      have := Nat.mod_add_div L Q
      omega
    have hm : L.succ%Q = (L%Q+1)%Q := by
      rw [he, Nat.add_mul_mod_self_left]
    have hd : L.succ/Q = (L%Q+1)/Q + L/Q := by
      rw [he, Nat.add_mul_div_left _ _ hq]
    rw [hd, hm, List.filter_cons]
    simp only [decide_eq_true_eq, List.filter_nil]
    have hlt := Nat.mod_lt L hq
    by_cases h : L%Q + 1 < Q
    · rw [Nat.mod_eq_of_lt h, Nat.div_eq_of_lt h]
      split <;> split <;> simp only [List.length_nil, List.length_cons] <;> split <;> omega
    · rw [show L%Q+1 = Q by omega, Nat.mod_self, Nat.div_self hq]
      split <;> split <;> simp only [List.length_nil, List.length_cons] <;> split <;> omega

/-- The doubled midpoint has the predecessor residue, including wraparound. -/
theorem predecessor {Q L : Nat} (hq : 0 < Q) (hl : 0 < L) :
    (L-1)%Q = if L%Q = 0 then Q-1 else L%Q-1 := by
  have ht := Nat.mod_lt (L-1) hq
  have he : L%Q = ((L-1)%Q + 1)%Q := by
    conv => lhs; rw [show L = (L-1)+1 by omega, ← Nat.mod_add_div (L-1) Q]
    rw [Nat.add_right_comm, Nat.add_mul_mod_self_left]
  by_cases h : (L-1)%Q + 1 < Q
  · rw [Nat.mod_eq_of_lt h] at he
    split <;> omega
  · rw [show (L-1)%Q+1 = Q by omega, Nat.mod_self] at he
    split <;> omega

/-- For odd Q, the unique fixed residue is below b = L%Q exactly when b is odd. -/
def middle (Q L : Nat) : Nat :=
  if L%Q%2 = 1 then (L%Q-1)/2 else (L%Q + Q - 1)/2

theorem odd_residue {Q L : Nat} (hq : Q%2 = 1) (hl : 0 < L) (x : Nat) :
    (2*x)%Q = (L-1)%Q ↔ x%Q = middle Q L := by
  have hp : 0 < Q := by omega
  have hx := Nat.mod_lt x hp
  have hb := Nat.mod_lt L hp
  rw [← Nat.mul_mod_mod, predecessor hp hl]
  unfold middle
  by_cases h : 2*(x%Q) < Q
  · rw [Nat.mod_eq_of_lt h]
    split <;> split <;> omega
  · rw [Nat.mod_eq_sub_mod (by omega : 2*(x%Q) ≥ Q),
        Nat.mod_eq_of_lt (by omega : 2*(x%Q) - Q < Q)]
    split <;> split <;> omega

theorem odd_overlap {Q R L : Nat} (hq : Q%2 = 1) (hl : 0 < L) (hs : L ≤ R) :
    overlap Q R L = L/Q + (L%Q)%2 := by
  have hb := Nat.mod_lt L (by omega : 0 < Q)
  have hc : middle Q L < Q := by unfold middle; split <;> omega
  rw [short_overlap hs]
  simp only [odd_residue hq hl, one_residue Q (middle Q L) L hc]
  unfold middle
  split <;> split <;> omega

/-- If Q and L are even, no position can be fixed. -/
theorem even_disjoint {Q R L : Nat} (hq : Q%2 = 0) (he : L%2 = 0)
    (hl : 0 < L) (hs : L ≤ R) : overlap Q R L = 0 := by
  have hn (x : Nat) : ¬ (2*x)%Q = (L-1)%Q := by
    intro e
    have h := congrArg (fun z => z % 2) e
    have d := Nat.dvd_of_mod_eq_zero hq
    rw [Nat.mod_mod_of_dvd _ d, Nat.mod_mod_of_dvd _ d] at h
    omega
  rw [short_overlap hs]
  simp [hn]

/-- For odd L and Q=2H, the two fixed residues modulo Q form one class modulo H. -/
theorem half_residue {H L : Nat} (hh : 0 < H) (ho : L%2 = 1) (x : Nat) :
    (2*x)%(2*H) = (L-1)%(2*H) ↔ x%H = (L%(2*H)-1)/2 := by
  have hb : L%(2*H)%2 = 1 := (Nat.mod_mod_of_dvd L (Nat.dvd_mul_right 2 H)).trans ho
  rw [Nat.mul_mod_mul_left, predecessor (by omega) (by omega)]
  split <;> omega

/-- Count a central residue when L has an odd remainder b modulo 2H. -/
theorem half_count {H L : Nat} (hh : 0 < H) (ho : L%2 = 1) :
    L/H + (if (L%(2*H)-1)/2 < L%H then 1 else 0) = 2*(L/(2*H)) + 1 := by
  have hb : L%(2*H)%2 = 1 := (Nat.mod_mod_of_dvd L (Nat.dvd_mul_right 2 H)).trans ho
  have ht := Nat.mod_lt L (by omega : 0 < 2*H)
  have he : L = L%(2*H) + H*(2*(L/(2*H))) := by
    rw [← Nat.mul_assoc H 2, Nat.mul_comm H 2, Nat.mod_add_div]
  have hd : L/H = L%(2*H)/H + 2*(L/(2*H)) := by
    conv => lhs; lhs; rw [he]
    rw [Nat.add_mul_div_left _ _ hh]
  rw [hd, ← Nat.mod_mod_of_dvd L (Nat.dvd_mul_left H 2)]
  by_cases h : L%(2*H) < H
  · rw [Nat.mod_eq_of_lt h, Nat.div_eq_of_lt h]
    split <;> omega
  · have h' : L%(2*H) - H < H := by omega
    rw [Nat.mod_eq_sub_mod (Nat.le_of_not_gt h), Nat.mod_eq_of_lt h',
        Nat.div_eq_sub_div hh (Nat.le_of_not_gt h), Nat.div_eq_of_lt h']
    split <;> omega

theorem even_overlap {Q R L : Nat} (hq : Q%2 = 0) (hp : 0 < Q) (ho : L%2 = 1)
    (hs : L ≤ R) : overlap Q R L = 2*(L/Q) + 1 := by
  obtain ⟨H, rfl⟩ := Nat.dvd_of_mod_eq_zero hq
  have hh : 0 < H := by omega
  have ht := Nat.mod_lt L hp
  have hc : (L%(2*H)-1)/2 < H := by omega
  rw [short_overlap hs]
  simp only [half_residue hh ho, one_residue H _ L hc]
  exact half_count hh ho

/-- The full short-window formula, expressed in unnormalized counts. -/
theorem short_census {Q R L : Nat} (hq : 0 < Q) (hl : 0 < L) (hs : L ≤ R) :
    overlap Q R L =
      if Q%2 = 1 then L/Q + (L%Q)%2
      else if L%2 = 0 then 0 else 2*(L/Q) + 1 := by
  split
  · exact odd_overlap (by omega) hl hs
  · split
    · exact even_disjoint (by omega) (by omega) hl hs
    · exact even_overlap (by omega) hq (by omega) hs

/-- Clearing denominators in the source TV lower bound gives this inequality. -/
theorem odd_loss_bound {Q R L : Nat} (hq : Q%2 = 1) (hl : 0 < L) (hs : L ≤ R) :
    Q * overlap Q R L ≤ L + Q := by
  rw [odd_overlap hq hl hs, Nat.mul_add]
  have ht := Nat.mul_div_le L Q
  have hu := Nat.mul_le_mul_left Q (by omega : (L%Q)%2 ≤ 1)
  rw [Nat.mul_one] at hu
  omega

/-- Count actual visits to a cell in a translated window. -/
def visits (N L r : Nat) : Nat :=
  ((List.range L).filter fun x => decide (x % N = r)).length

theorem period_visits {N r : Nat} (hr : r < N) (L m : Nat) :
    visits N (L+N*m) r = visits N L r + m := by
  have hn : 0 < N := by omega
  unfold visits
  rw [one_residue N r _ hr, one_residue N r _ hr,
      Nat.add_mul_div_left _ _ hn, Nat.add_mul_mod_self_left]
  omega

/-- The positive part of the difference at two cells is periodic in length. -/
theorem period_loss {N x y : Nat} (hx : x < N) (hy : y < N) (L m : Nat) :
    visits N (L+N*m) x - visits N (L+N*m) y = visits N L x - visits N L y := by
  rw [period_visits hx, period_visits hy]
  omega

/-- Adding periods also preserves the partner-cell test for positive L. -/
theorem period_pair {L : Nat} (hl : 0 < L) (Q R x y m : Nat) :
    matchesCell Q R (L+Q*R*m) x y ↔ matchesCell Q R L x y := by
  unfold matchesCell
  have he : L+Q*R*m-1 = L-1+Q*(R*m) := by rw [← Nat.mul_assoc]; omega
  rw [he, Nat.add_mul_mod_self_left]

/-- Difference of the three integer polynomials in the mean loss formula. -/
theorem mean_polynomial (Q R : Int) :
    ((Q*R)^2-1) - (Q^2-1) - (R^2-1) = (Q^2-1)*(R^2-1) := by
  grind

/-- The actual return positions at Q=3, R=10, L=10. -/
theorem short_30 :
    ((List.range 10).filter fun x =>
      (List.range 10).any fun y => decide (matchesCell 3 10 10 x y)) = [0,3,6,9] := by
  decide

/-- Translate 6,...,25 to 0,...,19. Its midpoint reflection modulo Q
    preserves the R-coordinate, where QR=30. -/
theorem legendre_30 :
    [overlap 1 30 20, overlap 2 15 20, overlap 3 10 20, overlap 5 6 20,
     overlap 6 5 20, overlap 10 3 20, overlap 15 2 20, overlap 30 1 20] =
    [20, 10, 14, 12, 12, 14, 10, 20] := by
  decide

/-- Sum of unnormalized losses across the entire length period at N=30. -/
theorem total_loss_30 :
    ((List.range 30).map fun t => (t+1) - overlap 3 10 (t+1)).sum = 132 := by
  decide

end Primorial.MirrorWindow

#print axioms Primorial.MirrorWindow.cancel_shift
#print axioms Primorial.MirrorWindow.complementary_pair
#print axioms Primorial.MirrorWindow.complement
#print axioms Primorial.MirrorWindow.short_pair
#print axioms Primorial.MirrorWindow.short_overlap
#print axioms Primorial.MirrorWindow.one_residue
#print axioms Primorial.MirrorWindow.predecessor
#print axioms Primorial.MirrorWindow.odd_residue
#print axioms Primorial.MirrorWindow.odd_overlap
#print axioms Primorial.MirrorWindow.even_disjoint
#print axioms Primorial.MirrorWindow.half_residue
#print axioms Primorial.MirrorWindow.half_count
#print axioms Primorial.MirrorWindow.even_overlap
#print axioms Primorial.MirrorWindow.short_census
#print axioms Primorial.MirrorWindow.odd_loss_bound
#print axioms Primorial.MirrorWindow.period_visits
#print axioms Primorial.MirrorWindow.period_loss
#print axioms Primorial.MirrorWindow.period_pair
#print axioms Primorial.MirrorWindow.mean_polynomial
#print axioms Primorial.MirrorWindow.short_30
#print axioms Primorial.MirrorWindow.legendre_30
#print axioms Primorial.MirrorWindow.total_loss_30
