import Std

/-! Integer checks for the current inequalities after clearing denominators.
The clipping step preserves admissible increments. The rational comparison
at the end concerns the logarithmic coefficient in TILT.COR001. -/

namespace Primorial.Edition.Flow

theorem crossing (vi vj ri lj : Int) (hi : vi ≤ ri) (hj : -lj ≤ vj) :
    vi - vj ≤ ri + lj := by omega

theorem run_pair (x y u v s : Int) (hx : x ≤ u) (hy : -y ≤ v)
    (pair : x - y = s) : s ≤ u + v := by omega

def clip (x a b : Int) : Int := min (max x a) b

theorem increments (x y a b c d : Int)
    (h : x ≤ y ∧ y ≤ x+1) (l : a ≤ c ∧ c ≤ a+1)
    (r : b ≤ d ∧ d ≤ b+1) :
    clip x a b ≤ clip y c d ∧ clip y c d ≤ clip x a b + 1 := by
  unfold clip
  omega

theorem reaches (x a b p : Int) (hx : 0 ≤ x ∧ x ≤ p)
    (hl : a ≤ p) (hr : 0 ≤ b) (ordered : a ≤ b) :
    0 ≤ clip x a b ∧ clip x a b ≤ p := by
  unfold clip
  omega

theorem median_pair (x y c : Int) (h : x ≤ c ∧ c ≤ y) :
    (c-x) + (y-c) = y-x ∧ 0 ≤ c-x ∧ 0 ≤ y-c := by omega

set_option exponentiation.threshold 2048 in
theorem slope : 3^861 > (2:Nat)^1361 := by decide +kernel

end Primorial.Edition.Flow
