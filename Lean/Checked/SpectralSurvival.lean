import Std

/-! Spectral protection under arithmetic permutations. The scalar identities
    clear denominators. Finite examples use the actual enumeration of labelled moves. -/
namespace Primorial.SpectralSurvival

theorem pooled_loss (a b : Int) :
    2*(a^2 + b^2) - (a+b)^2 = (a-b)^2 := by grind

def normSq (xs : List Int) : Int := (xs.map (fun x => x^2)).sum

def row (x : Int) (xs : List Int) : Int := (xs.map (fun y => (x-y)^2)).sum

def loss : List Int → Int
  | [] => 0
  | x :: xs => row x xs + loss xs

theorem row_identity (x : Int) (xs : List Int) :
    row x xs = (xs.length : Int)*x^2 - 2*x*xs.sum + normSq xs := by
  induction xs with
  | nil => simp [row, normSq]
  | cons y ys ih =>
      simp only [row, normSq, List.map_cons, List.sum_cons, List.length_cons,
        Int.natCast_add, Int.natCast_one] at *
      grind

theorem pair_loss (xs : List Int) :
    loss xs = (xs.length : Int)*normSq xs - xs.sum^2 := by
  induction xs with
  | nil => simp [loss, normSq]
  | cons x ys ih =>
      rw [loss, row_identity, ih]
      simp only [normSq, List.map_cons, List.sum_cons, List.length_cons,
        Int.natCast_add, Int.natCast_one]
      grind

theorem product_gap (a b : Int) :
    1-a*b = (1-a)+a*(1-b) := by grind

theorem radix_step (m M x t z : Nat) :
    m*(M*x+t)+z = (m*M)*x+(m*t+z) := by
  rw [Nat.mul_add, Nat.mul_assoc, Nat.add_assoc]

theorem radix_bound (m M t z : Nat) (ht : t < M) (hz : z < m) :
    m*t+z < m*M := by
  have h := Nat.mul_le_mul_left m ht
  rw [Nat.mul_succ] at h
  omega

theorem clip (a b : Int) (h : b+2 ≤ a) :
    (a-1)^2+(b+1)^2 < a^2+b^2 := by grind

theorem balanced_energy (q k r : Int) :
    q*((q-r)*k^2+r*(k+1)^2)-(q*k+r)^2 = r*(q-r) := by grind

theorem boundary_cap (q r : Int) :
    q*q-4*r*(q-r) = (q-2*r)^2 := by grind

def bins7 (l : List Nat) : List Nat :=
  (List.range 7).map (fun i => (l.map (· % 7)).count i)

theorem nine_labels : bins7 ((List.range 3).flatMap (fun x =>
    (List.range 3).map (fun z => 3*x+z))) = [2,2,1,1,1,1,1] := by decide

theorem incidence_product (q k r : Int) :
    (q*k+r)^2 - q*k^2 - 2*k*r - r - (q-1)*(q*k^2 + 2*k*r) = r*(r-1) := by grind

theorem norm_test (a b c l : Int) (h : a+b-2*c = 2*l) (g : a = b) :
    c = a-l := by omega

theorem square_split (x y : Int) : x^2-y^2 = (x+y)*(x-y) := by grind

def diffs7 (l : List Nat) : List Nat :=
  bins7 (l.flatMap (fun x => l.map (fun y => x+7-y)))

theorem flat_differences : diffs7 [1,2,4] = [3,1,1,1,1,1,1] := by decide

theorem adjacent_differences : diffs7 [0,1,2] = [3,2,1,0,0,1,2] := by decide

theorem no_flat_nine (l : Nat) : 6*l ≠ 2*1 := by omega

theorem event_under (a k r t : Nat) (ha : a ≤ r) (ht : t < a*k+a) :
    t < a*(k+1) ∧ t < a*k+r := by
  rw [Nat.mul_succ]
  omega

theorem event_over (q a k r t : Nat) (ha : a ≤ q) (ht : t < a*k+r) :
    (q-a)*k < q*k+r-t := by
  have h := Nat.mul_le_mul_right k ha
  rw [Nat.sub_mul]
  omega

theorem tilt_mass : (4:Nat)*25 + 5*16 = 180 := by decide

theorem tilt_gap : (5:Nat)*7-2*9 = 17 ∧ 8*8+63 < 17*8 := by decide

end Primorial.SpectralSurvival

#print axioms Primorial.SpectralSurvival.pooled_loss
#print axioms Primorial.SpectralSurvival.row_identity
#print axioms Primorial.SpectralSurvival.pair_loss
#print axioms Primorial.SpectralSurvival.product_gap
#print axioms Primorial.SpectralSurvival.radix_step
#print axioms Primorial.SpectralSurvival.radix_bound
#print axioms Primorial.SpectralSurvival.clip
#print axioms Primorial.SpectralSurvival.balanced_energy
#print axioms Primorial.SpectralSurvival.boundary_cap
#print axioms Primorial.SpectralSurvival.nine_labels
#print axioms Primorial.SpectralSurvival.incidence_product
#print axioms Primorial.SpectralSurvival.norm_test
#print axioms Primorial.SpectralSurvival.square_split
#print axioms Primorial.SpectralSurvival.flat_differences
#print axioms Primorial.SpectralSurvival.adjacent_differences
#print axioms Primorial.SpectralSurvival.no_flat_nine
#print axioms Primorial.SpectralSurvival.event_under
#print axioms Primorial.SpectralSurvival.event_over
#print axioms Primorial.SpectralSurvival.tilt_mass
#print axioms Primorial.SpectralSurvival.tilt_gap
