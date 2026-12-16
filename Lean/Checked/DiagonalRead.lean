import Std

/-! Chapter 23, Part M. Integer components of the diagonal reading test. -/
namespace Primorial.DiagonalRead

-- CH23.LEM014
theorem marker (A b : Nat) (hb : b < A) : A ≤ A+b ∧ A+b < 2*A := by omega

theorem clip_ratio (h m j : Nat) (hh : h ≤ m) :
    (h-j)*m ≤ h*(m-j) := by
  have t := Nat.mul_le_mul_right j hh
  rw [Nat.sub_mul, Nat.mul_sub, Nat.mul_comm j m]
  exact Nat.sub_le_sub_left t _

theorem c_digit (u y : Int) (h : 3*y = 4*u-1) :
    3*(y-1) = 4*(u-1) := by omega

-- CH23.THM021
def defect (A B d n : Int) := (A-B)*n-d

theorem forward (A B d n y : Int) (h : B*y = A*n-d) :
    B*defect A B d y = A*defect A B d n := by
  unfold defect
  have he : B*((A-B)*y-d) = (A-B)*(B*y)-B*d := by grind
  rw [he,h]
  grind

theorem ancestor (A B d n z : Int) (h : A*z=B*n+d) :
    defect A B d n = A*(n-z) := by
  unfold defect
  rw [Int.mul_sub, h]
  grind

theorem replay_step (A B d n : Int) :
    B ∣ defect A B d n ↔ B ∣ A*n-d := by
  unfold defect
  constructor
  · rintro ⟨k,h⟩
    exact ⟨k+n,by rw [Int.mul_add,← h]; grind⟩
  · rintro ⟨k,h⟩
    exact ⟨k-n,by rw [Int.mul_sub,← h]; grind⟩

theorem too_large (n z t : Nat) (hz : 0 < z) (hn : z < n)
    (ht : n ≤ t) : ¬ t ∣ n-z := by
  intro h
  have := Nat.le_of_dvd (show 0 < n-z by omega) h
  omega

theorem gap_nine : 2*4^9 < (3:Nat)^12 := by decide

-- CH23.THM022
theorem compare_interaction (b : Nat) (hb : 1 < b) :
    2 < 1+b ∧ 1+b < 2*b := by omega

theorem layer_sum (b i : Nat) :
    (b+1)^(i+1) = b*(b+1)^i + (b+1)^i := by
  rw [Nat.pow_succ]
  grind

theorem one_lift (a b t y : Nat) (ha : 0 < a) (hy : a*y = a*(b*t)) :
    b ∣ y := by
  exact ⟨t,Nat.eq_of_mul_eq_mul_left ha hy⟩

-- CH23.PROP014
theorem reuse (old added g total : Nat)
    (h : old*added = g*total) (ho : 0 < old) (hg : 0 < g) :
    total = old ↔ added = g := by
  constructor
  · intro ht
    rw [ht,Nat.mul_comm g old] at h
    exact Nat.eq_of_mul_eq_mul_left ho h
  · intro he
    rw [he,Nat.mul_comm old g] at h
    exact Nat.eq_of_mul_eq_mul_left hg h.symm

theorem coincidence (a b x u v : Int)
    (ha : x-a = u) (hb : x-b = v) : a-b = v-u := by omega

theorem nested_bit (b x small large : Int) (h : b ∣ large)
    (he : large ∣ x-small) : b ∣ x-small := by
  obtain ⟨j, hj⟩ := h
  obtain ⟨k, hk⟩ := he
  exact ⟨j*k, by rw [hk,hj,Int.mul_assoc]⟩

-- CH23.THM023
theorem matrix_error (a b m x y : Int) :
    m*(a+b)-x-y = (m*a-x)+(m*b-y) := by grind

theorem cell_error (m k n h : Int) :
    m^2*n-k = m*(m*n-h)+(m*h-k) := by grind

theorem exponent : 7*24 > (164:Nat) := by decide

-- CH23.COR016
theorem two_rows (a b x y : Int) :
    a*x+b*y-(b*x+a*y)=(a-b)*(x-y) := by grind

theorem product_step (u v x y : Nat) (h : u ≤ v) (g : x ≤ y) :
    u*x ≤ v*y := Nat.mul_le_mul h g

/-- CH23.LEM014. Fixed-width capacity for six selections on thirty rows,
    with thirty possible displayed runs and with one prescribed run. -/
theorem parking_bits_30 :
    30 * 2^14 < 593775 ∧ 593775 ≤ 30 * 2^15 ∧
    2^19 < 593775 ∧ 593775 ≤ (2:Nat)^20 := by decide

end Primorial.DiagonalRead

#print axioms Primorial.DiagonalRead.marker
#print axioms Primorial.DiagonalRead.clip_ratio
#print axioms Primorial.DiagonalRead.c_digit
#print axioms Primorial.DiagonalRead.forward
#print axioms Primorial.DiagonalRead.ancestor
#print axioms Primorial.DiagonalRead.replay_step
#print axioms Primorial.DiagonalRead.too_large
#print axioms Primorial.DiagonalRead.gap_nine
#print axioms Primorial.DiagonalRead.compare_interaction
#print axioms Primorial.DiagonalRead.layer_sum
#print axioms Primorial.DiagonalRead.one_lift
#print axioms Primorial.DiagonalRead.reuse
#print axioms Primorial.DiagonalRead.coincidence
#print axioms Primorial.DiagonalRead.nested_bit
#print axioms Primorial.DiagonalRead.matrix_error
#print axioms Primorial.DiagonalRead.cell_error
#print axioms Primorial.DiagonalRead.exponent
#print axioms Primorial.DiagonalRead.two_rows
#print axioms Primorial.DiagonalRead.product_step
#print axioms Primorial.DiagonalRead.parking_bits_30
