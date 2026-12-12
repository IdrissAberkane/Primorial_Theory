import Std

/-!
CH04 · ARC §04. Additive rotations, affine units and their digit lifts.
Integers use Euclidean remainders. The positive half-turn wins a tie.
All digit statements are about exact finite quotients.
-/

namespace Primorial.Spiral

def centred (m x : Int) : Int :=
  if 2 * (x % m) ≤ m then x % m else x % m - m

theorem centred_residue (m x : Int) : centred m x % m = x % m := by
  unfold centred
  split
  · exact Int.emod_emod x m
  · rw [show x % m - m = x % m + m * (-1) by omega,
        Int.add_mul_emod_self_left, Int.emod_emod]

theorem centred_bounds (m x : Int) (hm : 0 < m) :
    -m < 2 * centred m x ∧ 2 * centred m x ≤ m := by
  have h₀ := Int.emod_nonneg x (show m ≠ 0 by omega)
  have h₁ := Int.emod_lt_of_pos x hm
  unfold centred
  split <;> omega

theorem centred_unique (m x z : Int) (hm : 0 < m)
    (hz : z % m = x % m) (lo : -m < 2*z) (hi : 2*z ≤ m) :
    z = centred m x := by
  have he := hz.trans (centred_residue m x).symm
  have hd := Int.dvd_of_emod_eq_zero (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp he)
  have hb := centred_bounds m x hm
  have small : (z - centred m x).natAbs < m.natAbs := by omega
  have := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hd small
  omega

theorem centred_refine (m n x : Int) (h : m ∣ n) :
    centred m (centred n x) = centred m x := by
  have he : centred n x % m = x % m := by
    rw [← Int.emod_emod_of_dvd (centred n x) h, centred_residue,
        Int.emod_emod_of_dvd x h]
  unfold centred at *
  rw [he]

theorem centred_add (m x y : Int) :
    centred m (centred m x + centred m y) = centred m (x + y) := by
  have he : (centred m x + centred m y) % m = (x+y) % m := by
    rw [Int.add_emod, centred_residue, centred_residue, ← Int.add_emod]
  unfold centred at *
  rw [he]

theorem centred_mul (m x y : Int) :
    centred m (centred m x * centred m y) = centred m (x * y) := by
  have he : (centred m x * centred m y) % m = (x*y) % m := by
    rw [Int.mul_emod, centred_residue, centred_residue, ← Int.mul_emod]
  unfold centred at *
  rw [he]

def affine (a b x : Int) := a*x + b

def isUnit (m a : Int) := m.natAbs.Coprime a.natAbs

theorem power_unit (q a : Int) (h : isUnit q a) (k : Nat) :
    isUnit (q^k) a := by
  unfold isUnit at *
  rw [Int.natAbs_pow]
  exact h.pow_left k

theorem composite_unit (m a c : Int) (ha : isUnit m a) (hc : isUnit m c) :
    isUnit m (c*a) := by
  unfold isUnit at *
  rw [Int.natAbs_mul]
  exact hc.mul_right ha

theorem compose (a b c d x : Int) :
    affine c d (affine a b x) = affine (c*a) (c*b+d) x := by
  unfold affine
  grind

/-- Euclidean recursion, as in the stand-alone CH03 Atlas unit. -/
theorem bezout (m n : Nat) :
    ∃ s t : Int, (m.gcd n : Int) = m * s + n * t := by
  by_cases hm : m = 0
  · exact ⟨0, 1, by simp [hm]⟩
  · obtain ⟨s, t, h⟩ := bezout (n % m) m
    refine ⟨t - (n : Int) / m * s, s, ?_⟩
    rw [Nat.gcd_rec, h, Int.natCast_emod]
    have hd := Int.emod_add_mul_ediv (n : Int) m
    grind
termination_by m
decreasing_by exact Nat.mod_lt _ (Nat.pos_of_ne_zero hm)

theorem inverse_coefficients (m a : Int) (h : isUnit m a) :
    ∃ s t : Int, a*s + m*t = 1 := by
  unfold isUnit at h
  obtain ⟨u, v, huv⟩ := bezout m.natAbs a.natAbs
  rw [h.gcd_eq_one, ← Int.mul_sign_self m, ← Int.mul_sign_self a] at huv
  exact ⟨a.sign*v, m.sign*u, by grind⟩

