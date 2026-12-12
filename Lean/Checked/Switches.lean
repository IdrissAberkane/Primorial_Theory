import Std

/-! CH06. ACV switches on the odd coordinate x. An index r counts the current
X and those to its right. A switch of size 3^r j contributes its leading
digit j, multiplied by the product of the horizontal numerators and a power
of four. The aggregate formula works with simultaneous clipped moves. -/

namespace Primorial.Switches

def Z (x : Int) := 3*x+1

def turn : Nat → Int → Int
  | 0, x => x
  | k+1, x => 4 * turn k x + 1

theorem turn_Z (k : Nat) (x : Int) : Z (turn k x) = 4^k * Z x := by
  induction k with
  | zero => simp [turn]
  | succ k ih =>
    rw [turn, Int.pow_succ]
    unfold Z at *
    grind

theorem turn_mod (k : Nat) (x : Int) : turn k x % 3 = (x+k) % 3 := by
  induction k with
  | zero => simp [turn]
  | succ k ih =>
    rw [turn]
    omega

theorem next_slot (x target : Int) :
    ∃ k : Nat, k ≤ 2 ∧ turn k x % 3 = target % 3 := by
  refine ⟨((target-x)%3).toNat, by omega, ?_⟩
  rw [turn_mod]
  omega

theorem latest_slot (x target : Int) (N : Nat) (hn : 2 ≤ N) :
    ∃ k : Nat, k ≤ N ∧ N ≤ k+2 ∧ turn k x % 3 = target % 3 ∧
      ∀ j : Nat, k < j → j ≤ N → turn j x % 3 ≠ target % 3 := by
  refine ⟨N-((x+N-target)%3).toNat, by omega, by omega, ?_, ?_⟩
  · rw [turn_mod]
    omega
  · intro j hj hj'
    rw [turn_mod]
    omega

theorem reserved_gap (t u p e f : Nat) (hu : t+p ≤ u) (he : e ≤ p) :
    t+e ≤ u+f := by
  omega

def reserve : Nat → Nat
  | 0 => 0
  | m+1 => reserve m + 3^(m+1)

theorem closed_budget (m : Nat) : 2*reserve m + 3 = 3^(m+1) := by
  induction m with
  | zero => decide
  | succ m ih =>
    rw [reserve, Nat.pow_succ 3 (m+1)]
    omega

theorem cost (d m c : Nat) :
    2*(2*d + reserve m) + d + c + 3 = 5*d + c + 3^(m+1) := by
  have := closed_budget m
  omega

theorem terminal_room (d e t : Nat) (ht : t ≤ 2*d) :
    t + 2 ≤ 2*(d+1)+e-e := by
  omega

theorem four_unit (n : Nat) : (4 : Int)^n % 3 = 1 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Int.pow_succ]
    omega

theorem first_lift (r : Nat) : ∃ a : Int, 4^(3^r) = 1+3^(r+1)*(1+3*a) := by
  induction r with
  | zero => exact ⟨0, by decide⟩
  | succ r ih =>
    obtain ⟨a,ha⟩ := ih
    let u : Int := 1+3*a
    have hs : (4 : Int)^(3^r) = 1+3^r*3*u := by
      simpa only [u, Int.pow_succ] using ha
    refine ⟨a + 3^r*u^2 + (3^r)^2*u^3, ?_⟩
    rw [Nat.pow_succ 3 r, Int.pow_mul, hs, Int.pow_succ 3 (r+1), Int.pow_succ 3 r]
    have hu : u = 1+3*a := rfl
    grind

theorem primitive_shift (r j : Nat) :
    ∃ a : Int, 4^(3^r*j) = 1+3^(r+1)*(j+3*a) := by
  obtain ⟨u,hu⟩ := first_lift r
  induction j with
  | zero => exact ⟨0, by simp⟩
  | succ j ih =>
    obtain ⟨a,ha⟩ := ih
    refine ⟨a+u+3^r*(j+3*a)*(1+3*u), ?_⟩
    rw [Nat.mul_succ, Int.pow_add, ha, hu]
    simp only [Int.pow_succ, Int.natCast_succ]
    grind

