import Std

/-! Chapter 14, section 2. Denominators cleared for grid errors and layer counts. -/
namespace Primorial.DoubleBoundary

theorem cycles (q m h r b : Nat) :
    (m*h+b)*q+r*h = (m*q+r)*h+q*b := by
  grind

theorem arc_max {q r h b : Nat} (hr : r ≤ q) (hb : b ≤ r) (ha : b ≤ h) :
    q*b ≤ r*(q-r)+r*h := by
  have u := Nat.mul_le_mul_left (q-r) hb
  have v := Nat.mul_le_mul_left r ha
  have e : q*b = (q-r)*b+r*b := by rw [← Nat.add_mul, Nat.sub_add_cancel hr]
  rw [e, Nat.mul_comm r (q-r)]
  omega

theorem arc_tight {q r : Nat} (hr : r ≤ q) :
    q*r = r*(q-r)+r*r := by
  rw [← Nat.mul_add, Nat.sub_add_cancel hr, Nat.mul_comm]

theorem arc_quarter (q r : Int) : 4*r*(q-r) ≤ q*q := by
  have h : 0 ≤ (q-2*r)*(q-2*r) := by
    by_cases h : 0 ≤ q-2*r
    · exact Int.mul_nonneg h h
    · have a : 0 ≤ -(q-2*r) := by omega
      have b := Int.mul_nonneg a a
      grind
  grind

theorem run_example : 10 + 3*(7-3) = 22 := by decide

theorem spin_cap {q r : Nat} (hr : r ≤ q) : 2*min r (q-r) ≤ q := by
  omega

theorem horizontal_sum {xs : List Nat} (K : Nat) (h : ∀ a ∈ xs, a ≤ K) :
    xs.sum ≤ xs.length * K := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have u := h a (by simp)
    have v := ih (fun z hz => h z (by simp [hz]))
    rw [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

theorem two_sides {s h v : Int} (a : -h ≤ s ∧ s ≤ h) (b : -v ≤ s ∧ s ≤ v) :
    -(min h v) ≤ s ∧ s ≤ min h v := by
  omega

theorem half_spin {p m B : Int} (a : -B ≤ p ∧ p ≤ B) (b : -B ≤ m ∧ m ≤ B) :
    -(2*B) ≤ p-m ∧ p-m ≤ 2*B := by
  omega

def column (q : Nat) : Int :=
  ((List.range 10).map fun i =>
    let a := (45+i)%q
    if 45+i < q*q ∨ a = 0 then (0 : Int) else if 2*a < q then 1 else -1).sum

theorem signed_example : column 3 = 0 ∧ column 5 = 0 ∧ column 7 = 1 := by
  decide

def crossings : Nat → Nat → Nat → Nat
  | _, _, 0 => 0
  | a, b, t+1 => crossings a b t + if (a ≤ t ∧ t < b) ∨ (b ≤ t ∧ t < a) then 1 else 0

theorem crossing_total (a b t : Nat) :
    crossings a b t = (min a t - min b t) + (min b t - min a t) := by
  induction t with
  | zero => simp [crossings]
  | succ t ih =>
    rw [crossings, ih]
    split <;> omega

theorem variation {a b t : Nat} (ha : a ≤ t) (hb : b ≤ t) :
    crossings a b t = a-b + (b-a) := by
  rw [crossing_total, Nat.min_eq_left ha, Nat.min_eq_left hb]

theorem prefix_range {u v lo hi : Int} (hu : lo ≤ u ∧ u ≤ hi) (hv : lo ≤ v ∧ v ≤ hi) :
    -(hi-lo) ≤ u-v ∧ u-v ≤ hi-lo := by
  omega

theorem tight_parts {a b u v : Int} (ha : a ≤ u) (hb : b ≤ v) (h : a+b = u+v) :
    a = u ∧ b = v := by
  omega

theorem short_span {q h : Nat} (hh : h ≤ q) (hp : 0 < q) (hd : q ∣ h-1) :
    h-1 = 0 := by
  apply Classical.byContradiction
  intro hn
  have hq := Nat.le_of_dvd (by omega : 0 < h-1) hd
  omega

theorem grid_center (m q : Nat) :
    (m*q)*q = m*q + m*q*(q-1) := by
  cases q with
  | zero => simp
  | succ q => simp [Nat.mul_add, Nat.add_comm]

theorem tail_center {r q t : Int} (h : 0 ≤ t) (u : t ≤ 2*r*(q-1)) (v : 0 ≤ r) :
    -r*q ≤ r*(q-1)-t ∧ r*(q-1)-t ≤ r*q := by
  grind

theorem atom_lower {z w d p : Int} (hz : w-p ≤ z) (hu : z ≤ d) :
    w-p ≤ d := by omega

theorem two_scales {d w e h : Int} (hl : w-e ≤ d) (hu : d ≤ w+e) (hr : d ≤ h) :
    -e ≤ d-w ∧ d-w ≤ min e (h-w) := by omega

theorem short_column {top base cut : Nat} (h : base ≤ top) :
    top - max base cut ≤ top - base := by omega

end Primorial.DoubleBoundary
#print axioms Primorial.DoubleBoundary.cycles
#print axioms Primorial.DoubleBoundary.arc_max
#print axioms Primorial.DoubleBoundary.arc_tight
#print axioms Primorial.DoubleBoundary.arc_quarter
#print axioms Primorial.DoubleBoundary.run_example
#print axioms Primorial.DoubleBoundary.spin_cap
#print axioms Primorial.DoubleBoundary.horizontal_sum
#print axioms Primorial.DoubleBoundary.two_sides
#print axioms Primorial.DoubleBoundary.half_spin
#print axioms Primorial.DoubleBoundary.signed_example
#print axioms Primorial.DoubleBoundary.crossing_total
#print axioms Primorial.DoubleBoundary.variation
#print axioms Primorial.DoubleBoundary.prefix_range
#print axioms Primorial.DoubleBoundary.tight_parts
#print axioms Primorial.DoubleBoundary.short_span
#print axioms Primorial.DoubleBoundary.grid_center
#print axioms Primorial.DoubleBoundary.tail_center
#print axioms Primorial.DoubleBoundary.atom_lower
#print axioms Primorial.DoubleBoundary.two_scales
#print axioms Primorial.DoubleBoundary.short_column
