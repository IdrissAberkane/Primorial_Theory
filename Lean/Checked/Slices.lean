import Std

/-!
CH04. Periods of numerical slices of an exponential trace and images of
arithmetic progressions under residue isometries. All parameters are natural.
-/

namespace Primorial.Slices

def cut (m z : Nat) := m / m.gcd z

theorem cut_pos (m z : Nat) (hm : 0 < m) : 0 < cut m z :=
  Nat.div_pos (Nat.le_of_dvd hm (Nat.gcd_dvd_left m z)) (Nat.gcd_pos_of_pos_left z hm)

theorem cut_dvd (m z n : Nat) (hm : 0 < m) : m ∣ z*n ↔ cut m z ∣ n := by
  have hg := Nat.gcd_pos_of_pos_left z hm
  have hc := Nat.coprime_div_gcd_div_gcd hg
  have h : m ∣ z*n ↔ m / m.gcd z ∣ (z / m.gcd z)*n := by
    rw [← Nat.mul_dvd_mul_iff_left (b := m / m.gcd z) hg, ← Nat.mul_assoc,
      Nat.mul_div_cancel' (Nat.gcd_dvd_left m z), Nat.mul_div_cancel' (Nat.gcd_dvd_right m z)]
  rw [h]
  exact ⟨hc.dvd_of_dvd_mul_left, fun hn => Nat.dvd_mul_left_of_dvd hn _⟩

theorem shift (a m n : Nat) : (a+n)%m = a%m ↔ m ∣ n := by
  constructor
  · intro h
    have h₁ := Nat.mod_add_div a m
    have h₂ := Nat.mod_add_div (a+n) m
    rw [h] at h₂
    exact (Nat.dvd_add_iff_right (Nat.dvd_mul_right m (a/m))).mpr ⟨(a+n)/m, by omega⟩
  · rintro ⟨k,rfl⟩
    exact Nat.add_mul_mod_self_left _ _ _

/-- Turn the return criterion at each starting point into the complete collision law. -/
theorem collisions (f : Nat → Nat) (m T : Nat)
    (h : ∀ i n, f (i+n)%m = f i%m ↔ T ∣ n) (i j : Nat) :
    f i%m = f j%m ↔ i%T = j%T := by
  rcases Nat.le_total i j with hij | hji
  · obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le hij
    rw [eq_comm, h, ← shift i, eq_comm]
  · obtain ⟨n,rfl⟩ := Nat.exists_eq_add_of_le hji
    rw [h, shift]

theorem progression (m T j₀ i j : Nat) (hm : 0 < m) :
    (j₀ + T*i)%m = (j₀ + T*j)%m ↔ i%cut m T = j%cut m T := by
  apply collisions (fun n => j₀+T*n) m (cut m T) _ i j
  intro l n
  rw [Nat.mul_add, ← Nat.add_assoc, shift, cut_dvd m T n hm]

/-- At modulus 1 this definition gives order 1, so a constant trace is included. -/
def Period4 (m τ : Nat) : Prop :=
  0 < τ ∧ ∀ n : Nat, m ∣ 4^n-1 ↔ τ ∣ n

theorem trivial_order : Period4 1 1 := ⟨by decide, fun _ => by simp⟩

def Trace (Y : Nat → Nat) (M c u z s : Nat) : Prop :=
  ∀ j, Y j % M = (c + u*z*4^(s*j)) % M

theorem trace_shift (Y : Nat → Nat) (M c u z s τ : Nat)
    (hM : 0 < M) (hu : M.Coprime u) (hf : M.Coprime 4)
    (hy : Trace Y M c u z s) (ho : Period4 (cut M z) τ) (j n : Nat) :
    Y (j+n)%M = Y j%M ↔ cut τ s ∣ n := by
  have hc := hu.mul_right (hf.pow_right (s*j))
  have hd : c + u*z*4^(s*(j+n)) =
      (c + u*z*4^(s*j)) + (u*4^(s*j))*(z*(4^(s*n)-1)) := by
    have hp : 4^(s*n)-1+1 = 4^(s*n) :=
      Nat.sub_add_cancel (Nat.pow_pos (by decide : 0 < 4))
    rw [Nat.mul_add, Nat.pow_add]
    generalize 4^(s*j) = b
    generalize 4^(s*n) = d at *
    generalize d-1 = r at *
    grind
  rw [hy, hy, hd, shift, ← cut_dvd τ s n ho.1, ← ho.2, ← cut_dvd M z _ hM]
  exact ⟨hc.dvd_of_dvd_mul_left, fun hn => Nat.dvd_mul_left_of_dvd hn _⟩

theorem trace_classes (Y : Nat → Nat) (M c u z s τ : Nat)
    (hM : 0 < M) (hu : M.Coprime u) (hf : M.Coprime 4)
    (hy : Trace Y M c u z s) (ho : Period4 (cut M z) τ) (i j : Nat) :
    Y i%M = Y j%M ↔ i%cut τ s = j%cut τ s :=
  collisions Y M _ (trace_shift Y M c u z s τ hM hu hf hy ho) i j