/-- Let B be the suffix product. The common denominator here is the
one for the integer endpoint, so it includes one more factor 3 than Z. -/
theorem displacement (r j v : Nat) (B : Int) :
    ∃ y : Int, B*(4^(v+3^r*j)-4^v) = 3^(r+1)*y ∧ y % 3 = B*j % 3 := by
  obtain ⟨a,ha⟩ := primitive_shift r j
  refine ⟨B*4^v*(j+3*a), ?_, ?_⟩
  · rw [Int.pow_add, ha]
    grind
  · rw [Int.mul_emod, Int.mul_emod B, four_unit]
    rw [Int.add_mul_emod_self_left, Int.mul_one, Int.mul_emod B (j : Int), Int.emod_emod]

theorem positive_shift (r j v : Nat) (B y : Int) (hb : 0 < B) (hj : 0 < j)
    (hy : B*(4^(v+3^r*j)-4^v) = 3^(r+1)*y) : 0 < y := by
  have hp : v < v+3^r*j := Nat.lt_add_of_pos_right (Nat.mul_pos (Nat.pow_pos (by decide)) hj)
  have he := Int.pow_lt_pow_of_lt (by decide : (1 : Int) < 4) hp
  have h := Int.mul_pos hb (Int.sub_pos_of_lt he)
  rw [hy] at h
  apply Classical.byContradiction
  intro hn
  have h' := Int.mul_le_mul_of_nonneg_left (show y ≤ 0 by omega)
    (Int.pow_nonneg (m := r+1) (by decide : (0 : Int) ≤ 3))
  omega

theorem terminal_separation (k j v : Nat) (b y : Int) (hb : b = 2 ∨ b = 4)
    (hj : j % 3 ≠ 0)
    (hy : b*(4^(v+3^(k+1)*j)-4^v) = 9*y) :
    ∃ u : Int, y = 3^k*u ∧ u % 3 ≠ 0 := by
  obtain ⟨u, hu, hm⟩ := displacement (k+1) j v b
  rw [Int.pow_succ, Int.pow_succ] at hu
  refine ⟨u, ?_, ?_⟩
  · grind
  · rcases hb with rfl | rfl <;> omega

/-- The suffix power B = 2^e is always a ternary unit. -/
theorem suffix_unit (e : Nat) : (2 : Int)^e % 3 ≠ 0 := by
  induction e with
  | zero => decide
  | succ e ih =>
    rw [Int.pow_succ]
    omega

/-- Each row records the two correction terms and an endpoint displacement.
Unchanged seats have zero displacement. -/
structure Row where
  low : Int
  high : Int
  jump : Int

def Coherent (N : Int) (s : Row) : Prop := s.low - s.high = N*s.jump

theorem single_row (r l j v : Nat) (B : Int) :
    ∃ y : Int, Coherent (3^(l+r+1))
      ⟨3^l*B*4^(v+3^r*j), 3^l*B*4^v, y⟩ ∧ y % 3 = B*j % 3 := by
  obtain ⟨y,h,h'⟩ := displacement r j v B
  refine ⟨y, ?_, h'⟩
  simp only [Coherent, Nat.add_assoc, Int.pow_add 3]
  grind

theorem sum_displacements (N : Int) (xs : List Row)
    (h : ∀ s ∈ xs, Coherent N s) :
    (xs.map Row.low).sum - (xs.map Row.high).sum = N * (xs.map Row.jump).sum := by
  induction xs with
  | nil => simp
  | cons s xs ih =>
    have h₀ : s.low - s.high = N * s.jump := h s (by simp)
    have h₁ := ih (fun t ht => h t (by simp [ht]))
    simp only [List.map_cons, List.sum_cons]
    grind

theorem simultaneous (N L x y : Int) (xs : List Row) (hn : N ≠ 0)
    (hx : N*x = L - (xs.map Row.low).sum)
    (hy : N*y = L - (xs.map Row.high).sum)
    (h : ∀ s ∈ xs, Coherent N s) :
    y = x + (xs.map Row.jump).sum ∧ Z y = Z x + 3*(xs.map Row.jump).sum := by
  have ha := sum_displacements N xs h
  have he : y = x + (xs.map Row.jump).sum := by
    apply Int.eq_of_mul_eq_mul_left hn
    grind
  unfold Z
  omega

