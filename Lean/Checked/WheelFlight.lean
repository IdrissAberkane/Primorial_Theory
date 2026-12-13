import Std

/-! CH09.THM021. The V ceiling permits unused Vs. Work in positive odd coordinates. -/
namespace Primorial.WheelFlight

inductive Hit : Nat → Nat → Prop where
  | root (v) : Hit v 1
  | a {v x y} (h : Hit v x) (eq : 3*y+1 = 2*x) : Hit v y
  | c {v x y} (h : Hit v x) (ne : x ≠ 1) (eq : 3*y+1 = 4*x) : Hit v y
  | up {v x} (h : Hit v x) : Hit (v+1) (4*x+1)

theorem Hit.odd {v x} (h : Hit v x) : x % 2 = 1 := by
  cases h <;> omega

theorem Hit.extra {v x} (h : Hit v x) : Hit (v+1) x := by
  induction h with
  | root => exact .root _
  | a _ eq ih => exact .a ih eq
  | c _ ne eq ih => exact .c ih ne eq
  | up _ ih => exact .up ih

theorem peel_A {v x y} (h : Hit v y) (hx : x%2 = 1)
    (e : 3*y+1 = 2*x) : Hit v x := by
  cases h with
  | root => omega
  | @a _ u _ hp eq =>
    have : u = x := by omega
    exact this ▸ hp
  | c => omega
  | up => omega

theorem peel_V {v x y} (h : Hit v y) (hx : x%2 = 1)
    (e : y = 4*x+1) : ∃ w, v = w+1 ∧ Hit w x := by
  cases h with
  | root => omega
  | a hp => have := hp.odd; omega
  | c hp => have := hp.odd; omega
  | @up w u hp =>
    have : u = x := by omega
    exact ⟨w, rfl, this ▸ hp⟩

theorem even_wheel (t : Nat) : 3^(2*t) % 4 = 1 := by
  induction t with
  | zero => decide
  | succ t ih =>
    rw [Nat.mul_succ, Nat.pow_add]
    omega

theorem three_lifts {q y : Nat} (hq : q % 4 = 1) (hy : y % 2 = 1)
    (hd : q ∣ y+1) (hb : y < 8*q-1) :
    y = 2*q-1 ∨ y = 4*q-1 ∨ y = 6*q-1 := by
  obtain ⟨j, hj⟩ := hd
  have hj8 : j < 8 := by
    apply Decidable.byContradiction
    intro h
    have := Nat.mul_le_mul_left q (show 8 ≤ j by omega)
    omega
  rw [Nat.mul_comm] at hj
  have cases : j=0 ∨ j=1 ∨ j=2 ∨ j=3 ∨ j=4 ∨ j=5 ∨ j=6 ∨ j=7 := by omega
  rcases cases with h|h|h|h|h|h|h|h <;> rw [h] at hj <;> omega

def seed (q : Nat) := (3*q-1)/2

theorem fork {q : Nat} (hq : q % 4 = 1) (hl : 1 < q) :
    seed q % 2 = 1 ∧ seed q ≠ 1 ∧
    3*(2*q-1)+1 = 4*seed q ∧ 6*q-1 = 4*seed q+1 ∧
    3*(4*q-1)+1 = 2*(6*q-1) := by
  unfold seed
  omega

theorem merge {q v y : Nat} (hq : q % 4 = 1) (hl : 1 < q) (h : Hit v y)
    (hd : q ∣ y+1) (hb : y < 8*q-1) : Hit v (2*q-1) := by
  obtain ⟨ho, hn, hc, hv, ha⟩ := fork hq hl
  have lower : Hit v (6*q-1) → Hit v (2*q-1) := by
    intro ht
    obtain ⟨w, rfl, hp⟩ := peel_V ht ho hv
    exact .c hp.extra hn hc
  rcases three_lifts hq h.odd hd hb with rfl|rfl|rfl
  · exact h
  · exact lower (peel_A h (by omega) ha)
  · exact lower h

theorem descent (r n v : Nat) (hn : 0 < n) :
    Hit v (2*3^r*n-1) ↔ Hit v (2*2^r*n-1) := by
  induction r generalizing n with
  | zero => simp
  | succ r ih =>
    have hp := Nat.mul_pos (Nat.pow_pos (a := 3) (n := r) (by decide)) hn
    rw [Nat.pow_succ, Nat.pow_succ, ← show 2*2^r*(2*n) = 2*(2^r*2)*n by grind,
        ← ih (2*n) (by omega)]
    have he : 3*(2*3^r*(2*n)-1)+1 = 2*(2*(3^r*3)*n-1) := by
      rw [show 2*3^r*(2*n) = 4*(3^r*n) by grind,
          show 2*(3^r*3)*n = 6*(3^r*n) by grind]
      omega
    exact ⟨fun h => .a h he, fun h => peel_A h (by
      rw [show 2*(3^r*3)*n = 6*(3^r*n) by grind]
      omega) he⟩

