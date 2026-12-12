import Std

/-! CH08. A fixed sum of two waits, the wrap count and aligned budget blocks.
The clock and marginal-count hypotheses are explicit. Counts use labels. -/

namespace Primorial.MixedBudget

def geom (B : Int) : Nat → Int
  | 0 => 0
  | k+1 => B * geom B k + 1

def shift (B D x : Int) (n : Nat) := B^n * x - D * geom B n

def move (B M D d x : Int) (i j : Nat) :=
  shift B D (M * shift B 1 x i - d) j

def offset (B M D d : Int) := M - D - (B-1)*d

theorem geometric (B : Int) (n : Nat) :
    (B-1)*geom B n = B^n - 1 := by
  induction n with
  | zero => simp [geom]
  | succ n ih =>
    rw [geom, Int.pow_succ]
    grind

theorem shifted (B D x : Int) (n : Nat) :
    (B-1)*shift B D x n - D = B^n * ((B-1)*x - D) := by
  have := geometric B n
  unfold shift
  grind

theorem linearized (B M D d x : Int) (i j : Nat) :
    (B-1)*move B M D d x i j - D =
      B^(i+j) * M * ((B-1)*x - 1) + B^j * offset B M D d := by
  unfold move offset
  rw [shifted, Int.pow_add]
  have := shifted B 1 x i
  grind

theorem trade {B : Int} (hb : B ≠ 1) (M D d x : Int) (i j n : Nat) :
    move B M D d x (i+n) j - move B M D d x i (j+n) =
      -offset B M D d * B^j * geom B n := by
  apply Int.eq_of_mul_eq_mul_left (show B-1 ≠ 0 by omega)
  have h := linearized B M D d x (i+n) j
  rw [show i+n+j = i+(j+n) by omega] at h
  have k := linearized B M D d x i (j+n)
  rw [Int.pow_add B j n] at k
  have := geometric B n
  grind

theorem unit_cancel {P : Nat} {u : Int} (cop : P.Coprime u.natAbs) (x : Int) :
    (P : Int) ∣ u*x ↔ (P : Int) ∣ x := by
  constructor
  · intro hm
    have hu := Int.natAbs_dvd_natAbs.mpr hm
    rw [Int.natAbs_mul, Int.natAbs_natCast] at hu
    apply Int.natAbs_dvd_natAbs.mp
    rw [Int.natAbs_natCast]
    exact cop.dvd_of_dvd_mul_left hu
  · rintro ⟨k, hk⟩
    exact ⟨u*k, by grind⟩

theorem diagonal {P : Nat} {B : Int} (hb : B ≠ 1) (M D d x L : Int) (i j n : Nat)
    (cop : P.Coprime (L * (-offset B M D d * B^j)).natAbs)
    (clock : (P : Int) ∣ geom B n ↔ P ∣ n) :
    ((P : Int) ∣ L * (move B M D d x (i+n) j - move B M D d x i (j+n))) ↔
      P ∣ n := by
  rw [trade hb, ← Int.mul_assoc, unit_cancel cop, clock]

def count (h i r : Nat) := if i ≤ r then h+1 else h

theorem lifts {P i r : Nat} (hi : i < P) (hr : r < P) (h k : Nat) :
    k*P + i ≤ h*P + r ↔ k < count h i r := by
  by_cases hk : k < h
  · have := Nat.mul_le_mul_right P (show k+1 ≤ h by omega)
    rw [Nat.add_mul, Nat.one_mul] at this
    unfold count
    split <;> omega
  by_cases he : k = h
  · subst k
    unfold count
    split <;> omega
  have := Nat.mul_le_mul_right P (show h+1 ≤ k by omega)
  rw [Nat.add_mul, Nat.one_mul] at this
  unfold count
  split <;> omega

theorem lifted_range {P i r : Nat} (hi : i < P) (hr : r < P) (h t : Nat) :
    (t % P = i ∧ t ≤ h*P+r) ↔
      ∃ k ∈ List.range (count h i r), t = k*P+i := by
  constructor
  · rintro ⟨a,b⟩
    have k : t = t/P*P+i := by
      have := Nat.div_add_mod t P
      rw [a, Nat.mul_comm] at this
      omega
    exact ⟨t/P,List.mem_range.mpr ((lifts hi hr h _).mp (by rwa [← k])),k⟩
  · rintro ⟨k,hk,rfl⟩
    exact ⟨by rw [Nat.add_comm, Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hi],
           (lifts hi hr h k).mpr (List.mem_range.mp hk)⟩

theorem unique_lift {P : Nat} (hp : 0 < P) {a b i : Nat}
    (h : a*P+i = b*P+i) : a = b :=
  Nat.eq_of_mul_eq_mul_right hp (Nat.add_right_cancel h)

structure Pair where
  i : Nat
  j : Nat
  r : Nat

def Valid (P : Nat) (s : Pair) : Prop :=
  s.i < P ∧ s.j < P ∧ (s.i+s.j)%P = s.r

def mass (f : Pair → Nat) (l : List Pair) := (l.map f).sum

def lap (l : List Pair) (h : Nat) := mass (fun s => count h s.i s.r) l