/-- Both compositions of the affine map and its inverse reduce to the identity. -/
theorem affine_inverse (m a b : Int) (h : isUnit m a) :
    ∃ s : Int, ∀ x : Int,
      s * (affine a b x - b) % m = x % m ∧
      affine a b (s * (x-b)) % m = x % m := by
  obtain ⟨s, t, ht⟩ := inverse_coefficients m a h
  refine ⟨s, fun x => ?_⟩
  unfold affine
  constructor
  · rw [show s * (a*x + b - b) = x + m * (-t*x) by grind,
        Int.add_mul_emod_self_left]
  · rw [show a * (s * (x-b)) + b = x + m * (-t*(x-b)) by grind,
        Int.add_mul_emod_self_left]

theorem preserve (m a b x y : Int) (h : m ∣ x-y) :
    m ∣ affine a b x - affine a b y := by
  unfold affine
  rw [show a*x+b - (a*y+b) = a*(x-y) by grind]
  exact Int.dvd_mul_of_dvd_right h

theorem reflect_iff (m a b x y : Int) (hu : isUnit m a) :
    m ∣ affine a b x - affine a b y ↔ m ∣ x-y := by
  refine ⟨?_, preserve m a b x y⟩
  intro h
  unfold affine at h
  rw [show a*x+b - (a*y+b) = a*(x-y) by grind] at h
  have hd := Int.natAbs_dvd_natAbs.mpr h
  rw [Int.natAbs_mul] at hd
  unfold isUnit at hu
  exact Int.natAbs_dvd_natAbs.mp (hu.dvd_of_dvd_mul_left hd)

theorem residue_iff (m a b x y : Int) (hu : isUnit m a) :
    affine a b x % m = affine a b y % m ↔ x % m = y % m := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, Int.emod_eq_emod_iff_emod_sub_eq_zero]
  exact ⟨fun h => Int.emod_eq_zero_of_dvd ((reflect_iff m a b x y hu).mp
    (Int.dvd_of_emod_eq_zero h)), fun h => Int.emod_eq_zero_of_dvd
    (preserve m a b x y (Int.dvd_of_emod_eq_zero h))⟩

/-- Advancing by a unit a returns to the start exactly after multiples of m. -/
theorem rotation_period (m a x t : Int) (hu : isUnit m a) :
    (x + t*a) % m = x % m ↔ m ∣ t := by
  have he := reflect_iff m a x t 0 hu
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero]
  have h₁ : x + t*a - x = affine a x t - affine a x 0 := by
    unfold affine
    grind
  rw [h₁]
  rw [Int.sub_zero] at he
  exact ⟨fun h => he.mp (Int.dvd_of_emod_eq_zero h),
    fun h => Int.emod_eq_zero_of_dvd (he.mpr h)⟩

/-- A unit stride has a unique index in one period for each target. -/
theorem orbit (m a b y : Int) (hm : 0 < m) (hu : isUnit m a) :
    ∃ i : Int, 0 ≤ i ∧ i < m ∧ affine a b i % m = y % m ∧
      ∀ j : Int, 0 ≤ j → j < m → affine a b j % m = y % m → j = i := by
  obtain ⟨s, hs⟩ := affine_inverse m a b hu
  let i := s * (y-b) % m
  have h₀ : 0 ≤ i := Int.emod_nonneg _ (by omega)
  have h₁ : i < m := Int.emod_lt_of_pos _ hm
  have hi : affine a b i % m = y % m :=
    ((residue_iff m a b i (s * (y-b)) hu).mpr (Int.emod_emod _ _)).trans (hs y).2
  refine ⟨i, h₀, h₁, hi, ?_⟩
  intro j hj₀ hj₁ hj
  have he := (residue_iff m a b j i hu).mp (hj.trans hi.symm)
  rwa [Int.emod_eq_of_lt hj₀ hj₁, Int.emod_eq_of_lt h₀ h₁] at he

theorem isometry (q a b x y : Int) (hu : isUnit q a) (k : Nat) :
    q^k ∣ affine a b x - affine a b y ↔ q^k ∣ x-y :=
  reflect_iff (q^k) a b x y (power_unit q a hu k)

def shell (q : Int) (k : Nat) (x y : Int) :=
  q^k ∣ x-y ∧ ¬ q^(k+1) ∣ x-y

theorem exact_shell (q a b x y : Int) (hu : isUnit q a) (k : Nat) :
    shell q k (affine a b x) (affine a b y) ↔ shell q k x y := by
  unfold shell
  rw [isometry q a b x y hu k, isometry q a b x y hu (k+1)]

def carry (m a b x : Int) := affine a b x / m