def Early (v q : Nat) := ∃ y, Hit v y ∧ q ∣ y+1 ∧ y < 8*q-1

theorem early_iff (v t : Nat) (ht : 0 < t) :
    Early v (3^(2*t)) ↔ Hit v (2^(2*t+1)-1) := by
  have hl : 1 < 3^(2*t) := by
    have := Nat.pow_le_pow_right (by decide : 0 < 3) (show 1 ≤ 2*t by omega)
    omega
  have h := descent (2*t) 1 v (by decide)
  rw [Nat.mul_one, Nat.mul_one, Nat.mul_comm 2 (2^(2*t)), ← Nat.pow_succ] at h
  rw [← h]
  constructor
  · rintro ⟨y, hy, hd, hb⟩
    exact merge (even_wheel t) hl hy hd hb
  · intro hy
    exact ⟨_, hy, ⟨2, by omega⟩, by omega⟩

def Covered (v q M : Nat) :=
  ∀ b, b < q → ∃ y, Hit v y ∧ y % q = b ∧ y ≤ M

theorem wheel81 {v M : Nat} (hc : Covered v 81 M) (hm : M < 647) :
    Hit v 31 ∧ Hit v 41 ∧ Hit v 27 := by
  obtain ⟨y, hy, hd, hb⟩ := hc 80 (by decide)
  have h31 : Hit v 31 := (early_iff v 2 (by decide)).mp
    ⟨y, hy, by change 81 ∣ y+1; omega, by change y < 647; omega⟩
  have h41 : Hit v 41 := .c h31 (by decide) (by decide)
  exact ⟨h31, h41, .a h41 (by decide)⟩

theorem numbers :
    seed 81 = 121 ∧ 2*81-1 = 161 ∧ 4*81-1 = 323 ∧
    6*81-1 = 485 ∧ 8*81-1 = 647 ∧ 647%81 = 80 := by decide

theorem peel_C {v x y} (h : Hit v y) (hx : x%2 = 1)
    (e : 3*y+1 = 4*x) : Hit v x := by
  cases h with
  | root => rw [show x = 1 by omega]; exact .root _
  | a hp => have := hp.odd; omega
  | @c _ u _ hp _ eq =>
    have : u = x := by omega
    exact this ▸ hp
  | up hp => have := hp.odd; omega

/-- A successful return certifies an exact cost. No conclusion follows from none. -/
def cost : Nat → Nat → Option Nat
  | 0, y => if y = 1 then some 0 else none
  | n+1, y =>
    if y = 1 then some 0 else
    if y%4 = 3 then cost n ((3*y+1)/2) else
    if y%8 = 1 then cost n ((3*y+1)/4) else
    (cost n ((y-1)/4)).map Nat.succ

theorem cost_iff {n y k : Nat} (hy : y%2 = 1) (h : cost n y = some k) (v : Nat) :
    Hit v y ↔ k ≤ v := by
  induction n generalizing y k v with
  | zero =>
    simp [cost] at h
    obtain ⟨rfl, rfl⟩ := h
    exact iff_of_true (.root _) (Nat.zero_le _)
  | succ n ih =>
    rw [cost] at h
    split at h
    · simp at h
      subst y k
      exact iff_of_true (.root _) (Nat.zero_le _)
    split at h
    · rw [← ih (by omega) h v]
      exact ⟨fun hp => peel_A hp (by omega) (by omega), fun hp => .a hp (by omega)⟩
    split at h
    · rw [← ih (by omega) h v]
      exact ⟨fun hp => peel_C hp (by omega) (by omega),
        fun hp => .c hp (by omega) (by omega)⟩
    cases he : cost n ((y-1)/4) with
    | none => simp [he] at h
    | some j =>
      simp [he] at h
      have parent := ih (by omega) he
      have eq : y = 4*((y-1)/4)+1 := by omega
      constructor
      · intro hp
        obtain ⟨w, hw, hw'⟩ := peel_V hp (by omega) eq
        have := (parent w).mp hw'
        omega
      · intro hk
        have hp := (parent (v-1)).mpr (by omega)
        have hs := hp.up
        rwa [← eq, show v-1+1 = v by omega] at hs

/-- One representative per phase at six Vs, indexed by residue from zero. -/
def reps6 : List Nat :=
  [81,1,245,3,85,5,87,7,89,9,577,11,93,13,419,15,421,17,99,19,101,
   21,427,23,105,25,269,513,271,29,273,355,113,33,115,35,117,37,119,39,607,
   203,123,43,287,45,127,209,453,49,131,51,133,53,135,217,461,57,139,59,
   141,61,305,225,307,65,309,67,149,69,151,557,153,397,317,75,157,77,159,79,647]

