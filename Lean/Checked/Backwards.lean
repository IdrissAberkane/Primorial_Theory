import Std

/-! CH07. Inverse branches. Cleared finite-precision arithmetic, the ACV
inverse law and an exact period identity on signed mass differences. -/

namespace Primorial.Backwards

/-- Two lifts through the same inverse word at precision Q. -/
theorem match_cell {Q M D d x y a b : Int}
    (unit : Q.natAbs.Coprime M.natAbs)
    (hx : Q ∣ M*a - (D*x+d)) (hy : Q ∣ M*b - (D*y+d)) :
    Q ∣ a-b ↔ Q ∣ D*(x-y) := by
  have hh : Q ∣ M*(a-b)-D*(x-y) := by
    rw [show M*(a-b)-D*(x-y) = (M*a-(D*x+d))-(M*b-(D*y+d)) by grind]
    exact Int.dvd_sub hx hy
  constructor
  · intro h
    have hm : Q ∣ M*(a-b) := Int.dvd_mul_of_dvd_right h
    have hv := Int.dvd_sub hm hh
    rwa [show M*(a-b)-(M*(a-b)-D*(x-y)) = D*(x-y) by grind] at hv
  · intro h
    have hv := Int.dvd_add hh h
    rw [show M*(a-b)-D*(x-y)+D*(x-y) = M*(a-b) by grind] at hv
    have ha := Int.natAbs_dvd_natAbs.mpr hv
    rw [Int.natAbs_mul] at ha
    exact Int.natAbs_dvd_natAbs.mp (unit.dvd_of_dvd_mul_left ha)

/-- Clearing a second inverse letter multiplies denominators. -/
theorem two_letters {Q M N D E d c a u v : Int}
    (h : Q ∣ M*u-(D*a+d)) (k : Q ∣ N*v-(E*u+c)) :
    Q ∣ (M*N)*v-(E*D*a + (E*d+M*c)) := by
  rw [show (M*N)*v-(E*D*a + (E*d+M*c)) =
        E*(M*u-(D*a+d))+M*(N*v-(E*u+c)) by grind]
  exact Int.dvd_add (Int.dvd_mul_of_dvd_right h) (Int.dvd_mul_of_dvd_right k)

theorem erase {Q D x y : Int} (h : Q ∣ D) : Q ∣ D*(x-y) :=
  Int.dvd_mul_of_dvd_left h

theorem unit_pair {Q D x y : Int} (h : (x-y).natAbs.Coprime Q.natAbs) :
    Q ∣ D*(x-y) ↔ Q ∣ D := by
  constructor
  · intro k
    have hv := Int.natAbs_dvd_natAbs.mpr k
    rw [Int.natAbs_mul] at hv
    exact Int.natAbs_dvd_natAbs.mp (h.symm.dvd_of_dvd_mul_right hv)
  · exact erase

/-- A list of branch weights and monomial evaluations at one frequency. -/
def eval : List (Int × Int) → Int
  | [] => 0
  | (a,v)::xs => a*v + eval xs

def appendOne : List (Int × Int) → Int → Int
  | [], _ => 0
  | (a,v)::xs, w => (a*v)*w + appendOne xs w

def moment (xs : List (Int × Int)) : Nat → Int
  | 0 => 1
  | n+1 => appendOne xs (moment xs n)

theorem linear_eval (xs : List (Int × Int)) (w : Int) :
    appendOne xs w = eval xs * w := by
  induction xs with
  | nil => simp [appendOne,eval]
  | cons p xs ih =>
    obtain ⟨a,v⟩ := p
    rw [appendOne,eval,ih,Int.add_mul]

theorem iid_moment (xs : List (Int × Int)) (n : Nat) :
    moment xs n = (eval xs)^n := by
  induction n with
  | zero => simp [moment]
  | succ n ih => rw [moment,linear_eval,ih,Int.pow_succ,Int.mul_comm]

/-- At scale 12, 3 times inverse distance contributes 1 on A and C, 3 on V.
    The integer multiplicities of these branches are 2,1,1. -/
theorem acv_distance (n : Nat) :
    moment [(2,1),(1,1),(1,3)] n * 2^n = 12^n := by
  rw [iid_moment, ← Int.mul_pow]
  rfl

/-- The inverse ACV labels at the first trit. -/
theorem first_trit (u a c v : Int) (ha : 3 ∣ 2*a-3*u)
    (hc : 3 ∣ 4*c-(3*u+1)) (hv : 3 ∣ 4*v-(u+1)) :
    a % 3 = 0 ∧ c % 3 = 1 ∧ v % 3 = (u+1) % 3 := by omega

