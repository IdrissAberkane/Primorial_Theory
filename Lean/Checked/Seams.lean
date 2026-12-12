import Std

/-! CH07. Joining two integer progressions at a shared coordinate.
    A legal graph keeps both strides, even when they have a common divisor.
    All divisions below are exact. -/
namespace Primorial.Seams

structure Line where
  a : Int
  b : Int
  D : Int
  M : Int

def Graph (w : Line) (x y : Int) : Prop :=
  ∃ t : Int, x = w.a+w.D*t ∧ y = w.b+w.M*t

def Meets (w v : Line) (t s : Int) : Prop :=
  w.b + w.M*t = v.a + v.D*s

abbrev g (M E : Int) : Int := (Int.gcd M E : Int)

def attach (w v : Line) (t s : Int) : Line :=
  ⟨w.a+w.D*t, v.b+v.M*s, w.D*(v.D/g w.M v.D), v.M*(w.M/g w.M v.D)⟩

def Proper (w : Line) := w.D ≠ 0 ∧ w.M ≠ 0

def Runs : List Line → Int → Int → Prop
  | [], x, y => x = y
  | w :: ws, x, y => ∃ z, Graph w x z ∧ Runs ws z y

theorem bezout (a b : Int) : ∃ r s : Int, g a b = a*r + b*s := by
  by_cases hb : b = 0
  · subst b
    rw [g, Int.gcd_zero]
    by_cases h : a ≥ 0
    · exact ⟨1,0,by omega⟩
    · exact ⟨-1,0,by omega⟩
  obtain ⟨r,s,hs⟩ := bezout b (a%b)
  have he : g b (a%b) = g a b := by
    unfold g
    rw [Int.gcd_comm b, Int.emod_def, Int.gcd_sub_mul_left_left]
  rw [he, Int.emod_def] at hs
  exact ⟨s,r-a/b*s,by grind⟩
termination_by b.natAbs
decreasing_by
  have := Int.emod_nonneg a hb
  have := Int.emod_lt a hb
  omega

theorem compatible (w v : Line) :
    (∃ t s, Meets w v t s) ↔ g w.M v.D ∣ v.a-w.b := by
  constructor
  · rintro ⟨t,s,h⟩
    obtain ⟨m,hm⟩ := Int.gcd_dvd_left w.M v.D
    obtain ⟨e,he⟩ := Int.gcd_dvd_right w.M v.D
    unfold Meets at h
    exact ⟨m*t-e*s,by unfold g; grind⟩
  · rintro ⟨k,hk⟩
    obtain ⟨r,s,h⟩ := bezout w.M v.D
    rw [h] at hk
    exact ⟨r*k,-s*k,by unfold Meets; grind⟩

theorem kernel {M E : Int} (hM : M ≠ 0) (t s : Int) :
    M*t = E*s ↔ ∃ j : Int, t = E/g M E*j ∧ s = M/g M E*j := by
  have hm : g M E * (M/g M E) = M :=
    Int.mul_ediv_cancel' (Int.gcd_dvd_left M E)
  have he : g M E * (E/g M E) = E :=
    Int.mul_ediv_cancel' (Int.gcd_dvd_right M E)
  constructor
  · intro h
    have hg : g M E ≠ 0 := by
      have := Int.gcd_pos_of_ne_zero_left E hM
      unfold g
      omega
    have red : M/g M E*t = E/g M E*s := by
      apply Int.eq_of_mul_eq_mul_left hg
      rw [← Int.mul_assoc, ← Int.mul_assoc _ _ s, hm, he, h]
    obtain ⟨a,b,hb⟩ := bezout (M/g M E) (E/g M E)
    have h1 : (1:Int) = M/g M E*a+E/g M E*b := by
      rw [← hb]
      unfold g
      rw [Int.gcd_ediv_gcd_ediv_gcd_of_ne_zero_left hM]
      rfl
    exact ⟨a*s+b*t, by grind, by grind⟩
  · rintro ⟨j,rfl,rfl⟩
    grind

