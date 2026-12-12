import Std

/-! Chapter 12. Finite block estimates and the distinction between an
    observed path and its conditional CRT ensemble. -/
namespace Primorial.PascalCCT

theorem band_sum {xs : List Nat} (D : Nat) (h : ∀ a ∈ xs, a ≤ D) :
    xs.sum ≤ xs.length * D := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have hb := ih (fun z hz => h z (by simp [hz]))
    rw [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

theorem quadratic_step {d m : Nat} (h : d ≤ m) : d*d ≤ d*m :=
  Nat.mul_le_mul_left d h

theorem floor_step {d D l m : Nat} (hd : d ≤ D) (hm : l ≤ m) :
    l*(d*d) ≤ m*(D*D) :=
  Nat.mul_le_mul hm (Nat.mul_le_mul hd hd)

def scaled (a : List (Nat × Nat)) : Nat × Nat :=
  a.foldr (fun p t => (p.1*t.1,p.2*t.2)) (1,1)

theorem mask_count (G W m : Nat) (hw : W ≤ 2^m) : W*G ≤ 2^m*G :=
  Nat.mul_le_mul_right G hw

theorem priced_product {xs : List (Nat × Nat)} (h : ∀ z ∈ xs, z.1 ≤ z.2) :
    (scaled xs).1 ≤ (scaled xs).2 := by
  induction xs with
  | nil => simp [scaled]
  | cons z xs ih =>
    exact Nat.mul_le_mul (h z (by simp)) (ih (fun p hp => h p (by simp [hp])))

theorem mask_factor (m W G : Nat) : W * (2^m * G) = 2^m * (W * G) := by
  grind

theorem active_count (m zeros K : Nat) (h : m + zeros = K) :
    2^K = 2^m * 2^zeros := by rw [← h, Nat.pow_add]

theorem four_bands :
    (306:Nat) + 307 + 307 + 307 = 1227 ∧
    (150:Nat) + 144 + 147 + 147 = 588 := by decide

def gain (x : Int) (positive : Bool) : Int := if positive then x else -x

theorem upper_gain (x : Int) (choice : Bool) :
    gain x choice ≤ (x.natAbs:Int) := by
  unfold gain
  split <;> omega

theorem best_gain (x : Int) :
    gain x (decide (0 ≤ x)) = (x.natAbs:Int) := by
  unfold gain
  split <;> simp_all <;> omega

theorem best_record (xs : List Int) :
    (xs.map (fun x => gain x (decide (0 ≤ x)))).sum =
      ((xs.map Int.natAbs).sum:Int) := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    simp only [List.map_cons, List.sum_cons, Int.natCast_add]
    rw [ih, best_gain]

theorem squared_gap (m n a b : Int) :
    (m+n)*(n*a*a + m*b*b) - m*n*(a+b)*(a+b) = (n*a-m*b)*(n*a-m*b) := by
  grind

def mismatch (x y : Bool) : Nat := if x = y then 0 else 1

def dist : List Bool → List Bool → Nat
  | x :: xs, y :: ys => mismatch x y + dist xs ys
  | _, _ => 0

theorem antipodal (xs ys : List Bool) (h : xs.length = ys.length) :
    dist xs ys + dist xs (ys.map Bool.not) = xs.length := by
  induction xs generalizing ys with
  | nil => simp [dist]
  | cons a xs ih =>
    cases ys with
    | nil => simp at h
    | cons b ys =>
      have he := ih ys (by simpa using h)
      have hd : mismatch a b + mismatch a (!b) = 1 := by
        cases a <;> cases b <;> decide
      rw [List.map_cons, dist, dist, List.length_cons]
      omega

theorem distance_window (near opposite m r z h : Nat)
    (hs : near + opposite = m) (l : r < near) (u : r < opposite)
    (hl : near ≤ h) (hu : h ≤ near+z) : r < h ∧ h + r < m + z := by omega

theorem finite_window (d : Nat) (l : 459 < d) (u : d + 459 < 1228 + 17) :
    460 ≤ d ∧ d ≤ 785 := by omega

theorem zero_limit : (3:Nat)^17 < 200000000 ∧ 200000000 < 3^18 := by decide

theorem union_estimate (W X V : Nat) (h : 2*X*V*10000 < W) : 2*X*V < W := by
  omega

def bin (n : Nat) : Nat → Nat
  | 0 => 1
  | j+1 => bin n j * (n-j) / (j+1)

def sumBin (n : Nat) : Nat → Nat
  | 0 => 1
  | j+1 => sumBin n j + bin n (j+1)

def fourCount : Nat := bin 306 150 * bin 307 144 * (bin 307 147)^2

set_option maxRecDepth 8192 in
set_option maxHeartbeats 500000 in
theorem large_class : 2^1207 < fourCount ∧ fourCount < 2^1208 := by
  decide +kernel

set_option maxRecDepth 8192 in
set_option maxHeartbeats 500000 in
theorem certified_radius : 2*100000000*sumBin 1227 459*10000 < fourCount := by
  decide +kernel

end Primorial.PascalCCT

#print axioms Primorial.PascalCCT.band_sum
#print axioms Primorial.PascalCCT.quadratic_step
#print axioms Primorial.PascalCCT.floor_step
#print axioms Primorial.PascalCCT.mask_count
#print axioms Primorial.PascalCCT.priced_product
#print axioms Primorial.PascalCCT.mask_factor
#print axioms Primorial.PascalCCT.active_count
#print axioms Primorial.PascalCCT.four_bands
#print axioms Primorial.PascalCCT.upper_gain
#print axioms Primorial.PascalCCT.best_gain
#print axioms Primorial.PascalCCT.best_record
#print axioms Primorial.PascalCCT.squared_gap
#print axioms Primorial.PascalCCT.antipodal
#print axioms Primorial.PascalCCT.distance_window
#print axioms Primorial.PascalCCT.finite_window
#print axioms Primorial.PascalCCT.zero_limit
#print axioms Primorial.PascalCCT.union_estimate
#print axioms Primorial.PascalCCT.large_class
#print axioms Primorial.PascalCCT.certified_radius