theorem acv_equilibrium (a c b W : Int)
    (ha : 4*a = 2*W+b) (hc : 4*c = W+a) (hb : 4*b = c) :
    21*a = 11*W ∧ 21*c = 8*W ∧ 21*b = 2*W := by omega

theorem equilibrium_witness :
    4*11 = 2*21+2 ∧ 4*8 = 21+11 ∧ 4*2 = 8 ∧ 11+8+2 = 21 := by decide

/-- Rows can encode any finite signed table. No support condition is needed
    for the algebraic lifting step. -/
abbrev Row := Nat → Int
def sub (x y : Row) : Row := fun i => x i - y i
def scale (h : Int) (x : Row) : Row := fun i => h*x i
def zero : Row := fun _ => 0
def iter (B : Row → Row) : Nat → Row → Row
  | 0, x => x
  | n+1, x => B (iter B n x)

def orbit (V : Row → Row) (q : Nat) : Nat → Row → Row
  | 0, _ => zero
  | n+1, x => fun i => iter V (q*n) x i + orbit V q n x i

theorem iter_add (B : Row → Row) (m n : Nat) (x : Row) :
    iter B (m+n) x = iter B m (iter B n x) := by
  induction m with
  | zero => simp [iter]
  | succ m ih => rw [Nat.succ_add, iter, ih, iter]

theorem iter_comm (B : Row → Row) (m : Nat) (x : Row) :
    iter B m (B x) = B (iter B m x) := by
  induction m with
  | zero => rfl
  | succ m ih => rw [iter, ih, iter]

theorem iter_sub (B : Row → Row) (lin : ∀ a b, B (sub a b) = sub (B a) (B b))
    (n : Nat) (x y : Row) :
    iter B n (sub x y) = sub (iter B n x) (iter B n y) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [iter,ih,lin,iter,iter]

theorem iter_scale (B : Row → Row) (h : Int) (lin : ∀ a, B (scale h a) = scale h (B a))
    (n : Nat) (x : Row) : iter B n (scale h x) = scale h (iter B n x) := by
  induction n with
  | zero => rfl
  | succ n ih => rw [iter,ih,lin,iter]

theorem telescope (B : Row → Row) (lin : ∀ a b, B (sub a b) = sub (B a) (B b))
    (q p : Nat) (x : Row) :
    orbit B q p (sub (iter B q x) x) = sub (iter B (q*p) x) x := by
  induction p with
  | zero => funext i; simp [orbit,zero,sub,iter]
  | succ n ih =>
    funext i
    rw [orbit, ih, iter_sub B lin, Nat.mul_succ, iter_add]
    simp only [sub]
    omega

theorem on_kernel (B V : Row → Row) (K : Row → Prop)
    (agree : ∀ a, K a → B a = V a) (stay : ∀ a, K a → K (V a))
    (x : Row) (h : K x) (n : Nat) : iter B n x = iter V n x := by
  induction n generalizing x with
  | zero => rfl
  | succ n ih =>
    rw [iter, ← iter_comm B, agree x h, ih (V x) (stay x h), iter_comm, iter]

theorem orbit_kernel (B V : Row → Row) (K : Row → Prop)
    (agree : ∀ a, K a → B a = V a) (stay : ∀ a, K a → K (V a))
    (x : Row) (h : K x) (q p : Nat) : orbit B q p x = orbit V q p x := by
  induction p with
  | zero => rfl
  | succ n ih =>
    simp only [orbit, on_kernel B V K agree stay x h, ih]

/-- If the lower projection of B^q x is the projection of x, their
    difference lies in K. The q-step neutral orbit sums precisely that fibre. -/
theorem lift_period (B V : Row → Row) (K : Row → Prop) (q p : Nat)
    (lin : ∀ a b, B (sub a b) = sub (B a) (B b))
    (agree : ∀ a, K a → B a = V a) (stay : ∀ a, K a → K (V a))
    (cancel : ∀ a, K a → orbit V q p a = zero)
    (x : Row) (lower : K (sub (iter B q x) x)) :
    iter B (q*p) x = x := by
  have h := telescope B lin q p x
  rw [orbit_kernel B V K agree stay _ lower, cancel _ lower] at h
  funext i
  have hj := congrFun h i
  simp only [zero, sub] at hj
  omega

/-- Clearing denominators, a stationary candidate is B^Q δ − δ.
    Apply the period identity to the zero-total row Bδ − hδ. -/