/-- Split the full output over the parent. There is no unit assumption. -/
theorem split_output (m a b x i : Int) :
    affine a b (x + m*i) =
      affine a b x % m + m * (carry m a b x + a*i) := by
  have he := Int.emod_add_mul_ediv (affine a b x) m
  unfold carry
  unfold affine at *
  grind

theorem carry_lift (m a b x i : Int) (hm : m ≠ 0) :
    carry m a b (x + m*i) = carry m a b x + a*i := by
  unfold carry
  rw [show affine a b (x + m*i) = affine a b x + m * (a*i) by
        unfold affine; grind, Int.add_mul_ediv_left _ _ hm]

/-- The child residue at any next radix, even when it shares factors with m. -/
theorem child (m q a b x i : Int) (hm : 0 < m) (hq : 0 < q) :
    affine a b (x + m*i) % (m*q) =
      affine a b x % m + m * (affine a (carry m a b x) i % q) := by
  let y := affine a b x % m
  let t := affine a (carry m a b x) i
  have hy₀ : 0 ≤ y := Int.emod_nonneg _ (by omega)
  have hy₁ : y < m := Int.emod_lt_of_pos _ hm
  have ht₀ := Int.emod_nonneg t (show q ≠ 0 by omega)
  have ht₁ := Int.emod_lt_of_pos t hq
  have hlo : 0 ≤ y + m * (t % q) := Int.add_nonneg hy₀ (Int.mul_nonneg (by omega) ht₀)
  have hhi : y + m * (t % q) < m*q := by
    have le := Int.mul_le_mul_of_nonneg_left (show t % q + 1 ≤ q by omega)
      (show 0 ≤ m by omega)
    rw [Int.mul_add, Int.mul_one] at le
    omega
  have he : affine a b (x + m*i) = (y + m * (t % q)) + (m*q) * (t / q) := by
    rw [split_output]
    have ht := Int.emod_add_mul_ediv t q
    have ht' : t = carry m a b x + a*i := Int.add_comm _ _
    change y + m * (carry m a b x + a*i) = _
    grind
  rw [he, Int.add_mul_emod_self_left, Int.emod_eq_of_lt hlo hhi]

theorem digit_permutation (m q a b x y : Int) (hm : m ≠ 0)
    (hq : 0 < q) (hu : isUnit q a) :
    ∃ i : Int, 0 ≤ i ∧ i < q ∧ carry m a b (x + m*i) % q = y % q ∧
      ∀ j : Int, 0 ≤ j → j < q → carry m a b (x + m*j) % q = y % q → j = i := by
  simp only [carry_lift m a b x _ hm, Int.add_comm (carry m a b x)]
  exact orbit q a (carry m a b x) y hq hu

theorem carry_compose (m a b c d x : Int) (hm : m ≠ 0) :
    carry m (c*a) (c*b+d) x =
      carry m c d (affine a b x % m) + c * carry m a b x := by
  rw [← carry_lift m c d (affine a b x % m) (carry m a b x) hm]
  unfold carry
  rw [Int.emod_add_mul_ediv, compose]

theorem thirteen_layers :
    [centred 3 13, centred 5 13, centred 7 13, centred 11 13] = [1,-2,-1,2] ∧
    [centred 9 13, centred 25 13, centred 49 13, centred 121 13] = [4,-12,13,13] ∧
    centred 2 13 = 1 := by decide

theorem thirteen_stable (m : Int) (hm : 26 ≤ m) : centred m 13 = 13 :=
  (centred_unique m 13 13 (by omega) rfl (by omega) (by omega)).symm

theorem thirteen_isometry (q b x y : Int) (k : Nat)
    (hq : q = 3 ∨ q = 5 ∨ q = 7 ∨ q = 11) :
    q^k ∣ affine 13 b x - affine 13 b y ↔ q^k ∣ x-y := by
  apply isometry
  unfold isUnit
  rcases hq with rfl | rfl | rfl | rfl <;> decide

#print axioms centred_residue
#print axioms centred_bounds
#print axioms centred_unique
#print axioms centred_refine
#print axioms centred_add
#print axioms centred_mul
#print axioms power_unit
#print axioms composite_unit
#print axioms compose
#print axioms bezout
#print axioms inverse_coefficients
#print axioms affine_inverse
#print axioms preserve
#print axioms reflect_iff
#print axioms residue_iff
#print axioms rotation_period
#print axioms orbit
#print axioms isometry
#print axioms exact_shell
#print axioms split_output
#print axioms carry_lift
#print axioms child
#print axioms digit_permutation
#print axioms carry_compose
#print axioms thirteen_layers
#print axioms thirteen_stable
#print axioms thirteen_isometry

end Primorial.Spiral
