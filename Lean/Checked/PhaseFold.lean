import Std

/-! CH09. The odd input y admits C. The next input 4y+1 admits A. -/
namespace Primorial.PhaseFold

def Z (x : Int) := 3*x+1

def turn : Nat → Int → Int
  | 0, x => x
  | n+1, x => 4 * turn n x + 1

theorem conjugacy (n : Nat) (x : Int) : Z (turn n x) = 4^n * Z x := by
  induction n with
  | zero => simp [turn]
  | succ n ih =>
    rw [turn, Int.pow_succ]
    unfold Z at *
    grind

theorem pair (y c a : Int) (hc : 3*c = 4*y-1) (ha : 3*a = 2*(4*y+1)-1) :
    a = 2*c+1 ∧ Z c = 4*y ∧ Z a = 2*(4*y+1) := by
  unfold Z
  omega

theorem ratio (d : Nat) (q y c a : Int) (hc : 3*c = 4*y-1) (ha : 3*a = 2*(4*y+1)-1) :
    q ∣ turn d c - a ↔ 3*q ∣ 4^d * (4*y) - 2*(4*y+1) := by
  obtain ⟨_,hc',ha'⟩ := pair y c a hc ha
  have E := conjugacy d c
  rw [hc'] at E
  rw [← E, ← ha']
  unfold Z
  constructor
  · rintro ⟨t, h⟩
    exact ⟨t, by grind⟩
  · rintro ⟨t, h⟩
    exact ⟨t, by grind⟩

theorem half_power (r : Nat) :
    3*(3:Int)^r ∣ (2:Int)^(3^r)+1 := by
  induction r with
  | zero => decide
  | succ r ih =>
    obtain ⟨k,hk⟩ := ih
    rw [Int.pow_succ, Nat.pow_succ, Int.pow_mul]
    refine ⟨k*(1 - 3*3^r*k + 3*(3^r)^2*k^2), ?_⟩
    rw [show (2:Int)^(3^r) = 3*3^r*k - 1 by omega]
    grind

theorem match_inputs (y x : Int) :
    2*x - (-2)*(4*y) = 2*(x+4*y) := by omega

theorem match_lift (y z : Int) :
    4*(Z y + Z z)-5 = 3*((4*z+1)+4*y) := by
  unfold Z
  omega

theorem reflection (y z : Int) :
    4 * Z y * Z z - 1 = 3 * ((4*y+1)*(4*z+1) - (2*y)*(2*z)) := by
  unfold Z
  grind

theorem reflected_ratio (q y z : Int) (h : 9*q ∣ 4*Z y*Z z - 1) :
    3*q ∣ (4*y+1)*(4*z+1) - (2*y)*(2*z) := by
  obtain ⟨k,hk⟩ := h
  rw [reflection] at hk
  exact ⟨k,by grind⟩

theorem mirror_indices (q j : Nat) (hj : j < q) :
    4 * (4 * (64:Int)^j) * (4 * 64^(q-1-j)) = 64^q := by
  have h : q = j + (q-1-j) + 1 := by omega
  conv => rhs; rw [h, Int.pow_succ, Int.pow_add]
  grind

theorem balanced_product (y : Int) :
    2 * (4*y) * (2*(4*y+1)) + 1 = (8*y+1)^2 := by grind

/-- At each coordinate the two possible costs are the distance from C
and one plus the forward distance from A. -/
def cost (q d z : Nat) := min z (1 + if d ≤ z then z-d else q+z-d)

theorem cover (q d T : Nat) (hd : 0 < d) (hq : d < q) :
    (∀ z < q, cost q d z ≤ T) ↔ max (d-1) (q-d) ≤ T := by
  constructor
  · intro h
    have left := h (d-1) (by omega)
    have right := h (q-1) (by omega)
    unfold cost at left right
    rw [ite_eq_right (by omega)] at left
    rw [ite_eq_left (by omega)] at right
    omega
  · intro h z hz
    unfold cost
    split <;> omega

theorem coincident (q T : Nat) (hq : 0 < q) :
    (∀ z < q, cost q 0 z ≤ T) ↔ q-1 ≤ T := by
  constructor
  · intro h
    have h' := h (q-1) (by omega)
    simp [cost] at h'
    omega
  · intro h z hz
    unfold cost
    omega

theorem half (h d : Nat) (hd : 0 < d) (hq : d < 2*h+1) :
    (∀ z < 2*h+1, cost (2*h+1) d z ≤ h) ↔ d = h+1 := by
  rw [cover _ _ _ hd hq]
  omega

theorem cut (q d z : Nat) (hz : z < q) :
    (z < d ∨ (∃ i < q-d, z = d+i)) ∧
    ¬ (z < d ∧ ∃ i < q-d, z = d+i) := by
  constructor
  · by_cases h : z < d
    · exact Or.inl h
    · exact Or.inr ⟨z-d,by omega,by omega⟩
  · rintro ⟨h,i,_,hi⟩
    omega

/-- Remove the common 9K factor from the two shifted terms. -/
theorem lift_sum (a b K E s t : Int) :
    4*(a*(1+9*K*E*s) + b*(1+9*K*E*t))-5 =
      (4*(a+b)-5) + 9*K*(4*E*(a*s+b*t)) := by grind

theorem steer_sum (a b D R Q s t : Int) (hD : Q ∣ a-D*b) (hR : Q ∣ D*s+t-R) :
    Q ∣ a*s+b*t-b*R := by
  obtain ⟨m,hm⟩ := hD
  obtain ⟨n,hn⟩ := hR
  exact ⟨m*s + b*n, by grind⟩

theorem lift_target (a b D R K Q E s t L : Int)
    (h : 4*(a+b)-5 = 9*K*L) (hD : Q ∣ a-D*b)
    (hR : Q ∣ D*s+t-R) (hL : Q ∣ L + 4*E*b*R) :
    9*K*Q ∣ 4*(a*(1+9*K*E*s) + b*(1+9*K*E*t))-5 := by
  obtain ⟨m, hm⟩ := steer_sum a b D R Q s t hD hR
  obtain ⟨n, hn⟩ := hL
  rw [lift_sum, h]
  exact ⟨n + 4*E*m, by grind⟩

theorem linear_power (M U : Int) (h : M ∣ U^2) (s : Nat) :
    M ∣ (1+U)^s - (1+U*(s:Int)) := by
  obtain ⟨t,ht⟩ := h
  induction s with
  | zero => simp
  | succ s ih =>
    obtain ⟨j,hj⟩ := ih
    rw [Int.pow_succ, Int.natCast_succ]
    exact ⟨j*(1+U)+t*(s:Int), by grind⟩

theorem cube_coefficient (K F : Int) :
    (1+3*K*F)^3-1 = 9*K*(F+3*K*F^2+3*K^2*F^3) := by grind

theorem C_slope (Q E F D y : Int) (h : Q ∣ E-F) (hs : Q ∣ (D-3)*y-1) :
    Q ∣ E*Z y - F*D*y := by
  obtain ⟨m,hm⟩ := h
  obtain ⟨n,hn⟩ := hs
  exact ⟨m*Z y - F*n, by unfold Z; grind⟩

theorem C_shift (K Q E F D y z s : Int)
    (hy : 9*K*Q ∣ Z z - Z y*(1+9*K*E*s))
    (hD : Q ∣ E*Z y - F*D*y) :
    3*K*Q ∣ 4*z-4*y*(1+3*K*F*D*s) := by
  obtain ⟨m,hm⟩ := hy
  obtain ⟨n,hn⟩ := hD
  unfold Z at hm hn
  exact ⟨4*m+4*n*s, by grind⟩

theorem steer (n s z : Nat) (hs : 0 < s) (hz : z < n*s) :
    ∃ i < n, ∃ t < s, i*s + t = z := by
  refine ⟨z/s, (Nat.div_lt_iff_lt_mul hs).mpr hz, z%s, Nat.mod_lt _ hs, ?_⟩
  rw [Nat.mul_comm, Nat.add_comm]
  exact Nat.mod_add_div z s

theorem final_phase (M x q b y : Int) (h : 3*y = M*x-1) :
    3*q ∣ M*x-1-3*b ↔ q ∣ y-b := by
  rw [← h]
  constructor
  · rintro ⟨t,ht⟩
    exact ⟨t,by grind⟩
  · rintro ⟨t,ht⟩
    exact ⟨t,by grind⟩

theorem distinct_births (x y a c : Int) (ha : 3*a = 2*(2*x+1)-1)
    (hc : 3*c = 4*(2*y+1)-1) : a ≠ c := by omega

theorem birth_cap (s t u v K L : Nat) (h : s ≤ K) (h' : t ≤ L)
    (hA : u ≤ K-s) (hC : v ≤ L-t) :
    s+u ≤ K ∧ t+v ≤ L := by omega

end Primorial.PhaseFold

#print axioms Primorial.PhaseFold.conjugacy
#print axioms Primorial.PhaseFold.pair
#print axioms Primorial.PhaseFold.ratio
#print axioms Primorial.PhaseFold.half_power
#print axioms Primorial.PhaseFold.match_inputs
#print axioms Primorial.PhaseFold.match_lift
#print axioms Primorial.PhaseFold.reflection
#print axioms Primorial.PhaseFold.reflected_ratio
#print axioms Primorial.PhaseFold.mirror_indices
#print axioms Primorial.PhaseFold.balanced_product
#print axioms Primorial.PhaseFold.cover
#print axioms Primorial.PhaseFold.coincident
#print axioms Primorial.PhaseFold.half
#print axioms Primorial.PhaseFold.cut
#print axioms Primorial.PhaseFold.lift_sum
#print axioms Primorial.PhaseFold.steer_sum
#print axioms Primorial.PhaseFold.lift_target
#print axioms Primorial.PhaseFold.linear_power
#print axioms Primorial.PhaseFold.cube_coefficient
#print axioms Primorial.PhaseFold.C_slope
#print axioms Primorial.PhaseFold.C_shift
#print axioms Primorial.PhaseFold.steer
#print axioms Primorial.PhaseFold.final_phase
#print axioms Primorial.PhaseFold.distinct_births
#print axioms Primorial.PhaseFold.birth_cap