theorem stationary_candidate (B : Row → Row) (h : Int) (Q : Nat)
    (lin : ∀ a b, B (sub a b) = sub (B a) (B b))
    (hom : ∀ a, B (scale h a) = scale h (B a))
    (x : Row) (cycle : iter B Q (sub (B x) (scale h x)) = sub (B x) (scale h x)) :
    B (sub (iter B Q x) x) = scale h (sub (iter B Q x) x) := by
  rw [iter_sub B lin, iter_comm, iter_scale B h hom] at cycle
  rw [lin]
  funext i
  have hi := congrFun cycle i
  simp only [scale, sub, Int.mul_sub] at *
  omega

theorem candidate_independent (B : Row → Row) (Q : Nat)
    (lin : ∀ a b, B (sub a b) = sub (B a) (B b))
    (x y : Row) (cycle : iter B Q (sub x y) = sub x y) :
    sub (iter B Q x) x = sub (iter B Q y) y := by
  rw [iter_sub B lin] at cycle
  funext i
  have h := congrFun cycle i
  simp only [sub] at *
  omega

theorem repeat_cycle (B : Row → Row) (Q n : Nat) (x : Row)
    (cycle : iter B Q x = x) : iter B (n+Q) x = iter B n x := by
  rw [iter_add,cycle]

/-- A projective family on p^r states. Rows of zero total mass are
    represented by the predicate Z, the projection kernel by K. -/
theorem period_tower (p : Nat) (B V pi : Nat → Row → Row)
    (Z K : Nat → Row → Prop)
    (base : ∀ a, Z 0 a → B 0 a = a)
    (lin : ∀ r a b, B (r+1) (sub a b) = sub (B (r+1) a) (B (r+1) b))
    (project : ∀ r a, pi r (B (r+1) a) = B r (pi r a))
    (preserve : ∀ r a, Z (r+1) a → Z r (pi r a))
    (defect : ∀ r a b, pi r a = pi r b → K r (sub a b))
    (agree : ∀ r a, K r a → B (r+1) a = V r a)
    (stay : ∀ r a, K r a → K r (V r a))
    (cancel : ∀ r a, K r a → orbit (V r) (p^r) p a = zero)
    (r : Nat) (x : Row) (hx : Z r x) :
    iter (B r) (p^r) x = x := by
  induction r generalizing x with
  | zero => exact base x hx
  | succ r ih =>
    have compat (n : Nat) : pi r (iter (B (r+1)) n x) = iter (B r) n (pi r x) := by
      induction n with
      | zero => rfl
      | succ n h => rw [iter, project, h, iter]
    rw [Nat.pow_succ]
    apply lift_period _ (V r) (K r) _ _ (lin r) (agree r) (stay r) (cancel r)
    exact defect r _ _ ((compat (p^r)).trans (ih _ (preserve r x hx)))

/-- Actual inverse transfer B=4P at modulus 9. -/
def nine (m : List Nat) (i : Nat) : Nat :=
  ((List.range 9).map fun x => m[x]! *
   ((if (6*x)%9 == i then 2 else 0) +
    (if (7*(3*x+1))%9 == i then 1 else 0) +
    (if (7*(x+1))%9 == i then 1 else 0))).sum

def numerators : List Nat :=
  [23285,9632,4316,5240,6392,2408,17246,17264,1598]

set_option maxHeartbeats 800000 in
theorem stationary_nine :
    numerators.sum = 87381 ∧
    (List.range 9).map (nine numerators) = numerators.map (fun x => 4*x) := by
  decide

end Primorial.Backwards

#print axioms Primorial.Backwards.match_cell
#print axioms Primorial.Backwards.two_letters
#print axioms Primorial.Backwards.erase
#print axioms Primorial.Backwards.unit_pair
#print axioms Primorial.Backwards.linear_eval
#print axioms Primorial.Backwards.iid_moment
#print axioms Primorial.Backwards.acv_distance
#print axioms Primorial.Backwards.first_trit
#print axioms Primorial.Backwards.acv_equilibrium
#print axioms Primorial.Backwards.equilibrium_witness
#print axioms Primorial.Backwards.iter_add
#print axioms Primorial.Backwards.iter_comm
#print axioms Primorial.Backwards.iter_sub
#print axioms Primorial.Backwards.iter_scale
#print axioms Primorial.Backwards.telescope
#print axioms Primorial.Backwards.on_kernel
#print axioms Primorial.Backwards.orbit_kernel
#print axioms Primorial.Backwards.lift_period
#print axioms Primorial.Backwards.stationary_candidate
#print axioms Primorial.Backwards.candidate_independent
#print axioms Primorial.Backwards.repeat_cycle
#print axioms Primorial.Backwards.period_tower
#print axioms Primorial.Backwards.stationary_nine
