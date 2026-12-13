import Std

/-! Digit boxes, pooled drift, partial waves and cutoff scales.
    Integer algebra after clearing denominators. -/
namespace Primorial.DigitVolume

theorem clip_product (s x y u v : Int) (hx : x ≤ s) (hy : y ≤ s)
    (hu : 0 ≤ u) (hv : 0 ≤ v) :
    x*y + (s-u)*(s-v) ≤ s*s + (x-u)*(y-v) := by
  have h₁ := Int.mul_nonneg (show 0 ≤ s-x by omega) hv
  have h₂ := Int.mul_nonneg hu (show 0 ≤ s-y by omega)
  grind

theorem split_count (m r p h b v : Int) :
    p*(m*h+b) - (m*p+r)*v = (m*p+r)*(h-v) + p*b - r*h := by grind

theorem overlap (p r h b : Int) (hr : 0 ≤ r) (hrp : r ≤ p)
    (hb : 0 ≤ b) (br : b ≤ r) (bh : b ≤ h) (cover : r+h ≤ p+b) :
    -(r*(p-r)) ≤ p*b-r*h ∧ p*b-r*h ≤ r*(p-r) := by
  have hu := Int.mul_nonneg (show 0 ≤ p-r by omega) (show 0 ≤ r-b by omega)
  have hv := Int.mul_nonneg hr (show 0 ≤ h-b by omega)
  have hl := Int.mul_nonneg (show 0 ≤ p-r by omega) hb
  have hk := Int.mul_nonneg hr (show 0 ≤ p+b-r-h by omega)
  grind

theorem moving_error (d g e h : Int) (lower : g-e ≤ d) (upper : d ≤ g+e)
    (row : d ≤ h) : g-e ≤ d ∧ d ≤ min h (g+e) := by omega

theorem pooled_faces : (9-4)*25 + (25-16)*9 = 206 ∧ 2*225 = 450 := by decide

theorem block_prefix (l d q p u : Int) :
    l*(p+d) + u*q = l*p + (l*d+u*q) := by grind

theorem chord_pair (a b : Int) : (a-b) - (b-a) = 2*(a-b) := by omega

theorem phase_swap (k d r q : Int) (hd : d+r = q) :
    (k+d)+r = k+q := by omega

theorem aligned (w u v : Int) (first : u = 0) (last : v = 0) :
    (w+v)-(w+u) = 0 := by omega

theorem box_budget (p r : Int) : p^2 - 4*r*(p-r) = (p-2*r)^2 := by grind

theorem two_scales (q j k : Nat) (h : j ≤ k) :
    q^(k-j)*q^j = q^k := by rw [← Nat.pow_add, Nat.sub_add_cancel h]

#print axioms clip_product
#print axioms split_count
#print axioms overlap
#print axioms moving_error
#print axioms pooled_faces
#print axioms block_prefix
#print axioms chord_pair
#print axioms phase_swap
#print axioms aligned
#print axioms box_budget
#print axioms two_scales

end Primorial.DigitVolume