/-- A legal pair of schedules sharing a single X and total V budget t+v. -/
theorem horizontal_block (x b u y : Int) (t v : Nat)
    (h : Z u = b*turn t x) (h' : y = turn v u) :
    3*Z y = b*(4^(t+v)*Z x - 4^v) := by
  have hf := turn_Z t x
  rw [h', turn_Z, h, Int.pow_add]
  unfold Z at hf
  unfold Z
  grind

inductive Trace (x : Int) : Nat → Nat → Int → Prop where
  | nil : Trace x 0 0 x
  | a {d t z y} : Trace x d t z → z ≥ 5 → Z y = 2*z → Trace x (d+1) t y
  | c {d t z y} : Trace x d t z → z ≥ 1 → Z y = 4*z → Trace x (d+1) t y
  | v {d t z} : Trace x d t z → Trace x d (t+1) (4*z+1)

theorem growth {x y : Int} {d t : Nat} (h : Trace x d t y) :
    3^d*4^t*x ≤ 5^d*y := by
  induction h with
  | nil => simp
  | @a d t z y _ hz he ih =>
    unfold Z at he
    have hu := Int.mul_le_mul_of_nonneg_left (show 3*z ≤ 5*y by omega)
      (Int.pow_nonneg (m := d) (by decide : (0 : Int) ≤ 5))
    rw [Int.pow_succ, Int.pow_succ]
    grind
  | @c d t z y _ hz he ih =>
    unfold Z at he
    have hu := Int.mul_le_mul_of_nonneg_left (show 3*z ≤ 5*y by omega)
      (Int.pow_nonneg (m := d) (by decide : (0 : Int) ≤ 5))
    rw [Int.pow_succ, Int.pow_succ]
    grind
  | @v d t z _ ih =>
    have hp := Int.pow_pos (m := d) (by decide : (0 : Int) < 5)
    rw [Int.pow_succ]
    grind

theorem padded_growth (x b y : Int) (v : Nat) (hb : b = 2 ∨ b = 4)
    (hx : 0 < x) (hv : v ≤ 2) (h : 3*Z y = b*(16*Z x - 4^v)) :
    32*(29*x-1) ≤ 3*(29*y-1) := by
  have ht : (4 : Int)^v ≤ 16 := by
    rcases (show v = 0 ∨ v = 1 ∨ v = 2 by omega) with rfl | rfl | rfl <;> decide
  unfold Z at h
  rcases hb with rfl|rfl <;> omega

inductive Padded (x : Int) : Nat → Int → Prop where
  | nil : Padded x 0 x
  | step {d b z y v} : Padded x d z → 0 < z → (b = 2 ∨ b = 4) → v ≤ 2 →
      3*Z y = b*(16*Z z - 4^v) → Padded x (d+1) y

theorem iterated_growth {x y : Int} {d : Nat} (p : Padded x d y) :
    32^d * (29*x-1) ≤ 3^d * (29*y-1) := by
  induction p with
  | nil => simp
  | @step d b z y v _ hz hb hv he ih =>
    have hu := Int.mul_le_mul_of_nonneg_left (padded_growth z b y v hb hz hv he)
      (Int.pow_nonneg (m := d) (by decide : (0 : Int) ≤ 3))
    rw [Int.pow_succ, Int.pow_succ]
    grind

theorem terminal_width (z y b : Int) (e v : Nat)
    (hb : b = 2 ∨ b = 4) (hv : v ≤ 2)
    (h : 3*(Z y-Z z) = b*(4^(v+e)-4^v)) :
    3*(Z y-Z z) ≤ 64*4^e := by
  rw [h, Int.pow_add]
  have hp := Int.pow_pos (m := e) (by decide : (0 : Int) < 4)
  rcases hb with rfl | rfl <;>
    rcases (show v = 0 ∨ v = 1 ∨ v = 2 by omega) with rfl | rfl | rfl <;> grind

/-- E = 3(q−1). Both sides of the physical comparison contain the
same power 4^E, even when the requested ternary resolution grows. -/
theorem spread_ratio (D Zmin R M N : Int)
    (hm : 0 ≤ M)
    (hd : 3*D ≤ 64*R) (hz : 3*R*M ≤ N*Zmin) :
    9*D*M ≤ 64*N*Zmin := by
  have h := Int.mul_le_mul_of_nonneg_right hd hm
  grind

theorem third_threshold (d : Nat) (hd : 2 ≤ d) :
    40*8*5^d < 5*48^d := by
  obtain ⟨k, rfl⟩ := Nat.exists_eq_add_of_le hd
  induction k with
  | zero => decide
  | succ k ih =>
    rw [← Nat.add_assoc, Nat.pow_succ, Nat.pow_succ]
    grind

theorem preserves_odd (k : Nat) (x : Int) (hp : 0 < x) (ho : x % 2 = 1) :
    0 < turn k x ∧ turn k x % 2 = 1 := by
  induction k with
  | zero => exact ⟨hp, ho⟩
  | succ k ih => rw [turn]; omega

/-- At the final X, j ranges over 0 .. q−1. The baseline uses at most two V
letters. All choices stay legal and use a common total 2 + 3(q−1). -/
theorem terminal_packet (x b : Int) (q : Nat) (hb : b = 2 ∨ b = 4)
    (hp : 0 < x) (ho : x % 2 = 1) :
    ∃ t : Nat, t ≤ 2 ∧ ∀ j : Nat, j < q →
      ∃ (v : Nat) (u y : Int), (t+3*j)+v = 2+3*(q-1) ∧
        Z u = b*turn (t+3*j) x ∧ y = turn v u ∧ 0 < y ∧ y % 2 = 1 ∧
        3*Z y = b*(4^(2+3*(q-1))*Z x - 4^v) := by
  obtain ⟨t, ht, hm⟩ := next_slot x b
  refine ⟨t, ht, ?_⟩
  intro j hj
  let v := 2+3*(q-1) - (t+3*j)
  have he : t+3*j+v = 2+3*(q-1) := by unfold v; omega
  let z := turn (t+3*j) x
  have hz : z % 3 = b % 3 := by
    unfold z
    rw [turn_mod]
    rw [turn_mod] at hm
    omega
  obtain ⟨hp',ho'⟩ : 0 < z ∧ z % 2 = 1 := preserves_odd _ x hp ho
  let u := (b*z-1)/3
  have hu : Z u = b*z ∧ 0 < u ∧ u % 2 = 1 := by
    unfold Z u
    rcases hb with rfl | rfl <;> omega
  have hv := preserves_odd v u hu.2.1 hu.2.2
  have hs := horizontal_block x b u (turn v u) (t+3*j) v hu.1 rfl
  rw [he] at hs
  exact ⟨v,u,turn v u,he,hu.1,rfl,hv.1,hv.2,hs⟩

theorem terminal_gap (x b y z : Int) (w v n : Nat)
    (hy : 3*Z y = b*(4^n*Z x - 4^v))
    (hz : 3*Z z = b*(4^n*Z x - 4^w)) :
    b*(4^w-4^v) = 9*(y-z) := by
  unfold Z at *
  grind

/-- Pair of terminal indices with j−i = 3^k*l, 3 not dividing l. -/
theorem terminal_isometry (x b y z : Int) (k l w v n : Nat)
    (hb : b = 2 ∨ b = 4) (hl : l % 3 ≠ 0)
    (hw : w = v+3^(k+1)*l)
    (hy : 3*Z y = b*(4^n*Z x - 4^v))
    (hz : 3*Z z = b*(4^n*Z x - 4^w)) :
    ∃ u : Int, y-z = 3^k*u ∧ u % 3 ≠ 0 := by
  have hg := terminal_gap x b y z w v n hy hz
  rw [hw] at hg
  exact terminal_separation k l v b (y-z) hb hl hg

end Primorial.Switches

#print axioms Primorial.Switches.turn_Z
#print axioms Primorial.Switches.turn_mod
#print axioms Primorial.Switches.next_slot
#print axioms Primorial.Switches.latest_slot
#print axioms Primorial.Switches.reserved_gap
#print axioms Primorial.Switches.closed_budget
#print axioms Primorial.Switches.cost
#print axioms Primorial.Switches.terminal_room
#print axioms Primorial.Switches.four_unit
#print axioms Primorial.Switches.first_lift
#print axioms Primorial.Switches.primitive_shift
#print axioms Primorial.Switches.displacement
#print axioms Primorial.Switches.positive_shift
#print axioms Primorial.Switches.terminal_separation
#print axioms Primorial.Switches.suffix_unit
#print axioms Primorial.Switches.single_row
#print axioms Primorial.Switches.sum_displacements
#print axioms Primorial.Switches.simultaneous
#print axioms Primorial.Switches.horizontal_block
#print axioms Primorial.Switches.growth
#print axioms Primorial.Switches.padded_growth
#print axioms Primorial.Switches.iterated_growth
#print axioms Primorial.Switches.terminal_width
#print axioms Primorial.Switches.spread_ratio
#print axioms Primorial.Switches.third_threshold
#print axioms Primorial.Switches.preserves_odd
#print axioms Primorial.Switches.terminal_packet
#print axioms Primorial.Switches.terminal_gap
#print axioms Primorial.Switches.terminal_isometry
