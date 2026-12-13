import Std

/-! Prefix counts, deletion arithmetic and the two-level threshold in Chapter 16. -/
namespace Primorial.RecursiveVolume

theorem halve_shift (u m t : Nat) :
    (u + 2 * (m*t)) / 2 = u/2 + m*t := by omega

theorem halve_guard (u t : Nat) :
    (u+2*t)%2 = u%2 := by omega

theorem transported (a u v d e m k : Nat)
    (hu : a*u = d*e) (hv : v = u + d*(m*k)) :
    a*v = d*(e+m*(a*k)) := by
  rw [hv, Nat.mul_add, hu, Nat.mul_add]
  ac_rfl

theorem phase_count :
    ([3,4,1,4,5].map fun x : Nat => x%3) = [0,1,1,1,2] := by decide

theorem heavy_min (h r : Nat) : h - min h r = h-r := by omega

theorem child_min (q m h r : Nat) (hr : r ≤ m) :
    q*(m-r)+(h-r) = max (q*(m-r)) (q*m+h-(q+1)*r) := by
  rw [Nat.mul_sub, Nat.add_mul, Nat.one_mul]
  have hqr := Nat.mul_le_mul_left q hr
  omega

theorem monotone_step (x y base loss : Nat) (h : x ≤ y) :
    max base (x-loss) ≤ max base (y-loss) := by omega

theorem adjacent_caps (x y r : Nat) (h₁ : x ≤ y) (h₂ : y ≤ x+1) :
    min x r + min y r = min (x+y) (2*r) := by omega

theorem suffix_test (x y c : Nat) :
    max x y - c = max (x-c) (y-c) := by omega

theorem radix_next (b u v j k : Nat) (h : u < v) (hj : j < b) :
    b*u+j < b*v+k := by
  have hn := Nat.mul_le_mul_left b h
  change b*(u+1) ≤ b*v at hn
  rw [Nat.mul_add, Nat.mul_one] at hn
  omega

theorem digit_bound (u b i : Nat) (hi : i < b) :
    b*u ≤ b*u+i ∧ b*u+i < b*(u+1) := by
  rw [Nat.mul_add, Nat.mul_one]
  omega

theorem full_rows (b m q s : Nat) (h : b = q*m+s) (hs : s < m) :
    b/m = q := by
  rw [h, Nat.add_comm]
  rw [Nat.add_mul_div_right _ _ (by omega : 0 < m), Nat.div_eq_of_lt hs]
  simp

theorem two_hit_arithmetic (q s m : Nat) :
    (q*m+s)^2 = m*(q*q*m+2*q*s) + s^2 := by
  simp only [Nat.pow_two, Nat.add_mul, Nat.mul_add, Nat.two_mul]
  ac_rfl

theorem one_survives (q s : Nat) (hq : 1 ≤ q) (hs : 2 ≤ s) :
    1 ≤ q*s-q := by
  have h := Nat.mul_le_mul_left q hs
  rw [Nat.mul_two] at h
  omega

theorem marginal_case (m q i : Nat) :
    (q*m+1)*i = i + m*(q*i) := by
  rw [Nat.add_mul, Nat.one_mul]
  ac_rfl

theorem gap_at_six :
    (List.range 6).filter (fun i => (6*i+4)%5 = 4) = [0,5] := by decide

theorem hard_rows :
    (List.range 7).filter (fun i =>
      ((List.range 7).filter fun j => (7*i+j)%5 = 4).length = 2) = [2,4] := by decide

end Primorial.RecursiveVolume
#print axioms Primorial.RecursiveVolume.halve_shift
#print axioms Primorial.RecursiveVolume.halve_guard
#print axioms Primorial.RecursiveVolume.transported
#print axioms Primorial.RecursiveVolume.phase_count
#print axioms Primorial.RecursiveVolume.heavy_min
#print axioms Primorial.RecursiveVolume.child_min
#print axioms Primorial.RecursiveVolume.monotone_step
#print axioms Primorial.RecursiveVolume.adjacent_caps
#print axioms Primorial.RecursiveVolume.suffix_test
#print axioms Primorial.RecursiveVolume.radix_next
#print axioms Primorial.RecursiveVolume.digit_bound
#print axioms Primorial.RecursiveVolume.full_rows
#print axioms Primorial.RecursiveVolume.two_hit_arithmetic
#print axioms Primorial.RecursiveVolume.one_survives
#print axioms Primorial.RecursiveVolume.marginal_case
#print axioms Primorial.RecursiveVolume.gap_at_six
#print axioms Primorial.RecursiveVolume.hard_rows
