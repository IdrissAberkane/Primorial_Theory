import Std

/-!
CH04 · ARC §04. Integer indexing and phase arithmetic for the spectral branches.
A phase is represented by its numerator at a stated common denominator.
No trigonometric or complex-valued inequality is assumed here.
-/

namespace Primorial.Branches

/-- A mixed index n+R*m lies in the product range and recovers both digits. -/
theorem join_index (R S n m : Int) (hn : 0 ≤ n) (hn' : n < R)
    (hm : 0 ≤ m) (hm' : m < S) :
    0 ≤ n + R*m ∧ n + R*m < R*S ∧ (n + R*m) % R = n ∧ (n + R*m) / R = m := by
  have hr : 0 < R := by omega
  have hp := Int.mul_nonneg (show 0 ≤ R by omega) hm
  have hq := Int.mul_le_mul_of_nonneg_left (show m+1 ≤ S by omega)
    (show 0 ≤ R by omega)
  rw [Int.mul_add, Int.mul_one] at hq
  refine ⟨by omega, by omega, ?_, ?_⟩
  · rw [Int.add_mul_emod_self_left, Int.emod_eq_of_lt hn hn']
  · rw [Int.add_mul_ediv_left _ _ (by omega), Int.ediv_eq_zero_of_lt hn hn',
        Int.zero_add]

theorem split_index (R S j : Int) (hr : 0 < R) (hj : 0 ≤ j) (hj' : j < R*S) :
    0 ≤ j % R ∧ j % R < R ∧ 0 ≤ j / R ∧ j / R < S ∧ j % R + R*(j/R) = j := by
  rw [Int.mul_comm] at hj'
  exact ⟨Int.emod_nonneg _ (by omega), Int.emod_lt_of_pos _ hr,
    Int.ediv_nonneg hj (by omega), Int.ediv_lt_of_lt_mul hr hj',
    Int.emod_add_mul_ediv _ _⟩

theorem time_index (R S u v : Int) (hu : 0 ≤ u) (hu' : u < R)
    (hv : 0 ≤ v) (hv' : v < S) :
    0 ≤ S*u+v ∧ S*u+v < R*S ∧ (S*u+v)/S = u ∧ (S*u+v)%S = v := by
  obtain ⟨h₀, h₁, h₂, h₃⟩ := join_index S R v u hv hv' hu hu'
  rw [Int.add_comm (S*u) v, Int.mul_comm R S]
  exact ⟨h₀, h₁, h₃, h₂⟩

/-- theta = p/D and child n emit the phase (p+D*n)/(D*R). -/
def branch (D p n : Int) := p + D*n

theorem nested_branch (D p R n m : Int) :
    branch (D*R) (branch D p n) m = branch D p (n+R*m) := by
  unfold branch
  grind

/-- On clearing D*R*S, the discarded whole turns are precisely u*m. -/
theorem phase_split (D p R S n m u v : Int) :
    (S*u+v) * branch D p (n+R*m) =
      S*u * branch D p n + v * branch (D*R) (branch D p n) m + (D*R*S)*(u*m) := by
  unfold branch
  grind

theorem phase_mod (D p R S n m u v : Int) :
    ((S*u+v) * branch D p (n+R*m)) % (D*R*S) =
      (S*u * branch D p n + v * branch (D*R) (branch D p n) m) % (D*R*S) := by
  rw [phase_split, Int.add_mul_emod_self_left]

/-- For D=1 and p=0 the Rth and Sth root phases leave the twist v*n/(R*S). -/
theorem root_split (R S n m u v : Int) :
    ((S*u+v)*(n+R*m)) % (R*S) = (S*u*n + v*n + R*v*m) % (R*S) := by
  rw [show (S*u+v)*(n+R*m) = (S*u*n + v*n + R*v*m) + (R*S)*(u*m) by grind,
      Int.add_mul_emod_self_left]

/-- At the old frequency h/D with an added (n+R*m)/(R*S), the u phase
has old frequency S*h/D and label n/R. The v phase retains the fine twist. -/
theorem kernel_phase (D h R S n m u v : Int) :
    ((S*u+v) * (R*S*h + D*(n+R*m))) % (D*R*S) =
      (S*u * (R*(S*h) + D*n) + v*(R*S*h + D*n) + (D*R)*v*m) % (D*R*S) := by
  have he := phase_mod D (R*S*h) R S n m u v
  unfold branch at he
  rw [he]
  congr 1
  grind

/-- Raising the branch phase to power R cancels its n-dependent term. -/
theorem root_power (D p R n : Int) :
    (R * branch D p n) % (D*R) = R*p % (D*R) := by
  rw [show R * branch D p n = R*p + (D*R)*n by unfold branch; grind,
      Int.add_mul_emod_self_left]

theorem nearest (D k n : Int) (h : 2 * (k.natAbs : Int) ≤ D) :
    k.natAbs ≤ (branch D k n).natAbs := by
  unfold branch
  by_cases hn : n = 0
  · simp [hn]
  by_cases hp : 0 < n
  · have hb := Int.mul_le_mul_of_nonneg_left (show 1 ≤ n by omega)
      (show 0 ≤ D by omega)
    rw [Int.mul_one] at hb
    omega
  · have hb := Int.mul_le_mul_of_nonneg_left (show n ≤ -1 by omega)
      (show 0 ≤ D by omega)
    rw [Int.mul_neg, Int.mul_one] at hb
    omega

theorem nearest_strict (D k n : Int) (h : 2 * (k.natAbs : Int) < D) (hn : n ≠ 0) :
    k.natAbs < (branch D k n).natAbs := by
  unfold branch
  by_cases hp : 0 < n
  · have hb := Int.mul_le_mul_of_nonneg_left (show 1 ≤ n by omega)
      (show 0 ≤ D by omega)
    rw [Int.mul_one] at hb
    omega
  · have hb := Int.mul_le_mul_of_nonneg_left (show n ≤ -1 by omega)
      (show 0 ≤ D by omega)
    rw [Int.mul_neg, Int.mul_one] at hb
    omega

theorem half_tie (D k : Int) (h : 2*k = D) : branch D k (-1) = -k := by
  unfold branch
  grind

/-- A nonzero child label cannot become the centre by wrapping around RD. -/
theorem wrapped_strict (D k R n j : Int) (h : 2 * (k.natAbs : Int) < D)
    (hn : 0 < n) (hr : n < R) :
    k.natAbs < (branch D k n + (D*R)*j).natAbs := by
  rw [show branch D k n + (D*R)*j = branch D k (n+R*j) by unfold branch; grind]
  apply nearest_strict D k _ h
  intro he
  have hd : R ∣ n := ⟨-j, by grind⟩
  have := Int.le_of_dvd hn hd
  omega

def centred (D p : Int) : Int :=
  if 2*(p%D) ≤ D then p%D else p%D - D

theorem centre_split (D p : Int) : ∃ c : Int, p = centred D p + D*c := by
  have h := Int.emod_add_mul_ediv p D
  unfold centred
  split
  · exact ⟨p/D, h.symm⟩
  · exact ⟨p/D + 1, by grind⟩

/-- For p=k+D*c the original label of the centred child is [-c]_R. -/
theorem centre_label (D p k c n R : Int) (hd : D ≠ 0) (hp : p = k + D*c) :
    branch D p n % (D*R) = k % (D*R) ↔ n % R = (-c) % R := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, Int.emod_eq_emod_iff_emod_sub_eq_zero]
  have he : branch D p n - k = D*(n - -c) := by unfold branch; grind
  rw [he]
  constructor
  · intro h
    obtain ⟨j, hj⟩ := Int.dvd_of_emod_eq_zero h
    rw [Int.mul_assoc] at hj
    exact Int.emod_eq_zero_of_dvd ⟨j, Int.eq_of_mul_eq_mul_left hd hj⟩
  · intro h
    obtain ⟨j, hj⟩ := Int.dvd_of_emod_eq_zero h
    exact Int.emod_eq_zero_of_dvd ⟨j, by grind⟩

/-- A unit cannot send an old positive half-representative to zero or a tie. -/
theorem gauss_interior (D R h : Int) (hu : D.natAbs.Coprime R.natAbs)
    (h₀ : 0 < h) (h₁ : 2*h < D) :
    centred D (R*h) ≠ 0 ∧ 2 * ((centred D (R*h)).natAbs : Int) < D := by
  have hD : 0 < D := by omega
  have hlo := Int.emod_nonneg (R*h) (show D ≠ 0 by omega)
  have hhi := Int.emod_lt_of_pos (R*h) hD
  have avoid : ¬ D ∣ R*(2*h) := by
    intro hd
    have hu' := Int.natAbs_dvd_natAbs.mpr hd
    rw [Int.natAbs_mul] at hu'
    have hdiv : D ∣ 2*h := Int.natAbs_dvd_natAbs.mp (hu.dvd_of_dvd_mul_left hu')
    have := Int.le_of_dvd (show 0 < 2*h by omega) hdiv
    omega
  have he := Int.emod_add_mul_ediv (R*h) D
  have hz : (R*h)%D ≠ 0 := by
    intro hzero
    exact avoid ⟨2*((R*h)/D), by grind⟩
  have ht : 2*((R*h)%D) ≠ D := by
    intro hit
    exact avoid ⟨1 + 2*((R*h)/D), by grind⟩
  unfold centred
  split <;> omega

theorem gauss_nearest (D R h n j : Int) (hu : D.natAbs.Coprime R.natAbs)
    (h₀ : 0 < h) (h₁ : 2*h < D) (hn : 0 < n) (hr : n < R) :
    (centred D (R*h)).natAbs <
      (branch D (centred D (R*h)) n + (D*R)*j).natAbs :=
  wrapped_strict D _ R n j (gauss_interior D R h hu h₀ h₁).2 hn hr

theorem gauss_flip (D R h : Int) (hd : 0 < D) :
    centred D (R*h) < 0 ↔ D < 2*((R*h)%D) := by
  have lo := Int.emod_nonneg (R*h) (show D ≠ 0 by omega)
  have hi := Int.emod_lt_of_pos (R*h) hd
  unfold centred
  split <;> omega

/-- Both tests select exactly the same entries, including repetitions. -/
theorem gauss_list (D R : Int) (hs : List Int) (hd : 0 < D) :
    hs.filter (fun h => decide (centred D (R*h) < 0)) =
      hs.filter (fun h => decide (D < 2*((R*h)%D))) := by
  apply List.filter_congr
  intro h _
  simp only [gauss_flip D R h hd]

theorem seven_flips :
    [1,2,3].filter (fun h : Int => decide (centred 7 (3*h) < 0)) = [2] := by
  decide

/-- A nonconstant phase whose Lth power is one passes this cancellation test. -/
def cancelled (N L z : Int) : Prop := z % N ≠ 0 ∧ (L*z) % N = 0

theorem seven_complete :
    ¬ cancelled (7*3) 3 (branch 7 3 0) ∧
    ¬ cancelled (7*3) 3 (branch 7 3 1) ∧
    ¬ cancelled (7*3) 3 (branch 7 3 2) := by
  unfold cancelled
  decide

theorem seven_window :
    centred 7 (3*1) = 3 ∧ 2 * ((3 : Int).natAbs : Int) < 7 ∧
    cancelled (7*3) 7 (branch 7 3 0) ∧
    branch 7 3 1 % (7*3) = 10 ∧ (7 * branch 7 3 1) % (7*3) = 7 ∧
    ¬ cancelled (7*3) 7 (branch 7 3 1) := by
  unfold cancelled
  decide

#print axioms join_index
#print axioms split_index
#print axioms time_index
#print axioms nested_branch
#print axioms phase_split
#print axioms phase_mod
#print axioms root_split
#print axioms kernel_phase
#print axioms root_power
#print axioms nearest
#print axioms nearest_strict
#print axioms half_tie
#print axioms wrapped_strict
#print axioms centre_split
#print axioms centre_label
#print axioms gauss_interior
#print axioms gauss_nearest
#print axioms gauss_flip
#print axioms gauss_list
#print axioms seven_flips
#print axioms seven_complete
#print axioms seven_window

end Primorial.Branches