/-- At eight Vs four replacements lower the ceiling to 513. No entry requires
more than 42 letters, so this certificate stops by the arrival at 161. -/
def rep8 : Nat → Nat
  | 10 => 91
  | 40 => 283
  | 71 => 395
  | 80 => 161
  | b => reps6[b]?.getD 0

def test (n v M y b : Nat) : Bool :=
  y%2 == 1 && y%81 == b && y ≤ M &&
    match cost n y with
    | none => false
    | some j => decide (j ≤ v)

theorem table_sound {n v M : Nat} {f : Nat → Nat}
    (h : (List.range 81).all (fun b => test n v M (f b) b) = true) :
    Covered v 81 M := by
  intro b hb
  have hc := List.all_eq_true.mp h b (List.mem_range.mpr hb)
  cases eq : cost n (f b) with
  | none => simp [test, eq] at hc
  | some k =>
    simp [test, eq] at hc
    exact ⟨f b, (cost_iff hc.1.1.1 eq v).mpr hc.2, hc.1.1.2, hc.1.2⟩

set_option maxHeartbeats 1500000 in
theorem six : Covered 6 81 647 := by
  apply table_sound (n := 42) (f := fun b => reps6[b]?.getD 0)
  decide +kernel

set_option maxHeartbeats 1500000 in
theorem eight : Covered 8 81 513 := by
  apply table_sound (n := 42) (f := rep8)
  decide +kernel

theorem flight : Hit 8 31 ∧ Hit 8 41 ∧ Hit 8 27 :=
  wheel81 eight (by decide)

theorem first31 (v : Nat) : Hit v 31 ↔ 8 ≤ v :=
  cost_iff (n := 46) (by decide) (by decide) v

theorem first27 (v : Nat) : Hit v 27 ↔ 8 ≤ v :=
  cost_iff (n := 48) (by decide) (by decide) v

theorem threshold (v M : Nat) (hv : v ≤ 7) (hc : Covered v 81 M) : 647 ≤ M := by
  apply Decidable.byContradiction
  intro h
  have := (first31 v).mp (wheel81 hc (by omega)).1
  omega

def lower8 : Nat → Nat
  | 27 => 27
  | 56 => 137
  | b => rep8 b

set_option maxHeartbeats 1500000 in
theorem eight_low : Covered 8 81 453 := by
  apply table_sound (n := 48) (f := lower8)
  decide +kernel

theorem obstruction48 (v M : Nat) (hv : v ≤ 8) (hc : Covered v 81 M) : 453 ≤ M := by
  obtain ⟨y, hy, hd, hb⟩ := hc 48 (by decide)
  have ho := hy.odd
  have hs : y = 129 ∨ y = 291 ∨ 453 ≤ y := by omega
  have h129 : Hit v 129 ↔ 9 ≤ v := cost_iff (n := 52) (by decide) (by decide) v
  have h291 : Hit v 291 ↔ 10 ≤ v := cost_iff (n := 51) (by decide) (by decide) v
  rcases hs with rfl|rfl|hs
  · have := h129.mp hy; omega
  · have := h291.mp hy; omega
  · omega

theorem seven : Covered 7 81 647 := by
  intro b hb
  obtain ⟨y,hy,hd,hm⟩ := six b hb
  exact ⟨y,hy.extra,hd,hm⟩

theorem sharp : Covered 6 81 647 ∧ Covered 7 81 647 ∧ Covered 8 81 453 ∧
    (∀ M, Covered 6 81 M → 647 ≤ M) ∧ (∀ M, Covered 7 81 M → 647 ≤ M) ∧
    (∀ M, Covered 8 81 M → 453 ≤ M) :=
  ⟨six, seven, eight_low, fun M => threshold 6 M (by decide),
    fun M => threshold 7 M (by decide), fun M => obstruction48 8 M (by decide)⟩

#print axioms Hit.odd
#print axioms Hit.extra
#print axioms peel_A
#print axioms peel_V
#print axioms even_wheel
#print axioms three_lifts
#print axioms fork
#print axioms merge
#print axioms descent
#print axioms early_iff
#print axioms wheel81
#print axioms numbers
#print axioms peel_C
#print axioms cost_iff
#print axioms table_sound
#print axioms six
#print axioms eight
#print axioms flight
#print axioms first31
#print axioms first27
#print axioms threshold
#print axioms eight_low
#print axioms obstruction48
#print axioms seven
#print axioms sharp

end Primorial.WheelFlight
