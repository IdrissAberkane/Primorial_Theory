import Std

/-! Chapter 14. Cubical flux, line runs and packet spacing. -/
namespace Primorial.VolumeFlux

/- Local cubical incidence and a weighted closed-chain identity. -/
theorem opposite_signs (a b : Int) :
    a * (-b) + b * a = 0 := by grind

theorem face_jump (left right value : Int) :
    left * value + right * (-value) = (left - right) * value := by grind

theorem boundary_pair (x xi xj xij : Int) :
    ((xij - xi) - (xj - x)) - ((xij - xj) - (xi - x)) = 0 := by omega

def work (m a b : Int) := m * (b - a)

theorem weighted_line (m f : Nat → Int) (n : Nat) :
    (List.range n |>.map (fun i => work (m i) (f i) (f (i+1)))).sum =
    (List.range n |>.map (fun i =>
       ((if i = 0 then 0 else m (i-1)) - m i) * f i)).sum +
       (if n = 0 then 0 else m (n-1)) * f n := by
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [List.range_succ, List.map_append, List.map_cons, List.map_nil,
      List.sum_append, List.sum_cons, List.sum_nil, Int.add_zero, ih]
    unfold work
    simp only [Nat.succ_ne_zero, ↓reduceIte, Nat.add_one_sub_one]
    grind

/- Travel a lattice path using the forward value minus the starting value. -/
def jumps (f : Nat → Int) (a l : Nat) :=
  (List.range l |>.map (fun i => f (a+i+1) - f (a+i))).sum

theorem run_sum (f : Nat → Int) (a l : Nat) :
    jumps f a l = f (a+l) - f a := by
  induction l with
  | zero => simp [jumps]
  | succ l ih =>
    unfold jumps at *
    rw [List.range_succ, List.map_append, List.sum_append, ih]
    simp [← Nat.add_assoc]
    omega

theorem backward_step (a b : Int) : - (b - a) = a - b := by omega

theorem zero_period (f : Nat → Int) (q : Nat) (h : ∀ i, f (i+q) = f i) (a : Nat) :
    jumps f a q = 0 := by rw [run_sum, h, Int.sub_self]

theorem convex_mix (A B T s : Int) (h : A = s) (k : B = s) :
    T * A + (1 - T) * B = s := by grind

theorem locked (a t : Int) : (t+1) * a - t * a = a := by grind

/- For q = 2m+1 the residue shift by m wraps at most once. -/
def spin (m r : Nat) : Int := if r = 0 then 0 else if r ≤ m then 1 else -1
def level (m r : Nat) : Int := if r ≤ m then 0 else 1
def step (m r : Nat) : Nat := if r ≤ m then r + m else r - m - 1

theorem reduced (m r : Nat) (hr : r ≤ 2*m) :
    step m r = (r + m) % (2*m + 1) := by
  unfold step
  split
  · rw [Nat.mod_eq_of_lt (by omega)]
  · rw [Nat.mod_eq_sub_mod (by omega), Nat.mod_eq_of_lt (by omega)]
    omega

theorem half_jump (m r : Nat) (hr : r ≤ 2*m) :
    level m (step m r) - level m r = spin m r := by
  unfold step level spin
  grind

theorem range_one (m r t : Nat) :
    (level m r - level m t).natAbs ≤ 1 := by
  unfold level
  split <;> split <;> decide

theorem half_run (m : Nat) (r : Nat → Nat) (hr : ∀ i, r i ≤ 2*m)
    (hs : ∀ i, r (i+1) = step m (r i)) (l : Nat) :
    ((List.range l |>.map (fun i => spin m (r i))).sum).natAbs ≤ 1 := by
  have eq : (fun i => spin m (r i)) =
      (fun i => level m (r (0+i+1)) - level m (r (0+i))) := by
    funext i
    simp only [Nat.zero_add, hs, half_jump m _ (hr i)]
  rw [eq]
  have h := run_sum (fun i => level m (r i)) 0 l
  unfold jumps at h
  rw [h]
  exact range_one _ _ _

theorem short_obstruction (m h : Nat) (hh : h < m) :
    spin m 1 + spin m (1+h) = 2 := by
  unfold spin
  grind

/- Clear the legal denominator first. -/
theorem packet (x M D t b y : Int) (h : M*x + b = D*y) :
    M*(x + 2*D*t) + b = D*(y + 2*M*t) := by grind

theorem stride_cost (Q z : Nat) (hp : 1 < z*z) (hd : Q ∣ z*z - 1) :
    Q + 1 ≤ z*z := by
  have := Nat.le_of_dvd (by omega : 0 < z*z - 1) hd
  omega

theorem radix_gap (low high stride i j : Nat)
    (h : low < stride) (hij : i < j) : low + i*stride < high + j*stride := by
  have hh := Nat.mul_le_mul_right stride hij
  rw [Nat.succ_mul] at hh
  omega

theorem strides_example :
    105 ∣ (8*8)^2 - 1 ∧ 105 ∣ (8*43)^2 - 1 := by decide

end Primorial.VolumeFlux
#print axioms Primorial.VolumeFlux.opposite_signs
#print axioms Primorial.VolumeFlux.face_jump
#print axioms Primorial.VolumeFlux.boundary_pair
#print axioms Primorial.VolumeFlux.weighted_line
#print axioms Primorial.VolumeFlux.run_sum
#print axioms Primorial.VolumeFlux.backward_step
#print axioms Primorial.VolumeFlux.zero_period
#print axioms Primorial.VolumeFlux.convex_mix
#print axioms Primorial.VolumeFlux.locked
#print axioms Primorial.VolumeFlux.reduced
#print axioms Primorial.VolumeFlux.half_jump
#print axioms Primorial.VolumeFlux.range_one
#print axioms Primorial.VolumeFlux.half_run
#print axioms Primorial.VolumeFlux.short_obstruction
#print axioms Primorial.VolumeFlux.packet
#print axioms Primorial.VolumeFlux.stride_cost
#print axioms Primorial.VolumeFlux.radix_gap
#print axioms Primorial.VolumeFlux.strides_example
