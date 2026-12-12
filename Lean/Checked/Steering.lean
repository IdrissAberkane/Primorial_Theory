import Std

/-! CH07. The cost of stopping at a prescribed number of carrier bits.
Words in this file are in decoding order, last forward letter first. -/
namespace Primorial.Steering

inductive Letter where
  | A | C | V
  deriving DecidableEq
open Letter

def bits : List Letter → Nat
  | [] => 0
  | .A :: w => 1 + bits w
  | _ :: w => 2 + bits w

def depth : List Letter → Nat
  | [] => 0
  | .V :: w => depth w
  | _ :: w => 1 + depth w

/-- At the last unresolved odd bit choose V instead of C. -/
inductive Stop : Nat → List Letter → Prop
  | empty : Stop 0 []
  | odd : Stop 1 [.V]
  | takeA {m w} (hw : Stop m w) : Stop (m+1) (.A :: w)
  | takeC {m w} (hw : Stop m w) : Stop (m+2) (.C :: w)
  | takeV {m w} (hw : Stop m w) : Stop (m+2) (.V :: w)

theorem bit_cost {m w} (hw : Stop m w) :
    m ≤ bits w ∧ bits w ≤ m + 1 ∧ w.length ≤ m := by
  induction hw <;> simp only [bits, List.length_cons, List.length_nil] <;> omega

theorem a_route (m : Nat) : Stop m (List.replicate m A) := by
  induction m with
  | zero => exact Stop.empty
  | succ m ih => rw [List.replicate_succ]; exact Stop.takeA ih

theorem a_depth (m : Nat) : depth (List.replicate m A) = m := by
  induction m with
  | zero => rfl
  | succ m ih => simp [List.replicate_succ, depth, ih, Nat.add_comm]

theorem depth_le {m w} (hw : Stop m w) : depth w ≤ m := by
  induction hw <;> simp only [depth] <;> omega

theorem unique_max {m w} (hw : Stop m w) (h : depth w = m) :
    w = List.replicate m A := by
  induction hw with
  | empty => rfl
  | odd => simp [depth] at h
  | takeA _ ih =>
    rw [List.replicate_succ, ih (by simp only [depth] at h; omega)]
  | takeC hw _ => have := depth_le hw; simp only [depth] at h; omega
  | takeV hw _ => have := depth_le hw; simp only [depth] at h; omega

theorem competitor_depth {m w} (hw : Stop m w)
    (hne : w ≠ List.replicate m A) : depth w + 1 ≤ m := by
  have h := depth_le hw
  have hh : depth w ≠ m := fun e => hne (unique_max hw e)
  omega

/-- In a normalized reversed word at depth m-1, either exactly one C
    occurs or the odd final bit was decoded by the one-letter V. -/
theorem runner_up {m w} (hw : Stop m w) (h : depth w + 1 = m) :
    w = List.replicate (m-1) A ++ [V] ∨
    ∃ i j, i+j+2 = m ∧ w = List.replicate i A ++ C :: List.replicate j A := by
  induction hw with
  | empty => simp [depth] at h
  | odd => exact .inl rfl
  | @takeA m w hw ih =>
    simp only [depth] at h
    rcases ih (by omega) with hv | ⟨i,j,e,hc⟩
    · left
      rw [hv, show m+1-1 = (m-1)+1 by omega, List.replicate_succ]
      rfl
    · right
      exact ⟨i+1, j, by omega, by rw [hc,List.replicate_succ]; rfl⟩
  | @takeC m w hw _ =>
    simp only [depth] at h
    right
    exact ⟨0,m,by omega,by rw [unique_max hw (by omega)]; rfl⟩
  | takeV hw _ => have := depth_le hw; simp only [depth] at h; omega

/-- Parent identities give unique bit codes and the final one-bit tie. -/
theorem binary_codes (u a c v : Int)
    : (3*a = 2*u → a % 2 = 0) ∧ (3*c = 4*u-1 → c % 4 = 1) ∧
      (v = 4*u-1 → v % 4 = 3) := by omega

theorem tie_formula {u c v : Int} (hc : 3*c = 4*u-1) (hv : v = 4*u-1) :
    v = 3*c := by omega

