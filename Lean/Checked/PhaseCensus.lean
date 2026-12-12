import Std

/-! CH08. Exact terminal-X functionals on the horizontal coordinate u.
    The finite length-three atlas uses the original odd variable x. -/

namespace Primorial.PhaseCensus

abbrev Test := Int → Nat → Nat

def X (f : Test) : Test := fun u e =>
  if u % 3 = 0 then f (2*u/3) (e+1)
  else if u % 3 = 1 then f ((4*u-1)/3) (e+2)
  else 0

def V (f : Test) : Test := fun u e => f (4*u-1) (e+2)

def plus (f g : Test) : Test := fun u e => f u e + g u e

def nilTest : Test := fun _ _ => 0

theorem distribute (f g : Test) : X (plus f g) = plus (X f) (X g) := by
  funext u e
  unfold plus X
  split <;> first | rfl | split <;> rfl

theorem vertical_add (f g : Test) : V (plus f g) = plus (V f) (V g) := rfl

theorem horizontal_zero : X nilTest = nilTest := by
  funext u e
  simp [X, nilTest]

/-- Exactly k horizontal moves, at most v vertical moves. Empty at k=0. -/
def cap (f : Test) : Nat → Nat → Test
  | 0, _ => f
  | k+1, 0 => X (cap f k 0)
  | k+1, v+1 => plus (X (cap f k (v+1))) (V (cap f (k+1) v))
termination_by k v => (k,v)

/-- Exactly k horizontal moves and exactly v vertical moves. -/
def cell (f : Test) : Nat → Nat → Test
  | 0, 0 => f
  | 0, _+1 => nilTest
  | k+1, 0 => X (cell f k 0)
  | k+1, v+1 => plus (X (cell f k (v+1))) (V (cell f (k+1) v))
termination_by k v => (k,v)

theorem no_wait (f : Test) (k : Nat) : cap f k 0 = cell f k 0 := by
  induction k with
  | zero => rw [cap, cell]
  | succ k ih => rw [cap, cell, ih]

theorem ceiling_difference (f : Test) (k v : Nat) :
    cap f k (v+1) = plus (cap f k v) (cell f k (v+1)) := by
  induction k generalizing v with
  | zero =>
    rw [cap, cap, cell]
    rfl
  | succ k ih =>
    induction v with
    | zero =>
      rw [cap.eq_3, cell.eq_4, ← no_wait f (k+1), cap.eq_2, ih, distribute]
      funext u e
      exact Nat.add_assoc _ _ _
    | succ v iv =>
      rw [cap.eq_3, cell.eq_4, ih, distribute]
      conv => lhs; rw [iv, vertical_add]
      rw [cap.eq_3 f k v]
      funext u e
      unfold plus
      omega

-- Remainder after the initial horizontal run. The first V can occur now
-- or be deferred by one X, until the terminal condition forbids a V.
def firstV (f : Test) (v : Nat) : Nat → Test
  | 0 => nilTest
  | k+1 => plus (X (firstV f v k)) (V (cap f (k+1) v))

theorem horizontal_regroup (f : Test) (k v : Nat) :
    cap f k (v+1) = plus (cap f k 0) (firstV f v k) := by
  induction k with
  | zero => rw [cap, cap, firstV]; rfl
  | succ k ih =>
    rw [cap.eq_3, cap.eq_2, firstV, ih, distribute]
    funext u e
    exact Nat.add_assoc _ _ _

def Periodic (m : Nat) (f : Test) : Prop :=
  ∀ (u t : Int) (e : Nat), f (u + 3^m*t) e = f u e

theorem lift_V {m : Nat} {f : Test} (hf : Periodic m f) : Periodic m (V f) := by
  intro u t e
  unfold V
  have E : 4*(u + 3^m*t)-1 = 4*u-1 + 3^m*(4*t) := by
    rw [Int.mul_add, Int.mul_left_comm 4 (3^m)]
    omega
  rw [E, hf]

theorem lift_X {m : Nat} {f : Test} (hf : Periodic m f) : Periodic (m+1) (X f) := by
  intro u t e
  have D : (3:Int)^(m+1)*t = 3*(3^m*t) := by
    rw [Int.pow_succ, Int.mul_comm (3^m) 3, Int.mul_assoc]
  have E : 2*(u + 3*(3^m*t))/3 = 2*u/3 + 3^m*(2*t) := by
    rw [← Int.mul_left_comm 2 (3^m)]
    omega
  have F : (4*(u + 3*(3^m*t))-1)/3 = (4*u-1)/3 + 3^m*(4*t) := by
    rw [← Int.mul_left_comm 4 (3^m)]
    omega
  unfold X
  rw [D, Int.add_mul_emod_self_left, E, F, hf, hf]