theorem wrap {P : Nat} {s : Pair} (hs : Valid P s) (h : Nat) :
    s.i+s.j + P*count h s.i s.r = s.r + P*(h+1) := by
  rcases hs with ⟨hi,hj,he⟩
  rw [← he]
  unfold count
  by_cases hh : s.i+s.j < P
  · rw [Nat.mod_eq_of_lt hh, ite_eq_left (by omega)]
  · rw [Nat.mod_eq_sub_mod (by omega : P ≤ s.i+s.j),
        Nat.mod_eq_of_lt (by omega : s.i+s.j-P < P), ite_eq_right (by omega),
        Nat.mul_add, Nat.mul_one]
    omega

theorem sum_wrap {P : Nat} {l : List Pair} (ok : ∀ s ∈ l, Valid P s) (h : Nat) :
    mass Pair.i l + mass Pair.j l + P*lap l h =
      mass Pair.r l + l.length*P*(h+1) := by
  induction l with
  | nil => simp [mass, lap]
  | cons a t ih =>
    have h1 := wrap (ok a (by simp)) h
    have h2 := ih (fun s hs => ok s (by simp [hs]))
    simp only [lap, mass, List.map_cons, List.sum_cons, List.length_cons] at h2 ⊢
    grind

theorem block_balance {P D a : Nat} {l : List Pair} (hp : 0 < P)
    (ok : ∀ s ∈ l, Valid P s) (size : l.length = P)
    (first : 2*mass Pair.i l + P*D = P*(P+2*a))
    (other : mass Pair.j l = mass Pair.r l) (h : Nat) :
    2*lap l h + 2*a = 2*P*h + P+D := by
  have hw := sum_wrap ok h
  rw [size,other] at hw
  apply Nat.eq_of_mul_eq_mul_left hp
  grind

def through (l : List Pair) (H : Nat) := ((List.range H).map (lap l)).sum

theorem aligned_count (l : List Pair) {P D a : Nat}
    (blocks : ∀ h, 2*lap l h + 2*a = 2*P*h + P+D) (H : Nat) :
    2*through l H + 2*a*H = P*H*H + D*H := by
  induction H with
  | zero => simp [through]
  | succ H ih =>
    have := blocks H
    unfold through at ih ⊢
    rw [List.range_succ, List.map_append, List.sum_append, List.map_singleton,
        List.sum_singleton]
    grind

theorem two_orders {H xy yx : Nat}
    (hxy : 2*xy+4*H = 225*H*H+3*H)
    (hyx : 2*yx+4*H = 225*H*H+5*H) :
    xy + yx = 225*H*H := by
  grind

theorem mixed_units :
    offset 16 2 3 1 = -16 ∧ offset 16 4 5 1 = -16 ∧
    Nat.Coprime 225 16 ∧ Nat.Coprime 225 112 ∧ Nat.gcd 135 80 = 5 := by
  decide

theorem shift_increase (h i r : Nat) :
    count (h+1) i r = count h i r + 1 := by
  unfold count
  split <;> omega

theorem repeated_shift {f : Nat → Nat} {s P : Nat}
    (step : ∀ v, f (v+P) = f v + s) (h : Nat) : f (h*P) = f 0 + h*s := by
  induction h with
  | zero => simp
  | succ h ih =>
    rw [Nat.succ_mul, step, ih, Nat.succ_mul, Nat.add_assoc]

theorem least_period {f : Nat → Nat} {s P q δ : Nat}
    (co : P.Coprime s) (step : ∀ v, f (v+P) = f v + s)
    (periodic : ∀ h, f (h*q) = f 0 + h*δ) : P ∣ q := by
  have t := repeated_shift step q
  rw [Nat.mul_comm q P, periodic] at t
  exact co.dvd_of_dvd_mul_right ⟨δ, (Nat.add_left_cancel t).symm⟩

theorem period_225 {f : Nat → Nat} {q δ : Nat}
    (step : ∀ v, f (v+225) = f v + 2)
    (periodic : ∀ h, f (h*q) = f 0 + h*δ) : 225 ∣ q :=
  least_period (by decide : Nat.Coprime 225 2) step periodic

theorem mixed_offsets :
    4 * offset 16 2 3 1 + 3 * offset 16 4 5 1 = -112 ∧
    2 * offset 16 4 5 1 + 5 * offset 16 2 3 1 = -112 ∧
    2 * offset 16 2 3 1 + 3 * offset 16 2 3 1 = -80 := by
  decide

theorem first_witnesses :
    (4 * move 16 2 3 1 1 8 1 - 3) % 225 = 0 ∧
    (2 * move 16 4 5 1 1 2 33 - 5) % 225 = 0 ∧
    (4 * move 16 2 3 1 1 2 0 - 3) % 225 = 105 ∧
    (2 * move 16 4 5 1 1 2 0 - 5) % 225 = 105 := by
  decide

def top (v : Nat) : Int := 8 * shift 16 1 1 v - 7

def value (C : Int) (v j : Nat) := top v - C*geom 16 j

