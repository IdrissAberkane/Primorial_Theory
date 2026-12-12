import Std

/-! CH05. Group frequencies h and the short variables l in cells of h/l.
The cell width is p/k². Rational widths can be cleared before using in_strip.
The determinant, common divisor and spacing statements use signed integers. -/
namespace Primorial.Resonance

def det (h l u v : Int) := h*v - u*l

def bucket (h l k p : Int) := (h*k*k) / (l*p)

theorem bucket_interval {h l k p : Int} (hl : 0 < l) (hp : 0 < p) :
    bucket h l k p * (l*p) ≤ h*k*k ∧
    h*k*k < (bucket h l k p + 1)*(l*p) :=
  ⟨Int.ediv_mul_le _ (by have := Int.mul_pos hl hp; omega),
   Int.lt_ediv_add_one_mul_self _ (Int.mul_pos hl hp)⟩

theorem in_strip {h l u v k p i : Int} (hl : 0 < l) (hv : 0 < v)
    (hi : h*k*k < (i+1)*(l*p)) (hj : i*(v*p) ≤ u*k*k) :
    det h l u v * (k*k) < l*v*p := by
  have a := Int.mul_lt_mul_of_pos_right hi hv
  have b := Int.mul_le_mul_of_nonneg_right hj (by omega : 0 ≤ l)
  unfold det
  grind

theorem close {h l u v k p : Int} (hk : 0 < k) (hp : 0 < p)
    (hl : 0 < l) (hv : 0 < v) (hL : l ≤ 2*k) (hV : v ≤ 2*k)
    (same : bucket h l k p = bucket u v k p) :
    det h l u v < 4*p := by
  have hi := (bucket_interval (h:=h) (k:=k) hl hp).2
  rw [same] at hi
  have a := in_strip hl hv hi (bucket_interval hv hp).1
  have b := Int.mul_le_mul_of_nonneg_right hL (by omega : 0 ≤ v)
  have c := Int.mul_le_mul_of_nonneg_left hV (by omega : 0 ≤ 2*k)
  have d := Int.mul_le_mul_of_nonneg_right (Int.le_trans b c) (by omega : 0 ≤ p)
  apply Int.lt_of_mul_lt_mul_right _ (Int.mul_nonneg (by omega : 0 ≤ k) (by omega : 0 ≤ k))
  grind

theorem same_cell {h l u v k p : Int} (hk : 0 < k) (hp : 0 < p)
    (hl : 0 < l) (hv : 0 < v) (hL : l ≤ 2*k) (hV : v ≤ 2*k)
    (same : bucket h l k p = bucket u v k p) :
    -4*p < det h l u v ∧ det h l u v < 4*p := by
  have left := close hk hp hv hl hV hL same.symm
  have right := close hk hp hl hv hL hV same
  unfold det at *
  omega

theorem determinant_multiple {h l g : Int} (hh : g ∣ h) (hl : g ∣ l)
    (u v : Int) : g ∣ det h l u v := by
  obtain ⟨x, hx⟩ := hh
  obtain ⟨y, hy⟩ := hl
  exact ⟨x*v-u*y, by unfold det; grind⟩