theorem offsets {w v : Line} (h : Proper w) {t s : Int} (h₀ : Meets w v t s)
    (u r : Int) :
    Meets w v u r ↔ ∃ j : Int,
      u = t + v.D/g w.M v.D*j ∧ r = s + w.M/g w.M v.D*j := by
  have h₁ := kernel (E := v.D) h.2 (u-t) (r-s)
  unfold Meets at *
  constructor
  · intro hp
    obtain ⟨j,hj,hk⟩ := h₁.mp (by grind)
    exact ⟨j,by omega,by omega⟩
  · rintro ⟨j,hj,hk⟩
    have := h₁.mpr ⟨j,by omega,by omega⟩
    grind

theorem handoff {w v : Line} (hw : Proper w) {t s : Int}
    (h₀ : Meets w v t s) (x z : Int) :
    (∃ y, Graph w x y ∧ Graph v y z) ↔ Graph (attach w v t s) x z := by
  constructor
  · rintro ⟨y,⟨u,hx,hy⟩,⟨r,hy',hz⟩⟩
    obtain ⟨j,hj,hk⟩ := (offsets hw h₀ u r).mp (hy.symm.trans hy')
    exact ⟨j,by simp only [attach]; grind,by simp only [attach]; grind⟩
  · rintro ⟨j,hx,hz⟩
    simp only [attach] at hx hz
    let u := t+v.D/g w.M v.D*j
    let r := s+w.M/g w.M v.D*j
    have hp := (offsets hw h₀ u r).mpr ⟨j,rfl,rfl⟩
    exact ⟨w.b+w.M*u,⟨u,by unfold u; grind,rfl⟩,⟨r,hp,by unfold r; grind⟩⟩

theorem proper_attach {w v : Line} (hw : Proper w) (hv : Proper v) (t s : Int) :
    Proper (attach w v t s) :=
  ⟨Int.mul_ne_zero hw.1 (Int.ediv_gcd_ne_zero_of_ne_zero_right _ hv.1),
   Int.mul_ne_zero hv.2 (Int.ediv_gcd_ne_zero_of_ne_zero_left _ hw.2)⟩

theorem jacobian (w v : Line) (t s : Int) :
    (attach w v t s).D * (w.M*v.M) = (attach w v t s).M * (w.D*v.D) := by
  have hm : g w.M v.D * (w.M/g w.M v.D) = w.M :=
    Int.mul_ediv_cancel' (Int.gcd_dvd_left w.M v.D)
  have he : g w.M v.D * (v.D/g w.M v.D) = v.D :=
    Int.mul_ediv_cancel' (Int.gcd_dvd_right w.M v.D)
  simp only [attach]
  grind

theorem chain (ws : List Line) (h : ∀ w ∈ ws, Proper w) :
    (∀ x z, ¬ Runs ws x z) ∨ ∃ u, Proper u ∧ ∀ x z, Runs ws x z ↔ Graph u x z := by
  induction ws with
  | nil =>
    right
    refine ⟨⟨0,0,1,1⟩,by unfold Proper; decide,?_⟩
    intro x z
    simp [Runs,Graph,eq_comm]
  | cons w ws ih =>
    have hw := h w (by simp)
    rcases ih (fun u hu => h u (by simp [hu])) with he|⟨v,hv,hg⟩
    · left
      rintro x z ⟨y,_,hy⟩
      exact he y z hy
    by_cases hm : g w.M v.D ∣ v.a-w.b
    · obtain ⟨t,s,h₀⟩ := (compatible w v).mpr hm
      right
      refine ⟨attach w v t s, proper_attach hw hv t s, ?_⟩
      intro x z
      simp only [Runs, hg]
      exact handoff hw h₀ x z
    · left
      rintro x z ⟨y,⟨t,_,hy⟩,hr⟩
      obtain ⟨s,hz,_⟩ := (hg y z).mp hr
      exact hm ((compatible w v).mp ⟨t,s,hy.symm.trans hz⟩)

/-- The composite equation alone uses shorter strides if a prefix check is hidden. -/
theorem endpoint_equation {w : Line} (hw : Proper w) (x y : Int) :
    w.M*(x-w.a) = w.D*(y-w.b) ↔
      ∃ j : Int, x = w.a+w.D/g w.M w.D*j ∧ y = w.b+w.M/g w.M w.D*j := by
  rw [kernel hw.2]
  constructor
  · rintro ⟨j,hx,hy⟩
    exact ⟨j,by omega,by omega⟩
  · rintro ⟨j,hx,hy⟩
    exact ⟨j,by omega,by omega⟩

theorem hidden_index {w : Line} (hw : Proper w) (j : Int) :
    Graph w (w.a+w.D/g w.M w.D*j) (w.b+w.M/g w.M w.D*j) ↔ g w.M w.D ∣ j := by
  have hd : g w.M w.D * (w.D/g w.M w.D) = w.D :=
    Int.mul_ediv_cancel' (Int.gcd_dvd_right w.M w.D)
  have hm : g w.M w.D * (w.M/g w.M w.D) = w.M :=
    Int.mul_ediv_cancel' (Int.gcd_dvd_left w.M w.D)
  constructor
  · rintro ⟨k,hx,_⟩
    refine ⟨k, Int.eq_of_mul_eq_mul_left
      (Int.ediv_gcd_ne_zero_of_ne_zero_right w.M hw.1) ?_⟩
    grind
  · rintro ⟨k,rfl⟩
    exact ⟨k,by grind,by grind⟩

theorem pair_index {w v : Line} (hw : Proper w) (t s : Int)
    (hu : Int.gcd w.D w.M = 1) (hv : Int.gcd v.D v.M = 1) :
    Int.gcd (attach w v t s).D (attach w v t s).M = Int.gcd w.D v.M := by
  have hm : (w.M/g w.M v.D) ∣ w.M :=
    ⟨g w.M v.D,by rw [Int.mul_comm,Int.mul_ediv_cancel' (Int.gcd_dvd_left _ _)]⟩
  have he : (v.D/g w.M v.D) ∣ v.D :=
    ⟨g w.M v.D,by rw [Int.mul_comm,Int.mul_ediv_cancel' (Int.gcd_dvd_right _ _)]⟩
  have h1 := Int.gcd_dvd_gcd_of_dvd_right w.D hm
  have h2 := Int.gcd_dvd_gcd_of_dvd_left v.M he
  rw [hu,Nat.dvd_one] at h1
  rw [hv,Nat.dvd_one] at h2
  have h3 : Int.gcd (w.D*(v.D/g w.M v.D)) (w.M/g w.M v.D) = 1 := by
    rw [Int.gcd_mul_right_left_of_gcd_eq_one h1,Int.gcd_comm]
    exact Int.gcd_ediv_gcd_ediv_gcd_of_ne_zero_left hw.2
  simp only [attach]
  rw [Int.gcd_mul_left_right_of_gcd_eq_one h3,Int.gcd_mul_left_left_of_gcd_eq_one h2]

/-- At one prime the old exponents are -low and s-low. Appending a
    letter with stride exponents d,m updates the prefix minimum. -/
theorem prefix_minimum (s low d m : Int) (hp : low ≤ s)
    (hu : min d m = 0) :
    -low + d - min (s-low) d = -min low (s+m-d) ∧
    m + (s-low) - min (s-low) d = s+m-d-min low (s+m-d) := by
  omega

theorem loss (s low : Int) :
    min (-low) (s-low) = min 0 s - low := by omega

theorem return_identity (x z : Int) :
    (∃ y : Int, y = 2*x ∧ 2*z = y) ↔ z = x := by
  constructor
  · rintro ⟨y,h,r⟩
    omega
  · intro h
    exact ⟨2*x,rfl,by omega⟩

theorem blocked (x z : Int) : ¬∃ y : Int, y = 2*x ∧ 2*z = y-1 := by
  rintro ⟨y,h,r⟩
  omega

theorem from_A (x y z : Int) :
    (3*y = 2*x ∧ 6*z = 5*y-4) ↔
      ∃ j : Int, x = 3+9*j ∧ y = 2+6*j ∧ z = 1+5*j := by
  constructor
  · rintro ⟨h,r⟩
    exact ⟨(x-3)/9,by omega,by omega,by omega⟩
  · rintro ⟨j,h,r,t⟩
    omega

theorem hidden_third (x y z : Int) :
    (3*y = 2*x ∧ 4*z = 3*y-2) ↔
      ∃ j : Int, x = 3+6*j ∧ y = 2+4*j ∧ z = 1+3*j := by
  constructor
  · rintro ⟨h,r⟩
    exact ⟨(x-3)/6,by omega,by omega,by omega⟩
  · rintro ⟨j,h,r,t⟩
    omega

theorem false_positive : (2*(2:Int) = 5-1) ∧ ¬∃ y : Int, 3*y = 2*5 ∧ 4*2 = 3*y-2 := by
  refine ⟨by decide, ?_⟩
  rintro ⟨y,h,_⟩
  omega

theorem incompatible_A (x z : Int) : ¬∃ y : Int, 3*y = 2*x ∧ 4*z = 3*y-1 := by
  rintro ⟨y,h,r⟩
  omega

theorem cancel_unit {D G k : Int} (hu : Int.gcd D G = 1) (h : G ∣ D*k) : G ∣ k := by
  obtain ⟨r,s,hs⟩ := bezout D G
  have he : (1 : Int) = D*r+G*s := by rw [← hs, g, hu]; rfl
  obtain ⟨j,hj⟩ := h
  exact ⟨r*j+s*k, by grind⟩

/-- Two individual coprime graphs. Integral evaluation of the rational
    composite forces compatibility but need not certify the given input. -/
theorem terminal_compatible (D M d N E c x z x₀ y₀ γ z₀ : Int)
    (hu : Int.gcd D M = 1) (hv : Int.gcd N E = 1)
    (hw : D*y₀ = M*x₀-d) (hs : E*z₀ = N*γ-c)
    (hf : D*E*z = N*M*x - (N*d+D*c)) :
    g M E ∣ γ-y₀ := by
  have h1 := Int.gcd_dvd_gcd_of_dvd_right D (Int.gcd_dvd_left M E)
  have h2 := Int.gcd_dvd_gcd_of_dvd_right N (Int.gcd_dvd_right M E)
  rw [hu,Nat.dvd_one] at h1
  rw [hv,Nat.dvd_one] at h2
  obtain ⟨m,hm⟩ := Int.gcd_dvd_left M E
  obtain ⟨e,he⟩ := Int.gcd_dvd_right M E
  apply cancel_unit h2
  apply cancel_unit h1
  exact ⟨e*D*(z₀-z)+m*N*(x-x₀),by grind⟩

theorem empty_triple (x : Int) :
    (∃ z : Int, 2*z = 2*(2*x-1)) ∧
    ¬∃ y u z : Int, y = 2*x ∧ 2*u = y-1 ∧ z = 2*u := by
  refine ⟨⟨2*x-1,rfl⟩, ?_⟩
  rintro ⟨y,u,z,hy,hu,_⟩
  exact blocked x u ⟨y,hy,hu⟩

end Primorial.Seams

#print axioms Primorial.Seams.bezout
#print axioms Primorial.Seams.compatible
#print axioms Primorial.Seams.kernel
#print axioms Primorial.Seams.offsets
#print axioms Primorial.Seams.handoff
#print axioms Primorial.Seams.proper_attach
#print axioms Primorial.Seams.jacobian
#print axioms Primorial.Seams.chain
#print axioms Primorial.Seams.endpoint_equation
#print axioms Primorial.Seams.hidden_index
#print axioms Primorial.Seams.pair_index
#print axioms Primorial.Seams.prefix_minimum
#print axioms Primorial.Seams.loss
#print axioms Primorial.Seams.return_identity
#print axioms Primorial.Seams.blocked
#print axioms Primorial.Seams.from_A
#print axioms Primorial.Seams.hidden_third
#print axioms Primorial.Seams.false_positive
#print axioms Primorial.Seams.incompatible_A
#print axioms Primorial.Seams.cancel_unit
#print axioms Primorial.Seams.terminal_compatible
#print axioms Primorial.Seams.empty_triple