/-- The suffix and legal-launch assumptions enter through the trace formula. -/
theorem acv_slice (Y : Nat → Nat) (M c u x k τ : Nat)
    (hM : 0 < M) (hu : M.Coprime u) (h6 : M.Coprime 6)
    (hy : Trace Y M c u (3*x+1) (3^k)) (ho : Period4 (cut M (3*x+1)) τ) (i j : Nat) :
    Y i%M = Y j%M ↔ i%cut τ (3^k) = j%cut τ (3^k) := by
  have h2 := (Nat.coprime_mul_iff_right.mp (show M.Coprime (2*3) from h6)).1
  exact trace_classes _ _ _ _ _ _ _ hM hu (h2.pow_right 2) hy ho i j

/-- Clearing a fixed invertible denominator leaves all collisions unchanged.
Offsets on both sides allow either sign for the correction. -/
theorem cleared_acv (Y : Nat → Nat) (M B C e t₀ x k τ : Nat)
    (hM : 0 < M) (h6 : M.Coprime 6)
    (hy : ∀ j, (B + 3^(k+1)*Y j)%M =
      (C + (2^e*4^t₀)*(3*x+1)*4^(3^k*j))%M)
    (ho : Period4 (cut M (3*x+1)) τ) (i j : Nat) :
    Y i%M = Y j%M ↔ i%cut τ (3^k) = j%cut τ (3^k) := by
  obtain ⟨h2,h3⟩ := Nat.coprime_mul_iff_right.mp (show M.Coprime (2*3) from h6)
  have h4 : M.Coprime 4 := h2.pow_right 2
  have hd : cut M (3^(k+1)) = M := by
    unfold cut
    rw [show M.gcd (3^(k+1)) = 1 from h3.pow_right _, Nat.div_one]
  have hi := progression M (3^(k+1)) B (Y i) (Y j) hM
  rw [hd] at hi
  exact hi.symm.trans (acv_slice (fun l => B+3^(k+1)*Y l) M C (2^e*4^t₀)
    x k τ hM ((h2.pow_right _).mul_right (h4.pow_right _)) h6 hy ho i j)

/-- For Q = 3^a these are the equality tests at every ternary precision up to a. -/
def Isometry (Y : Nat → Nat) (Q : Nat) : Prop :=
  ∀ q : Nat, q ∣ Q → ∀ i j, Y i%q = Y j%q ↔ i%q = j%q

theorem slice_period (Y : Nat → Nat) (Q T j₀ : Nat) (hQ : 0 < Q)
    (hi : Isometry Y Q) (i j : Nat) :
    Y (j₀+T*i)%Q = Y (j₀+T*j)%Q ↔ i%cut Q T = j%cut Q T := by
  rw [hi Q (Nat.dvd_refl _), progression Q T j₀ i j hQ]

theorem slice_residue (Y : Nat → Nat) (Q T j₀ : Nat) (hi : Isometry Y Q) (n : Nat) :
    Y (j₀+T*n)%Q % (Q.gcd T) = Y j₀ % (Q.gcd T) := by
  rw [Nat.mod_mod_of_dvd _ (Nat.gcd_dvd_left Q T), hi _ (Nat.gcd_dvd_left Q T), shift]
  exact Nat.dvd_mul_right_of_dvd (Nat.gcd_dvd_right Q T) _

/-- An injective self-map of the K slots has no missing slot. -/
theorem finite_onto {K : Nat} (f : Fin K → Fin K) (hi : Function.Injective f) (y : Fin K) :
    ∃ i : Fin K, f i = y := by
  have hn : ((List.finRange K).map f).Nodup := by
    apply List.pairwise_map.mpr
    exact (List.nodup_finRange K).imp (fun h h' => h (hi h'))
  have hy : y ∈ (List.finRange K).map f := by
    apply Decidable.byContradiction
    intro h
    have hh := List.nodup_cons.mpr (And.intro h hn)
    have sub : y :: (List.finRange K).map f ⊆ List.finRange K :=
      fun z _ => List.mem_finRange z
    have ht := hh.length_le_of_subset sub
    simp at ht
    omega
  obtain ⟨i, _, he⟩ := List.mem_map.mp hy
  exact ⟨i, he⟩

theorem quotient_inj (x y g : Nat) (hr : x%g = y%g) (hd : x/g = y/g) : x = y := by
  have he := Nat.mod_add_div x g
  rw [hr, hd, Nat.mod_add_div] at he
  exact he.symm

