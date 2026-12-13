import Std

/-! Chapter 13. Exact finite algebra for moving mirror profiles and aligned columns.
The energy identities use integral arrays after clearing denominators. -/
namespace Primorial.MirrorBalance

def sumOver {α : Type} (xs : List α) (f : α → Int) : Int :=
  (xs.map f).sum

theorem profile_sum {α : Type} (xs : List α) (f g : α → Int) :
    sumOver xs (fun x => (g x - f x)^2) =
      sumOver xs (fun x => (f x)^2) + sumOver xs (fun x => (g x)^2)
      - 2*sumOver xs (fun x => f x * g x) := by
  induction xs with
  | nil => simp [sumOver]
  | cons x xs ih =>
    simp only [sumOver, List.map_cons, List.sum_cons] at *
    rw [ih]
    grind

theorem mirror_overlap {α : Type} (xs : List α) (f g : α → Int)
    (h : sumOver xs (fun x => (f x)^2) = sumOver xs (fun x => (g x)^2)) :
    sumOver xs (fun x => (g x - f x)^2) =
      2 * (sumOver xs (fun x => (f x)^2) - sumOver xs (fun x => f x * g x)) := by
  rw [profile_sum, ← h]
  omega

def evenAt (f : Int → Int) (a : Int) := ∀ x, f (a-x) = f x

theorem centre_coset (f : Int → Int) (a b : Int) (ha : evenAt f a) :
    evenAt f b ↔ ∀ x, f (x + (b-a)) = f x := by
  constructor
  · intro hb x
    rw [show x + (b-a) = b-(a-x) by omega, hb, ha]
  · intro h x
    rw [show b-x = (a-x)+(b-a) by omega, h, ha]

theorem signed_cancellation (f g : Int → Int) (a : Int) :
    (∀ x, f (a-x)-f x = g (a-x)-g x) ↔ evenAt (fun x => f x-g x) a := by
  unfold evenAt
  simp only
  constructor <;> intro h x <;> have hx := h x <;> omega

theorem unit_period (f : Int → Int) (h : ∀ x, f (x+1) = f x) (t : Nat) :
    f t = f 0 := by
  induction t with
  | zero => rfl
  | succ t ih => rw [Int.natCast_succ, h, ih]

theorem adjacent_signed (f g : Int → Int) (a : Int)
    (h : ∀ x, f (a-x)-f x = g (a-x)-g x)
    (k : ∀ x, f (a+1-x)-f x = g (a+1-x)-g x) (t : Nat) :
    f t - g t = f 0 - g 0 := by
  have ha := (signed_cancellation f g a).mp h
  have hb := (signed_cancellation f g (a+1)).mp k
  have step := (centre_coset (fun x => f x-g x) a (a+1) ha).mp hb
  rw [show a+1-a = 1 by omega] at step
  exact unit_period (fun x => f x-g x) step t

theorem sign_block (a b s : Int) (h : s=1 ∨ s= -1) :
    (s*a-s*b)^2 = (a-b)^2 := by
  rcases h with rfl|rfl <;> grind

def profile15 (s x : Int) :=
  10 + s * (if x%3 = 0 then 2 else -1) * (if x%5 = 0 then 4 else -1)

def rawProfile (s c : Int) :=
  sumOver (List.range 15) (fun x => (profile15 s (c-x)-profile15 s x)^2)

theorem one_centre : rawProfile 1 1 = 210 ∧ rawProfile (-1) 1 = 210 ∧
    profile15 1 1 - profile15 1 0 = -7 ∧
    profile15 (-1) 1 - profile15 (-1) 0 = 7 := by decide

theorem shifted_increment (U D : Int) (j h : Nat) :
    U^(j+h)-1 = U^h * (U^j-1) + (U^h - 1) ∧
    D*(U^(j+h)-1) = D*(U^h*(U^j-1)) + D*(U^h-1) := by
  rw [Int.pow_add]
  grind

theorem shifted_column (p b Hh Hj Hjh Uh : Int) (h : Hjh = Hh + Uh*Hj) :
    p + b*Hjh = (p+b*Hh) + b*Uh*Hj := by rw [h]; grind

theorem aligned_sum (rows : List (Int × Int)) (t : Int) :
    sumOver rows (fun p => p.1 + p.2*t) =
      sumOver rows Prod.fst + sumOver rows Prod.snd * t := by
  induction rows with
  | nil => simp [sumOver]
  | cons p xs ih =>
    simp only [sumOver, List.map_cons, List.sum_cons] at *
    rw [ih]
    grind

theorem opposite_sign (a b : Int) (h : (a%3 = 1 ∧ b%3 = 2) ∨ (a%3 = 2 ∧ b%3 = 1)) :
    (a-b)%3 ≠ 0 := by omega

theorem scaled_progression (a b c d t : Int) :
    a + b*(c+d*t) = (a+b*c) + b*d*t := by grind

theorem orbit_floor (r d v : Nat) :
    r ≤ d+1+v ↔ r-(d+1) ≤ v := by omega

theorem lag_digit (d r h : Nat) (hh : h + 1 = r) :
    r ≤ d+1+h := by omega

theorem shifted_parity (b k : Int) (h : k%3=1) :
    (b*k)%3 = b%3 := by rw [Int.mul_emod, h, Int.mul_one, Int.emod_emod]

theorem balanced_signs (α β n : Int) (h : α+β= -1) :
    n*α + n*β = -n := by rw [← Int.mul_add, h]; grind

def tracks (b : Nat) := (List.range 3).map (fun h => b * 4^(9*h) % 81)

theorem all_tracks :
    tracks 64 ++ tracks 2048 ++ tracks 4096 ++ tracks 524288 =
      [64,10,37,23,77,50,46,73,19,56,29,2] := by decide

theorem distinct_tracks : [64,10,37,23,77,50,46,73,19,56,29,2].Nodup := by decide

theorem repeat_three : 4^27 % 81 = 1 := by decide

end Primorial.MirrorBalance

#print axioms Primorial.MirrorBalance.profile_sum
#print axioms Primorial.MirrorBalance.mirror_overlap
#print axioms Primorial.MirrorBalance.centre_coset
#print axioms Primorial.MirrorBalance.signed_cancellation
#print axioms Primorial.MirrorBalance.unit_period
#print axioms Primorial.MirrorBalance.adjacent_signed
#print axioms Primorial.MirrorBalance.sign_block
#print axioms Primorial.MirrorBalance.one_centre
#print axioms Primorial.MirrorBalance.shifted_increment
#print axioms Primorial.MirrorBalance.shifted_column
#print axioms Primorial.MirrorBalance.aligned_sum
#print axioms Primorial.MirrorBalance.opposite_sign
#print axioms Primorial.MirrorBalance.scaled_progression
#print axioms Primorial.MirrorBalance.orbit_floor
#print axioms Primorial.MirrorBalance.lag_digit
#print axioms Primorial.MirrorBalance.shifted_parity
#print axioms Primorial.MirrorBalance.balanced_signs
#print axioms Primorial.MirrorBalance.all_tracks
#print axioms Primorial.MirrorBalance.distinct_tracks
#print axioms Primorial.MirrorBalance.repeat_three