theorem inner_shift {B : Int} (hb : B ≠ 1) (M D d x : Int) (i j : Nat) :
    move B M D d x i j =
      M * shift B 1 x (i+j) - d + offset B M D d * geom B j := by
  have k := trade hb M D d x i 0 j
  rw [Nat.zero_add] at k
  have h : move B M D d x (i+j) 0 = M*shift B 1 x (i+j) - d := by
    simp [move, shift, geom]
  rw [h,Int.pow_zero] at k
  grind

theorem two_values (i j : Nat) :
    4 * move 16 2 3 1 1 i j - 3 = value 64 (i+j) j ∧
    2 * move 16 4 5 1 1 i j - 5 = value 32 (i+j) j := by
  rw [inner_shift (by decide : (16 : Int) ≠ 1), inner_shift (by decide : (16 : Int) ≠ 1)]
  unfold offset value top
  omega

theorem geom_nonneg (n : Nat) : 0 ≤ geom 16 n := by
  induction n with
  | zero => simp [geom]
  | succ n ih => rw [geom]; omega

theorem geom_increasing {n m : Nat} (h : n < m) : geom 16 n < geom 16 m := by
  induction m with
  | zero => omega
  | succ m ih =>
    rw [geom]
    have := geom_nonneg m
    by_cases hm : n = m
    · rw [hm]; omega
    · have := ih (by omega)
      omega

theorem same_order {C : Int} (hc : 0 < C) (v j k : Nat) :
    value C v j = value C v k ↔ j = k := by
  unfold value
  constructor
  · intro h
    have hg := Int.eq_of_mul_eq_mul_left (show C ≠ 0 by omega)
      (show C * geom 16 j = C * geom 16 k by omega)
    apply Nat.le_antisymm
    · by_cases hh : k < j
      · have := geom_increasing hh
        omega
      · omega
    · by_cases hh : j < k
      · have := geom_increasing hh
        omega
      · omega
  · rintro rfl
    rfl

theorem collision (v j k : Nat) :
    value 64 v j = value 32 v k ↔ j = 0 ∧ k = 0 := by
  unfold value
  constructor
  · intro hn
    have hg : 2*geom 16 j = geom 16 k := by omega
    cases j <;> cases k <;> simp only [geom] at hg <;> omega
  · rintro ⟨rfl,rfl⟩
    simp [geom]

theorem thickness (v : Nat) :
    15 * geom 16 v = (16 : Int)^v - 1 :=
  geometric 16 v

theorem budget_separation {v w j k : Nat} (hv : v < w) (hk : k ≤ w)
    {C D : Int} (hc : C = 64 ∨ C = 32) (hd : D = 64 ∨ D = 32) :
    value C v j < value D w k := by
  have lo : geom 16 (v+1) ≤ geom 16 w := by
    by_cases hh : v+1 = w
    · rw [hh]; omega
    · exact Int.le_of_lt (geom_increasing (by omega))
  have hi : geom 16 k ≤ geom 16 w := by
    by_cases hh : k = w
    · rw [hh]; omega
    · exact Int.le_of_lt (geom_increasing (by omega))
  rw [geom] at lo
  have := geom_nonneg j
  have := geom_nonneg v
  have := thickness w
  have := thickness v
  unfold value top shift
  rcases hc with rfl | rfl <;> rcases hd with rfl | rfl <;> omega

theorem distinct_count {H labels doubles singles : Nat}
    (addresses : labels = 225*H*H) (overlap : doubles = H)
    (partition : singles + 2*doubles = labels) :
    singles + doubles = 225*H*H - H := by
  omega

theorem two_terminal_values (i j k : Nat) :
    shift 16 15 (value 64 (i+j) j) k =
      top (i+j+k) - 16*(3*geom 16 k + 4*geom 16 (j+k)) ∧
    shift 16 15 (value 32 (i+j) j) k =
      top (i+j+k) - 16*(5*geom 16 k + 2*geom 16 (j+k)) := by
  have h : ∀ a b, geom 16 (a+b) = (16 : Int)^b * geom 16 a + geom 16 b := by
    intro a b
    have := thickness (a+b)
    rw [Int.pow_add] at this
    have := thickness a
    have := thickness b
    grind
  unfold value top shift
  rw [Int.pow_add 16 (i+j) k, h (i+j) k, h j k]
  have := thickness k
  grind

#print axioms geometric
#print axioms shifted
#print axioms linearized
#print axioms trade
#print axioms unit_cancel
#print axioms diagonal
#print axioms lifts
#print axioms lifted_range
#print axioms unique_lift
#print axioms wrap
#print axioms sum_wrap
#print axioms block_balance
#print axioms aligned_count
#print axioms two_orders
#print axioms mixed_units
#print axioms shift_increase
#print axioms repeated_shift
#print axioms least_period
#print axioms period_225
#print axioms mixed_offsets
#print axioms first_witnesses
#print axioms inner_shift
#print axioms two_values
#print axioms geom_nonneg
#print axioms geom_increasing
#print axioms same_order
#print axioms collision
#print axioms thickness
#print axioms budget_separation
#print axioms distinct_count
#print axioms two_terminal_values

end Primorial.MixedBudget
