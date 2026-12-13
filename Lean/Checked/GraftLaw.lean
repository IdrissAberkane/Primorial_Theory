import Std

/-! CH07. Reusing an entire tree along a single exit.
    visits M D b q r n x counts n+1 tested hosts starting at x.
    The host condition is the unpruned cylinder q ∣ x-r. -/
namespace Primorial.GraftLaw

def defect (M D b x : Int) := (M-D)*x+b

def visits (M D b q r : Int) : Nat → Int → Prop
  | 0, x => q ∣ x-r
  | n+1, x => q ∣ x-r ∧ ∃ y : Int, D*y=M*x+b ∧ visits M D b q r n y

theorem transport {M D b x y : Int} (h : D*y=M*x+b) :
    D*defect M D b y = M*defect M D b x := by
  unfold defect
  grind

theorem iterated {M D b : Int} (x : Nat → Int)
    (h : ∀ i, D*x (i+1)=M*x i+b) (n : Nat) :
    D^n*defect M D b (x n) = M^n*defect M D b (x 0) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Int.pow_succ, Int.mul_assoc, transport (h n), Int.mul_left_comm, ih,
        Int.pow_succ', Int.mul_assoc]

theorem cancel_two {z : Int} (a : Nat) (h : (3:Int)^a ∣ 2*z) :
    (3:Int)^a ∣ z := by
  induction a generalizing z with
  | zero => simp
  | succ a ih =>
    rw [Int.pow_succ'] at h ⊢
    have hz : (3:Int) ∣ z := by
      have := Int.dvd_trans (Int.dvd_mul_right _ _) h
      omega
    obtain ⟨t, rfl⟩ := hz
    rw [Int.mul_left_comm] at h
    exact Int.mul_dvd_mul_left 3 (ih (Int.dvd_of_mul_dvd_mul_left (by decide : (3:Int) ≠ 0) h))

theorem cancel_power {z : Int} (a e : Nat) (h : (3:Int)^a ∣ 2^e*z) :
    (3:Int)^a ∣ z := by
  induction e with
  | zero => simpa using h
  | succ e ih =>
    rw [Int.pow_succ', Int.mul_assoc] at h
    exact ih (cancel_two _ h)

theorem shift_condition {M D b x y Q : Int} (h : D*y=M*x+b) (hd : D ≠ 0)
    (hc : ∀ z : Int, Q*D ∣ M*z → Q*D ∣ z) :
    Q ∣ defect M D b y ↔ Q*D ∣ defect M D b x := by
  rw [Int.mul_comm Q D]
  constructor
  · intro hy
    rw [Int.mul_comm D Q]
    apply hc
    rw [← transport h, Int.mul_comm Q D]
    exact Int.mul_dvd_mul_left D hy
  · intro hx
    apply Int.dvd_of_mul_dvd_mul_left hd
    rw [transport h]
    exact Int.dvd_mul_of_dvd_right hx

theorem two_hosts {M D b q r x : Int} :
    visits M D b q r 1 x ↔ q ∣ x-r ∧ q*D ∣ defect M D b x := by
  simp only [visits]
  constructor
  · rintro ⟨h, y, he, hy⟩
    refine ⟨h, ?_⟩
    have eq : defect M D b x = D*((y-r)-(x-r)) := by unfold defect; grind
    rw [eq, Int.mul_comm q D]
    exact Int.mul_dvd_mul_left D (Int.dvd_sub hy h)
  · rintro ⟨h, t, ht⟩
    unfold defect at ht
    refine ⟨h, x+q*t, ?_, ?_⟩
    · grind
    · rw [show x+q*t-r=x-r+q*t by grind]
      exact Int.dvd_add h (Int.dvd_mul_right _ _)

theorem exact_reuse {M D b q r x : Int} (hd : D ≠ 0)
    (hc : ∀ (i : Nat) (z : Int), q*D^i ∣ M*z → q*D^i ∣ z) (n : Nat) :
    visits M D b q r (n+1) x ↔ q ∣ x-r ∧ q*D^(n+1) ∣ defect M D b x := by
  induction n generalizing x with
  | zero => simpa only [Nat.zero_add, Int.pow_one] using (two_hosts (M:=M) (D:=D) (b:=b) (q:=q) (r:=r) (x:=x))
  | succ n ih =>
    have cancel : ∀ z : Int, q*D^(n+1)*D ∣ M*z → q*D^(n+1)*D ∣ z := by
      simpa only [Int.pow_succ D (n+1), ← Int.mul_assoc] using hc (n+1+1)
    rw [visits, Int.pow_succ D (n+1), ← Int.mul_assoc]
    constructor
    · rintro ⟨h, y, he, hy⟩
      exact ⟨h, (shift_condition he hd cancel).mp ((ih (x:=y)).mp hy).2⟩
    · rintro ⟨h, hx⟩
      have h1 : q*D ∣ defect M D b x := by
        apply Int.dvd_trans _ hx
        refine ⟨D^(n+1), ?_⟩
        grind
      obtain ⟨_, y, he, hy⟩ := (two_hosts (r:=r)).mpr ⟨h, h1⟩
      exact ⟨h, y, he, (ih (x:=y)).mpr ⟨hy, (shift_condition he hd cancel).mpr hx⟩⟩

theorem acv_reuse (e j K n : Nat) (b r x : Int) :
    visits (2^e) (3^j) b (3^K) r (n+1) x ↔
    3^K ∣ x-r ∧ 3^(K+j*(n+1)) ∣ defect (2^e) (3^j) b x := by
  rw [Int.pow_add, Int.pow_mul]
  apply exact_reuse (Int.pow_ne_zero (by decide : (3:Int) ≠ 0))
  intro i z
  rw [← Int.pow_mul, ← Int.pow_add]
  exact cancel_power _ e

theorem all_powers_zero {z : Int} (h : ∀ n : Nat, (3:Int)^n ∣ z) : z=0 := by
  by_cases hn : z=0
  · exact hn
  have d := Int.natAbs_dvd_natAbs.mpr (h z.natAbs)
  rw [Int.natAbs_pow] at d
  exact False.elim <| (Nat.not_le_of_lt (Nat.lt_pow_self (n:=z.natAbs) (by decide : 1 < (3:Int).natAbs)))
    (Nat.le_of_dvd (Int.natAbs_pos.mpr hn) d)

theorem infinite_reuse (e j K : Nat) (hj : 0 < j) (b r x : Int) :
    (∀ n, visits (2^e) (3^j) b (3^K) r n x) ↔
    3^K ∣ x-r ∧ 3^j*x=2^e*x+b := by
  constructor
  · intro h
    refine ⟨h 0, ?_⟩
    have hz : defect (2^e) (3^j) b x = 0 := by
      apply all_powers_zero
      intro n
      have d := ((acv_reuse e j K n b r x).mp (h (n+1))).2
      apply Int.dvd_trans _ d
      have le : n ≤ K+j*(n+1) := by
        have := Nat.le_mul_of_pos_left (n+1) hj
        omega
      obtain ⟨i, hi⟩ := Nat.exists_eq_add_of_le le
      rw [hi, Int.pow_add]
      exact Int.dvd_mul_right _ _
    unfold defect at hz
    grind
  · rintro ⟨h, he⟩ n
    induction n with
    | zero => exact h
    | succ n ih => exact ⟨h, x, he, ih⟩

theorem periodic_at_depth (x t : Int) (K : Nat) :
    (x+t) % (3^K) = x % (3^K) ↔ (3:Int)^K ∣ t := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, Int.dvd_iff_emod_eq_zero]
  rw [show x+t-x=t by omega]

theorem joint_period {t : Int}
    (h : ∀ K : Nat, ∃ x : Int, (x+t) % (3^K) = x % (3^K)) : t=0 := by
  apply all_powers_zero
  intro K
  obtain ⟨x, hx⟩ := h K
  exact (periodic_at_depth x t K).mp hx

theorem v_exit (e K : Nat) (b r x : Int) :
    (∀ n, visits (2^e) 1 b (3^K) r n x) ↔
    3^K ∣ x-r ∧ 3^K ∣ (2^e-1)*x+b := by
  constructor
  · intro h
    simpa [defect] using (two_hosts.mp (h 1))
  · rintro ⟨h, hd⟩ n
    cases n with
    | zero => exact h
    | succ n =>
      apply (acv_reuse e 0 K n b r x).mpr
      simpa [defect] using And.intro h hd

theorem opening_exit (x : Int) :
    defect 32 3 9 x = 29*x+9 := by unfold defect; grind

end Primorial.GraftLaw
#print axioms Primorial.GraftLaw.transport
#print axioms Primorial.GraftLaw.iterated
#print axioms Primorial.GraftLaw.cancel_two
#print axioms Primorial.GraftLaw.cancel_power
#print axioms Primorial.GraftLaw.shift_condition
#print axioms Primorial.GraftLaw.two_hosts
#print axioms Primorial.GraftLaw.exact_reuse
#print axioms Primorial.GraftLaw.acv_reuse
#print axioms Primorial.GraftLaw.all_powers_zero
#print axioms Primorial.GraftLaw.infinite_reuse
#print axioms Primorial.GraftLaw.periodic_at_depth
#print axioms Primorial.GraftLaw.joint_period
#print axioms Primorial.GraftLaw.v_exit
#print axioms Primorial.GraftLaw.opening_exit