/-- Every residue in the indicated cylinder occurs exactly once within one period. -/
theorem slice_cylinder (Y : Nat → Nat) (Q T j₀ : Nat) (hQ : 0 < Q)
    (hi : Isometry Y Q) (y : Nat) (hy : y < Q) (hc : y%(Q.gcd T) = Y j₀%(Q.gcd T)) :
    ∃ i : Fin (cut Q T), Y (j₀+T*i.val)%Q = y ∧
      ∀ j : Fin (cut Q T), Y (j₀+T*j.val)%Q = y → j = i := by
  let g := Q.gcd T
  have hg : 0 < g := Nat.gcd_pos_of_pos_left T hQ
  have bound : ∀ z, z < Q → z/g < cut Q T := by
    intro z hz
    rw [Nat.div_lt_iff_lt_mul hg]
    exact lt_of_lt_of_eq hz (Nat.div_mul_cancel (Nat.gcd_dvd_left Q T)).symm
  let v (i : Fin (cut Q T)) := Y (j₀+T*i.val)%Q
  let f (i : Fin (cut Q T)) : Fin (cut Q T) := ⟨v i/g,bound _ (Nat.mod_lt _ hQ)⟩
  have inj : Function.Injective f := by
    intro i j he
    have hv : v i = v j :=
      quotient_inj _ _ g ((slice_residue Y Q T j₀ hi i.val).trans
        (slice_residue Y Q T j₀ hi j.val).symm) (congrArg Fin.val he)
    have eq := (slice_period Y Q T j₀ hQ hi i.val j.val).mp hv
    rw [Nat.mod_eq_of_lt i.isLt, Nat.mod_eq_of_lt j.isLt] at eq
    exact Fin.ext eq
  obtain ⟨i,he⟩ := finite_onto f inj ⟨y/g,bound y hy⟩
  have hiy : v i = y :=
    quotient_inj _ _ g ((slice_residue Y Q T j₀ hi i.val).trans hc.symm) (congrArg Fin.val he)
  refine ⟨i,hiy,?_⟩
  intro j hj
  apply inj
  apply Fin.ext
  exact congrArg (fun z => z/g) (hj.trans hiy.symm)

theorem four_109 : Period4 109 18 := by
  refine ⟨by decide, fun n => ?_⟩
  have cycle : ∀ t : Nat, 4^(18*t)%109 = 1 := by
    intro t
    rw [Nat.pow_mul, Nat.pow_mod, show 4^18%109=1 by decide, Nat.one_pow]
  have red : 4^n%109 = 4^(n%18)%109 := by
    calc
      _ = 4^(n%18+18*(n/18))%109 := by rw [Nat.mod_add_div]
      _ = _ := by rw [Nat.pow_add, Nat.mul_mod, cycle, Nat.mul_one, Nat.mod_mod]
  have small : ∀ i : Fin 18, 4^i.val%109=1 ↔ i.val=0 := by decide
  have h : 4^(n%18)%109=1 ↔ n%18=0 := small ⟨n%18,Nat.mod_lt n (by decide)⟩
  have hp : 1 + (4^n-1) = 4^n := by
    have : 0 < 4^n := Nat.pow_pos (by decide)
    omega
  rw [← shift 1 109, hp, red, show 1%109=1 by decide, h, Nat.dvd_iff_mod_eq_zero]

theorem root_109 (Y : Nat → Nat) (c u k : Nat) (hu : Nat.Coprime 109 u)
    (hy : Trace Y 109 c u 4 (3^k)) (i j : Nat) :
    Y i%109 = Y j%109 ↔ i%cut 18 (3^k) = j%cut 18 (3^k) :=
  acv_slice Y 109 c u 1 k 18 (by decide) hu (by decide) hy four_109 i j

theorem periods_109 :
    cut 18 (3^0) = 18 ∧ cut 18 (3^1) = 6 ∧ cut 18 (3^2) = 2 ∧
    cut 27 18 = 3 ∧ cut 27 6 = 9 ∧ cut 27 2 = 27 := by decide

/-- Here x=145 makes 3*x+1 a multiple of 109, killing the whole oscillating term. -/
theorem constant_109 (Y : Nat → Nat) (c u k : Nat) (hu : Nat.Coprime 109 u)
    (hy : Trace Y 109 c u (3*145+1) (3^k)) (i j : Nat) : Y i%109 = Y j%109 := by
  apply (acv_slice Y 109 c u 145 k 1 (by decide) hu (by decide) hy trivial_order i j).mpr
  simp [cut] <;> omega

end Primorial.Slices

#print axioms Primorial.Slices.cut_pos
#print axioms Primorial.Slices.cut_dvd
#print axioms Primorial.Slices.shift
#print axioms Primorial.Slices.collisions
#print axioms Primorial.Slices.progression
#print axioms Primorial.Slices.trivial_order
#print axioms Primorial.Slices.trace_shift
#print axioms Primorial.Slices.trace_classes
#print axioms Primorial.Slices.acv_slice
#print axioms Primorial.Slices.cleared_acv
#print axioms Primorial.Slices.slice_period
#print axioms Primorial.Slices.slice_residue
#print axioms Primorial.Slices.finite_onto
#print axioms Primorial.Slices.quotient_inj
#print axioms Primorial.Slices.slice_cylinder
#print axioms Primorial.Slices.four_109
#print axioms Primorial.Slices.root_109
#print axioms Primorial.Slices.periods_109
#print axioms Primorial.Slices.constant_109