theorem tie_overlap (c v : Nat) (hv : v = 3*c) (j : Nat) :
    3^j ∣ c ↔ 3^(j+1) ∣ v := by
  rw [hv, Nat.pow_succ', Nat.mul_dvd_mul_iff_left (by decide : 0 < 3)]

theorem ambiguity (c v : Int) (h : v = 3*c) : c % 2 = v % 2 := by omega

theorem loop_one : 3*(1 : Int) = 4*1-1 := by decide

/-- Zero output modulo 2^m forces all decoded actions to be A. -/
theorem zero_step (m y u : Nat) (h : 2^(m+1) ∣ y) (ha : 2*u = 3*y) :
    2^m ∣ u := by
  obtain ⟨j,hj⟩ := h
  refine ⟨3*j, ?_⟩
  rw [hj, Nat.pow_succ] at ha
  have h' : 3 * (2^m * 2 * j) = 2 * (2^m * (3*j)) := by
    simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  omega

theorem last_lift (t D Q : Nat) (hq : 1 ≤ Q) :
    (∀ i, i < Q → t + D*i ≤ t + D*(Q-1)) ∧ Q-1 < Q := by
  exact ⟨fun i hi => Nat.add_le_add_left (Nat.mul_le_mul_left D (by omega)) _, by omega⟩

theorem radius_upper (t D Q : Nat) (ht : t < D) (hq : 1 ≤ Q) :
    t + D*(Q-1) < D*Q := by
  have h : D*Q = D*(Q-1)+D := by rw [← Nat.mul_succ, show (Q-1).succ = Q by omega]
  omega

theorem last_dominates (t D N Q : Nat) (hd : 3*D ≤ N) (hq : 2 ≤ Q) :
    D*Q ≤ t + N*(Q-1) := by
  have a : Q ≤ 3*(Q-1) := by omega
  have b := Nat.mul_le_mul_left D a
  have c := Nat.mul_le_mul_right (Q-1) hd
  rw [← Nat.mul_assoc, Nat.mul_comm D 3] at b
  omega

theorem competitor {m w} (hw : Stop m w) (hne : w ≠ List.replicate m A)
    (t Q s : Nat) (hq : 2 ≤ Q) (hs : s < 3^depth w * Q) :
    s < t + 3^m*(Q-1) := by
  have h := Nat.pow_le_pow_right (by decide : 0 < 3) (competitor_depth hw hne)
  rw [Nat.pow_succ'] at h
  exact Nat.lt_of_lt_of_le hs (last_dominates t _ _ _ h hq)

theorem spacing (p t s : Nat) (h : s % p = t) (hne : s ≠ t) :
    p ≤ s := by
  apply Classical.byContradiction
  intro hl
  exact hne ((Nat.mod_eq_of_lt (by omega : s < p)).symm.trans h)

theorem runner_dominates (p t s : Nat) (h : s % p = t % p) (hne : t < p → s ≠ t) :
    p ≤ max t s := by
  by_cases ht : t < p
  · rw [Nat.mod_eq_of_lt ht] at h
    exact Nat.le_trans (spacing p t s h (hne ht)) (Nat.le_max_right ..)
  · omega

/-- In one gap of length g, distances d=0,...,g-1 satisfy d ≥ H-1-z
    exactly g-(H-1-z) times (Nat subtraction). -/
theorem gap_count (g k : Nat) :
    ((List.range g).filter (fun d => decide (k ≤ d))).length = g-k := by
  induction g with
  | zero => simp
  | succ g ih =>
    rw [List.range_succ, List.filter_append, List.length_append, ih]
    by_cases h : k ≤ g <;> simp [h] <;> omega


/-- A single congruence encodes both final integrality and the phased output.
    The input t here is the launch value, not the length of the initial wait. -/
theorem launch_target (M t d D Q a : Int) :
    (∃ y, M*t-d = D*y ∧ Q ∣ y-a) ↔ D*Q ∣ M*t-(d+D*a) := by
  constructor
  · rintro ⟨y,hy,j,hj⟩
    exact ⟨j, by grind⟩
  · rintro ⟨j,hj⟩
    exact ⟨a+Q*j, by grind, j, by grind⟩

/-- After i initial A letters and a single C, j final A letters yield
    exactly the numerator offset 2^j 3^i and denominator 3^(i+1+j). -/
theorem single_c (z u c y : Int) (i j : Nat)
    (hi : 3^i*u = 2^i*z) (hc : 3*c = 4*u-1) (hj : 3^j*y = 2^j*c) :
    3^(i+1+j)*y = 2^j*(2^(i+2)*z-3^i) := by
  rw [Int.pow_add 3, Int.mul_assoc, hj, Int.pow_succ, Int.pow_add 2]
  grind

/-- When k=m-2 is the low-cost cutoff, all these schedules are too early
    to displace the better of the two selected candidate waits. -/
theorem short_suffix (k a t s b : Nat) (ha : a ≤ k) (hb : b < 3^a)
    (h : s % (3^k) = t % (3^k)) (hne : t < 3^k → s ≠ t) :
    b < max t s := by
  have c := Nat.pow_le_pow_right (by decide : 0 < 3) ha
  have d := runner_dominates _ _ _ h hne
  omega

/-- Binary precision three with no ternary restriction. At u=2 the
    two waits for AAA and AC are two and five respectively. -/
def orbit (u : Nat) : Nat → Nat
  | 0 => u
  | t+1 => 4*orbit u t-1

theorem example_aaa :
    ((List.range 3).map fun t => orbit 2 t % 27) = [2,7,0] ∧
    8 * orbit 2 2 / 27 = 8 := by decide

theorem example_ac :
    ((List.range 6).map fun t => orbit 2 t % 9) = [2,7,0,8,4,6] ∧
    orbit 2 5 = 1707 ∧ 8 * 1707 - 3 = 9 * 1517 ∧
    1517 % 8 = 5 := by decide

end Primorial.Steering

#print axioms Primorial.Steering.bit_cost
#print axioms Primorial.Steering.a_route
#print axioms Primorial.Steering.a_depth
#print axioms Primorial.Steering.depth_le
#print axioms Primorial.Steering.unique_max
#print axioms Primorial.Steering.competitor_depth
#print axioms Primorial.Steering.runner_up
#print axioms Primorial.Steering.binary_codes
#print axioms Primorial.Steering.tie_formula
#print axioms Primorial.Steering.tie_overlap
#print axioms Primorial.Steering.ambiguity
#print axioms Primorial.Steering.loop_one
#print axioms Primorial.Steering.zero_step
#print axioms Primorial.Steering.last_lift
#print axioms Primorial.Steering.radius_upper
#print axioms Primorial.Steering.last_dominates
#print axioms Primorial.Steering.competitor
#print axioms Primorial.Steering.spacing
#print axioms Primorial.Steering.runner_dominates
#print axioms Primorial.Steering.gap_count
#print axioms Primorial.Steering.launch_target
#print axioms Primorial.Steering.single_c
#print axioms Primorial.Steering.short_suffix
#print axioms Primorial.Steering.example_aaa
#print axioms Primorial.Steering.example_ac