theorem partner_step {h l u v u' v' a b c d g : Int}
    (unit : a*c+b*d = 1) (hh : h = g*c) (hl : l = g*d) (hg : 0 < g)
    (he : det h l u v = det h l u' v') :
    ∃ t : Int, u-u' = c*t ∧ v-v' = d*t := by
  unfold det at he
  have he' : g*(c*(v-v')) = g*(d*(u-u')) := by grind
  have eq : c*(v-v') = d*(u-u') := Int.eq_of_mul_eq_mul_left (by omega : g ≠ 0) he'
  refine ⟨a*(u-u')+b*(v-v'), ?_, ?_⟩
  · have s := congrArg (· * (u-u')) unit
    have r := congrArg (b * ·) eq
    grind
  · have s := congrArg (· * (v-v')) unit
    have r := congrArg (a * ·) eq
    grind

theorem phase_numerator (n m h l u v : Int) :
    n*h*(m*v) - n*u*(m*l) = n*m*det h l u v := by
  unfold det
  grind

theorem dyadic_product {k m y l x : Int} (hm : 0 < m)
    (hl : k ≤ l) (hu : l < 2*k) (hx : m ≤ x) (hb : x < 2*m)
    (hlo : y < x*l) (hhi : x*l ≤ 2*y) :
    y < 4*m*k ∧ m*k ≤ 2*y := by
  have a := Int.mul_lt_mul_of_pos_right hb (by omega : 0 < l)
  have b := Int.mul_lt_mul_of_pos_left hu (by omega : 0 < 2*m)
  have c := Int.mul_le_mul_of_nonneg_right hx (by omega : 0 ≤ l)
  have d := Int.mul_le_mul_of_nonneg_left hl (by omega : 0 ≤ m)
  grind

theorem archive_range (x y h : Int) (lower : 23*x ≤ 24*y)
    (upper : y ≤ x) (h0 : 0 ≤ h) (h1 : 24*h ≤ x) :
    y ≤ h+2*x-y ∧ 6*(h+2*x-y) ≤ 7*y := by omega

theorem archive_shift (y f k r : Int) (hy : 0 ≤ y) (hf : y ≤ f)
    (hF : 6*f ≤ 7*y) (hk : 2*k ≤ y) (hr : 9*r = y) :
    9*(f+r+k) ≤ 16*y ∧ 9*(k-f) ≤ -2*y := by omega

theorem degree_step (k : Nat) (hk : 2 ≤ k) :
    2*(2^k-2)+2 = 2^(k+1)-2 := by
  have h : 4 ≤ 2^k := Nat.pow_le_pow_right (by decide : 0 < 2) hk
  rw [Nat.pow_succ]
  omega

/-- Scale of a first difference in the high derivative induction. -/
theorem next_scale (g m a k : Int)
    (lo : m+a ≤ g) (hi : g ≤ k+m-a) : a ≤ g-m ∧ g+a-m ≤ k := by omega

theorem pooled_count (base extra x y z : Int)
    (h : x = y+z) (hy : -base ≤ y ∧ y ≤ base)
    (hz : -extra ≤ z ∧ z ≤ extra) :
    -(base+extra) ≤ x ∧ x ≤ base+extra := by omega

/-- Numerator of the drop of a term 1/(j+t) over consecutive equal bins. -/
theorem decreasing_bins (a d : Int) :
    (a+d)*(a+2*d) - 2*a*(a+2*d) + a*(a+d) = 2*d*d := by grind

theorem archive_saving :
    17*20 < 19*18 ∧ 11*20 < 19*12 ∧ 24*19 < 23*20 := by decide

theorem dual_square (c x z : Int) (hc : c = z*z) :
    c + x*x - 2*x*z = (x-z)*(x-z) := by grind

theorem critical_case (a q n : Nat)
    (h : n < q^a) : n % (q^a) = n := Nat.mod_eq_of_lt h

theorem collision_example :
    bucket 4 12 10 5 = bucket 5 15 10 5 ∧
    bucket 4 12 10 5 = bucket 5 16 10 5 ∧
    det 4 12 5 15 = 0 ∧ det 4 12 5 16 = 4 := by decide

#print axioms bucket_interval
#print axioms in_strip
#print axioms close
#print axioms same_cell
#print axioms determinant_multiple
#print axioms partner_step
#print axioms phase_numerator
#print axioms dyadic_product
#print axioms archive_range
#print axioms archive_shift
#print axioms degree_step
#print axioms next_scale
#print axioms pooled_count
#print axioms decreasing_bins
#print axioms archive_saving
#print axioms dual_square
#print axioms critical_case
#print axioms collision_example

end Primorial.Resonance