theorem lift_sum {m : Nat} {f g : Test} (hf : Periodic m f) (hg : Periodic m g) :
    Periodic m (plus f g) := by
  intro u t e
  unfold plus
  rw [hf, hg]

theorem precision_lift {r : Nat} {f : Test} (hf : Periodic r f) (k v : Nat) :
    Periodic (r+k) (cap f k v) := by
  induction k generalizing v with
  | zero => rw [cap]; exact hf
  | succ k ih =>
    induction v with
    | zero => rw [cap]; exact lift_X (ih 0)
    | succ v iv =>
      rw [cap]
      exact lift_sum (lift_X (ih (v+1))) (lift_V iv)
/-- A single coefficient with phase a modulo 3^r and numerator cost n. -/
def target (r : Nat) (a : Int) (n : Nat) : Test :=
  fun u e => if u % 3^r = a ∧ e = n then 1 else 0

theorem target_period (r : Nat) (a : Int) (n : Nat) : Periodic r (target r a n) := by
  intro u t e
  unfold target
  rw [Int.add_mul_emod_self_left]

theorem cell_precision {r : Nat} {f : Test} (hf : Periodic r f) (k v : Nat) :
    Periodic (r+k) (cell f k v) := by
  cases v with
  | zero => rw [← no_wait]; exact precision_lift hf k 0
  | succ v =>
    intro u t e
    have h := precision_lift hf k (v+1) u t e
    rw [ceiling_difference] at h
    unfold plus at h
    rw [precision_lift hf k v u t e] at h
    exact Nat.add_left_cancel h

theorem charge_floor (r n k e : Nat) (u : Int) (h : n < e+k) :
    cap (target r 0 n) k 0 u e = 0 := by
  induction k generalizing u e with
  | zero =>
    rw [cap]
    unfold target
    split <;> first | rfl | omega
  | succ k ih =>
    rw [cap]
    unfold X
    split
    · exact ih (e+1) _ (by omega)
    split
    · exact ih (e+2) _ (by omega)
    rfl

theorem clear_two (m : Nat) (u : Int) : (3:Int)^m ∣ 2*u ↔ (3:Int)^m ∣ u := by
  induction m generalizing u with
  | zero =>
    rw [Int.pow_zero]
    exact ⟨fun _ => Int.one_dvd _, fun _ => Int.one_dvd _⟩
  | succ m ih =>
    rw [Int.pow_succ, Int.mul_comm (3^m) 3]
    by_cases h : 3 ∣ u
    · obtain ⟨a, rfl⟩ := h
      rw [Int.mul_left_comm 2 3, Int.mul_dvd_mul_iff_left (by decide : (3:Int) ≠ 0),
          Int.mul_dvd_mul_iff_left (by decide : (3:Int) ≠ 0), ih]
    · have h' : ¬ (3:Int) ∣ 2*u := by
        rw [Int.dvd_iff_emod_eq_zero] at h ⊢
        omega
      exact ⟨fun b => absurd (Int.dvd_trans (Int.dvd_mul_right 3 _) b) h',
             fun b => absurd (Int.dvd_trans (Int.dvd_mul_right 3 _) b) h⟩

theorem sharp_precision (r k e : Nat) (u : Int) :
    cap (target r 0 (e+k)) k 0 u e = if (3:Int)^(r+k) ∣ u then 1 else 0 := by
  induction k generalizing u e with
  | zero =>
    rw [cap]
    simp [target, Int.dvd_iff_emod_eq_zero]
  | succ k ih =>
    rw [cap, Nat.add_succ r, Int.pow_succ, Int.mul_comm (3^(r+k)) 3]
    unfold X
    by_cases h : u % 3 = 0
    · rw [ite_eq_left h, show e + (k+1) = e+1+k by omega, ih]
      obtain ⟨a, rfl⟩ := Int.dvd_of_emod_eq_zero h
      simp only [Int.mul_left_comm 2 3, Int.mul_ediv_cancel_left _ (by decide : (3:Int) ≠ 0),
          Int.mul_dvd_mul_iff_left (by decide : (3:Int) ≠ 0), clear_two]
    · have hv : ¬ 3 * (3:Int)^(r+k) ∣ u :=
        fun d => h (Int.emod_eq_zero_of_dvd (Int.dvd_trans (Int.dvd_mul_right 3 _) d))
      rw [ite_eq_right h, ite_eq_right hv]
      split
      · exact charge_floor _ _ _ _ _ (by omega)
      rfl

/-- Count prefixes of arbitrary terminal letter in the x coordinate. -/
def prefixCount : Nat → Nat → Nat
  | 0, _ => 1
  | n+1, x =>
    prefixCount n (4*x+1) +
    if x % 3 = 0 then 0
    else prefixCount n (((if x % 3 = 1 then 4 else 2)*x-1)/3)

