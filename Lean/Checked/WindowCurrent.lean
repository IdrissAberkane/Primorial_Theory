import Std

/-! Chapter 14. Prefix charges, incidence sums and branch probabilities
    in the half-coordinate of a positive odd integer. -/
namespace Primorial.WindowCurrent

def parent (u : Nat) : Nat :=
  if u % 2 = 0 then 3*u/2 else if u % 4 = 1 then (3*u+1)/4 else (u+1)/4

theorem upper_side (L i : Nat) (h : 0 < i) (hi : i ≤ L) (hl : L % 4 = 0) :
    2*L < parent (L+i) ↔ i % 2 = 0 ∧ L < 3*i := by
  unfold parent
  split
  · omega
  split <;> omega

theorem lower_side (L i : Nat) (h : 0 < i) (hi : i ≤ L) (hl : L % 4 = 0) :
    parent (L+i) ≤ L ↔ i % 4 = 3 ∨ (i % 4 = 1 ∧ 3*i < L) := by
  unfold parent
  split
  · omega
  split <;> omega

theorem both_counts (L : Nat) (h : L % 12 = 4 ∨ L % 12 = 8) :
    L/4 + (L/3+3)/4 = (L+2)/3 ∧ L/2 - (L/3)/2 = (L+2)/3 := by
  omega

theorem suffix_charge (L i : Nat) (hi : i ≤ L) (hl : L % 4 = 0) :
    L/4 - (i+1)/4 ≤ L/2 - i/2 := by omega

def charge (b : Bool) (x : Int) : Int := if b then x else 0
structure Edge where
  src : Bool
  dst : Bool
  value : Int

theorem boundary_step (a b : Bool) (x : Int) :
    charge b x - charge a x =
      charge (b && !a) x - charge (a && !b) x := by
  cases a <;> cases b <;> simp [charge]

theorem boundary_sum (es : List Edge) :
    (es.map (fun e => charge e.dst e.value - charge e.src e.value)).sum =
    (es.map (fun e => charge (e.dst && !e.src) e.value)).sum -
    (es.map (fun e => charge (e.src && !e.dst) e.value)).sum := by
  induction es with
  | nil => simp
  | cons e es ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    rw [boundary_step e.src e.dst e.value]
    omega

theorem missing_step (d k e : Nat) (he : e ≤ k) :
    d + e > k ↔ d > k - e := by omega

theorem invisible_child (u : Nat) (h : u % 3 = 2) :
    (4*u-1) % 3 = 1 ∧ parent (4*u-1) = u := by
  unfold parent
  split
  · omega
  split <;> omega

theorem depth_increment (d k : Nat) :
    min d (k+1) = min d k + if k < d then 1 else 0 := by
  split <;> omega

theorem tilted_split (z : Nat) : 12*z + 3*z + z = 16*z := by omega

theorem overshoot (a b h : Nat) (ha : a < h) (hb : 2*b ≤ 3*a) :
    2*b < 3*h := by omega

def peak (u : Nat) : Nat → Nat
  | 0 => 0
  | d+1 => max (parent u) (peak (parent u) d)

theorem sample_excursions :
    (((List.range 64).filter (fun i => 192 < peak (65+i) 3)).length = 15) ∧
    peak 128 3 = 432 := by decide +kernel

theorem mean_gap : 3^7 > (2:Nat)^11 ∧ 25*100 > 21*112 := by decide

theorem cap_transfer (bad total den H growth : Nat)
    (hbad : 3*H*bad ≤ 7*total) (hsize : growth ≤ H*den) :
    3*growth*bad ≤ 7*total*den := by
  calc
    _ ≤ 3*(H*den)*bad := Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hsize)
    _ = 3*H*bad*den := by grind
    _ ≤ _ := Nat.mul_le_mul_right _ hbad

end Primorial.WindowCurrent

#print axioms Primorial.WindowCurrent.upper_side
#print axioms Primorial.WindowCurrent.lower_side
#print axioms Primorial.WindowCurrent.both_counts
#print axioms Primorial.WindowCurrent.suffix_charge
#print axioms Primorial.WindowCurrent.boundary_step
#print axioms Primorial.WindowCurrent.boundary_sum
#print axioms Primorial.WindowCurrent.missing_step
#print axioms Primorial.WindowCurrent.invisible_child
#print axioms Primorial.WindowCurrent.depth_increment
#print axioms Primorial.WindowCurrent.tilted_split
#print axioms Primorial.WindowCurrent.overshoot
#print axioms Primorial.WindowCurrent.sample_excursions
#print axioms Primorial.WindowCurrent.mean_gap
#print axioms Primorial.WindowCurrent.cap_transfer