def three := (List.range 27).map (prefixCount 3)

theorem three_trit_census :
    three = [4,6,6,4,5,4,3,5,4, 4,6,5,4,6,4,3,5,5, 4,5,6,4,6,4,3,5,5] ∧
    three.sum = 125 ∧ prefixCount 2 5 = 2 := by
  decide

def countAll : Test := fun _ _ => 1

/-- At positive k, the first V changes 1 to 3 in u, at cost two. -/
def reduced (f : Test) : Nat → Nat → Nat
  | 0, 0 => f 1 0
  | 0, _+1 => 0
  | _+1, 0 => 0
  | k+1, v+1 => cell f (k+1) v 3 2

theorem reduced_three :
    ((List.range 6).map (reduced countAll 3)) = [0,0,1,1,3,5] := by
  change [reduced countAll 3 0, reduced countAll 3 1, reduced countAll 3 2,
          reduced countAll 3 3, reduced countAll 3 4, reduced countAll 3 5] = _
  simp only [reduced, cell]
  decide

theorem any_next (u : Int) :
    u % 3 = 0 ∨ u % 3 = 1 ∨ (4*u-1) % 3 = 1 := by omega

def delay (u : Int) : Nat → Int
  | 0 => u
  | t+1 => 4 * delay u t - 1

theorem next_bounds (u : Int) :
    (∃ i : Nat, i ≤ 2 ∧ delay u i % 3 = 0) ∧
    (∃ j : Nat, j ≤ 2 ∧ delay u j % 3 = 1) := by
  by_cases ha : u % 3 = 0
  · exact ⟨⟨0, by decide, ha⟩, ⟨2, by decide, by simp [delay]; omega⟩⟩
  by_cases hc : u % 3 = 1
  · exact ⟨⟨1, by decide, by simp [delay]; omega⟩, ⟨0, by decide, hc⟩⟩
  exact ⟨⟨2, by decide, by simp [delay]; omega⟩, ⟨1, by decide, by simp [delay]; omega⟩⟩

theorem worst_any : delay 2 0 % 3 = 2 ∧ delay 2 1 % 3 = 1 := by decide

theorem worst_chosen :
    delay 0 0 % 3 = 0 ∧ delay 0 1 % 3 = 2 ∧ delay 0 2 % 3 = 1 := by decide

theorem reserve_succ {a b : Nat} (h : 2^a < 3^b) :
    2^(a+1) < 3^(b+1) := by
  rw [Nat.pow_succ, Nat.pow_succ]
  omega

theorem restore_five (r : Nat) :
    2^(r+4) < 3^(r+1) ↔ 5 ≤ r := by
  induction r with
  | zero => decide
  | succ r ih =>
    match r with
    | 0 | 1 | 2 | 3 | 4 => decide
    | k + 5 =>
      have hp := ih.mpr (by omega)
      exact ⟨fun _ => by omega, fun _ => reserve_succ hp⟩

theorem restore_eight (r : Nat) :
    2^(r+6) < 3^(r+1) ↔ 8 ≤ r := by
  induction r with
  | zero => decide
  | succ r ih =>
    match r with
    | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 => decide
    | k + 8 =>
      have hp := ih.mpr (by omega)
      exact ⟨fun _ => by omega, fun _ => reserve_succ hp⟩

end Primorial.PhaseCensus

#print axioms Primorial.PhaseCensus.distribute
#print axioms Primorial.PhaseCensus.vertical_add
#print axioms Primorial.PhaseCensus.horizontal_zero
#print axioms Primorial.PhaseCensus.no_wait
#print axioms Primorial.PhaseCensus.ceiling_difference
#print axioms Primorial.PhaseCensus.horizontal_regroup
#print axioms Primorial.PhaseCensus.lift_V
#print axioms Primorial.PhaseCensus.lift_X
#print axioms Primorial.PhaseCensus.lift_sum
#print axioms Primorial.PhaseCensus.precision_lift
#print axioms Primorial.PhaseCensus.target_period
#print axioms Primorial.PhaseCensus.cell_precision
#print axioms Primorial.PhaseCensus.charge_floor
#print axioms Primorial.PhaseCensus.clear_two
#print axioms Primorial.PhaseCensus.sharp_precision
#print axioms Primorial.PhaseCensus.three_trit_census
#print axioms Primorial.PhaseCensus.reduced_three
#print axioms Primorial.PhaseCensus.any_next
#print axioms Primorial.PhaseCensus.next_bounds
#print axioms Primorial.PhaseCensus.worst_any
#print axioms Primorial.PhaseCensus.worst_chosen
#print axioms Primorial.PhaseCensus.reserve_succ
#print axioms Primorial.PhaseCensus.restore_five
#print axioms Primorial.PhaseCensus.restore_eight
