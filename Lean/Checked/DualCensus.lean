import Std

/-! CH08. A single V, the two Pascal sections and the length sum.
Words are chronological. For the arithmetic comparison use u = (x+1)/2.
For counting, indices k,v in gaps correspond to k+1 X actions ending in X.
All mass identities clear denominators before using natural arithmetic. -/

namespace Primorial.DualCensus

def A (u : Int) := 2*u/3
def C (u : Int) := (4*u-1)/3
def V (u : Int) := 4*u-1
def Ok (u : Int) := u%3 ≠ 2

theorem divergence (u : Int) : Ok u ∧ Ok (V u) ↔ u%3 = 1 := by
  unfold Ok V
  omega

theorem launch (u : Int) : (V u)%3 = 0 ↔ u%3 = 1 := by
  unfold V
  omega

theorem first_pair {u : Int} (h : u%3 = 1) : A (V u) = 2*C u := by
  unfold A C V
  omega

theorem before (y : Int) : Ok y ∧ Ok (2*y) ↔ y%3 = 0 := by
  unfold Ok
  omega

theorem before_step {y : Int} (h : (2*y)%3 = 0) : y%3 = 0 ∧ A (2*y) = 2*A y := by
  unfold A
  omega

theorem change (y : Int) : Ok (V y) ∧ Ok (2*y) ↔ y%3 = 2 := by
  unfold Ok V
  have t : y%3 = 0 ∨ y%3 = 1 ∨ y%3 = 2 := by omega
  rcases t with h|h|h <;> omega

theorem change_step {y : Int} (h : (2*y)%3 = 1) :
    (V y)%3 = 1 ∧ C (V y) = 2*C (2*y)-1 := by
  unfold C V
  omega

theorem after (z : Int) : Ok (2*z-1) ∧ Ok z ↔ z%3 = 1 := by
  unfold Ok
  omega

theorem after_step {z : Int} (h : z%3 = 1) :
    (2*z-1)%3 = 1 ∧ C (2*z-1) = 2*C z-1 := by
  unfold C
  omega

/-- A legal pure run, including its endpoint. -/
def Run (action : Int → Int) (digit : Int) : Nat → Int → Int → Prop
  | 0, u, z => u = z
  | n+1, u, z => u%3 = digit ∧ Run action digit n (action u) z

theorem lift_A (n : Nat) (y b : Int) (h : Run A 0 n (2*y) b) :
    ∃ a : Int, Run A 0 n y a ∧ b = 2*a := by
  induction n generalizing y with
  | zero => exact ⟨y, rfl, Eq.symm h⟩
  | succ n ih =>
    obtain ⟨d,r⟩ := h
    obtain ⟨e,f⟩ := before_step d
    rw [f] at r
    obtain ⟨a,p,q⟩ := ih _ r
    exact ⟨a, ⟨e,p⟩, q⟩

theorem lift_C (n : Nat) (z b : Int) (h : Run C 1 n z b) :
    Run C 1 n (2*z-1) (2*b-1) := by
  induction n generalizing z with
  | zero => change z = b at h; rw [h]; rfl
  | succ n ih =>
    obtain ⟨d,r⟩ := h
    obtain ⟨e,f⟩ := after_step d
    exact ⟨e, f.symm ▸ ih _ r⟩

/-- V A^(r+1) C^(s+1) implies C A^r V C^(s+1), with the exact output. -/
theorem overlap {r s : Nat} {u a b : Int}
    (h : Run A 0 (r+1) (V u) a) (g : Run C 1 (s+1) a b) :
    u%3 = 1 ∧ ∃ y, Run A 0 r (C u) y ∧ Run C 1 (s+1) (V y) (2*b-1) := by
  obtain ⟨p,h'⟩ := h
  have d := (launch u).mp p
  rw [first_pair d] at h'
  obtain ⟨y,hy,rfl⟩ := lift_A r _ _ h'
  obtain ⟨e,g'⟩ := g
  obtain ⟨f,w⟩ := change_step e
  exact ⟨d,y,hy,⟨f,w.symm ▸ lift_C s _ _ g'⟩⟩

/-- No common prefix gives n pairs at depth n+1.
Each extra arbitrary initial X doubles the number of shorter pairs. -/
def doubles : Nat → Nat
  | 0 => 0
  | n+1 => n + 2*doubles n

theorem pair_count (k : Nat) : doubles k + k + 1 = 2^k := by
  induction k with
  | zero => rfl
  | succ n ih => rw [doubles,Nat.pow_succ]; omega

theorem occupied (k : Nat) :
    doubles (k+1) + (k*2^(k+1) + (k+1) + 1) = (k+1)*2^(k+1) := by
  have h := pair_count (k+1)
  rw [Nat.add_mul, Nat.one_mul]
  omega

def total (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => total f n + f n

theorem factor (f : Nat → Nat) (a n : Nat) :
    total (fun j => a*f j) n = a*total f n := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [total, total, ih, Nat.mul_add]

def row (a b : Nat) : Nat → Nat → Nat
  | 0, 0 => 1
  | 0, _+1 => 0
  | n+1, 0 => a*row a b n 0
  | n+1, j+1 => a*row a b n (j+1) + b*row a b n j

theorem cutoff (a b n j : Nat) (h : n < j) : row a b n j = 0 := by
  induction n generalizing j with
  | zero => cases j with
    | zero => omega
    | succ j => rfl
  | succ n ih =>
    cases j with
    | zero => omega
    | succ j => rw [row,ih _ (by omega),ih _ (by omega)]; simp

theorem partial_row (a b n r : Nat) :
    total (row a b (n+1)) (r+1) =
      a*total (row a b n) (r+1) + b*total (row a b n) r := by
  induction r with
  | zero => simp [total,row]
  | succ r ih =>
    rw [total,ih,row]
    rw [show total (row a b n) (r+1+1) =
      total (row a b n) (r+1) + row a b n (r+1) from rfl]
    rw [show total (row a b n) (r+1) =
      total (row a b n) r + row a b n r from rfl]
    simp only [Nat.mul_add]
    omega

theorem binomial (a b n : Nat) : total (row a b n) (n+1) = (a+b)^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [partial_row, show total (row a b n) (n+1+1) =
      total (row a b n) (n+1) + row a b n (n+1) from rfl,
      cutoff _ _ _ _ (by omega), Nat.add_zero,ih,← Nat.add_mul,Nat.pow_succ,Nat.mul_comm]

def gaps (k v : Nat) := row 1 1 (k+v) v

theorem gap_zero (k : Nat) : gaps k 0 = 1 := by
  unfold gaps
  rw [Nat.add_zero]
  induction k with
  | zero => rfl
  | succ k ih => rw [row, ih, Nat.one_mul]

theorem gap_one (v : Nat) : gaps 0 v = 1 := by
  unfold gaps
  rw [Nat.zero_add]
  induction v with
  | zero => rfl
  | succ v ih =>
    rw [row,cutoff _ _ _ _ (by omega), ih]

theorem pascal (k v : Nat) :
    gaps (k+1) (v+1) = gaps k (v+1) + gaps (k+1) v := by
  unfold gaps
  rw [show k+1+(v+1) = (k+1+v)+1 by omega, row, Nat.one_mul, Nat.one_mul,
      show k+(v+1) = k+1+v by omega]

theorem budgets (k v : Nat) : total (gaps k) (v+1) = gaps (k+1) v := by
  induction v with
  | zero => simp [total,gap_zero]
  | succ v ih => rw [total,ih,pascal,Nat.add_comm]

theorem dual_total (k v : Nat) :
    total (fun c => gaps k v * row 1 1 (k+1) c) (k+2) =
      gaps k v * 2^(k+1) := by
  rw [factor,binomial]

theorem weighted_cell (q t k v : Nat) :
    row q t (k+v) v = gaps k v*q^k*t^v := by
  induction k generalizing v with
  | zero =>
    rw [Nat.zero_add,gap_one,Nat.pow_zero,Nat.one_mul]
    induction v with
    | zero => rfl
    | succ v ih =>
      rw [row,cutoff _ _ _ _ (by omega),ih,Nat.pow_succ]
      simp [Nat.mul_comm]
  | succ k ih =>
    induction v with
    | zero =>
      have h := ih 0
      rw [Nat.add_zero,gap_zero] at h
      rw [Nat.add_zero,row,gap_zero, Nat.pow_zero,Nat.pow_succ, h]
      simp [Nat.mul_comm]
    | succ v hv =>
      rw [show k+1+(v+1) = (k+1+v)+1 by omega, row,hv,show k+1+v = k+(v+1) by omega,ih,
          pascal,Nat.pow_succ,Nat.pow_succ, Nat.add_mul, Nat.add_mul]
      simp only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

theorem rank_mass (q t n : Nat) :
    total (fun v => q * row q t n v) (n+1) = q*(q+t)^n := by
  rw [factor,binomial]

def fac : Nat → Nat
  | 0 => 1
  | n+1 => fac n*(n+1)

theorem fac_succ (n : Nat) : fac (n+1) = fac n * (n+1) := rfl

theorem fac_pos (n : Nat) : 0 < fac n := by
  induction n with
  | zero => decide
  | succ n ih => exact Nat.mul_pos ih (by omega)

theorem gap_factorial (k v : Nat) :
    gaps k v * (fac k * fac v) = fac (k+v) := by
  induction k generalizing v with
  | zero => simp [fac,gap_one]
  | succ k ih =>
    induction v with
    | zero => simp [fac,gap_zero]
    | succ v hv =>
      rw [pascal,Nat.add_mul, show k+1+(v+1)=k+1+v+1 by omega, fac_succ (k+1+v)]
      have left : gaps k (v+1) * (fac (k+1)*fac (v+1)) = fac (k+1+v)*(k+1) := by
        rw [show k+1+v = k+(v+1) by omega, ← ih (v+1),fac_succ k]
        simp only [Nat.mul_assoc,Nat.mul_comm]
      have right : gaps (k+1) v * (fac (k+1)*fac (v+1)) = fac (k+1+v)*(v+1) := by
        rw [← hv,fac_succ v]
        simp only [Nat.mul_assoc,Nat.mul_comm]
      rw [left,right,← Nat.mul_add,show k+1+(v+1) = k+1+v+1 by omega]

theorem slice_ratio (k v : Nat) :
    (v+1)*gaps k (v+1) = (k+v+1)*gaps k v := by
  apply Nat.eq_of_mul_eq_mul_right (Nat.mul_pos (fac_pos k) (fac_pos v))
  rw [Nat.mul_assoc (k+v+1),gap_factorial, Nat.mul_comm (k+v+1), ← fac_succ (k+v),
      show k+v+1=k+(v+1) by omega,← gap_factorial k (v+1),fac_succ v]
  simp only [Nat.mul_assoc,Nat.mul_left_comm,Nat.mul_comm]

theorem increasing (k v : Nat) : gaps k v ≤ gaps k (v+1) := by
  apply Nat.le_of_mul_le_mul_left _ (Nat.succ_pos v)
  rw [slice_ratio]
  exact Nat.mul_le_mul_right _ (by omega)

theorem crossing (k v : Nat) :
    3^(k+1) ≤ gaps k v * 2^(k+1) ↔
    3^(k+1)*(fac k * fac v) ≤ fac (k+v) * 2^(k+1) := by
  rw [← gap_factorial, Nat.mul_right_comm (gaps k v),
      Nat.mul_le_mul_right_iff (Nat.mul_pos (fac_pos k) (fac_pos v))]

theorem forty :
    gaps 39 6 * 2^40 < 3^40 ∧ 3^40 ≤ gaps 39 7 * 2^40 := by
  constructor
  · apply Nat.lt_of_not_ge
    change ¬ (3^(39+1) ≤ gaps 39 6 * 2^(39+1))
    rw [crossing 39 6]
    decide
  · change 3^(39+1) ≤ gaps 39 7 * 2^(39+1)
    rw [crossing 39 7]
    decide

theorem unit_rank (n : Nat) :
    total (fun v => 3 * row 3 1 n v) (n+1) = 3*4^n ∧
    total (fun v => 15 * row 15 1 n v) (n+1) = 15*16^n := by
  rw [rank_mass,rank_mass]
  exact ⟨rfl,rfl⟩

/-- Exact, unpruned k and v, with no trailing waits. -/
def X (u : Int) := if u%3 = 0 then A u else C u

inductive Hit : Nat → Nat → Int → Prop
  | nil (u) : Hit 0 0 u
  | go {k v u} : Ok u → Hit k v (X u) → Hit (k+1) v u
  | wait {k v u} : Hit (k+1) v (V u) → Hit (k+1) (v+1) u

theorem two_cells (u : Int) :
    (Ok u ∧ Ok (V (V (X u)))) ∨ (Ok (V u) ∧ Ok (V (X (V u)))) ∨
    (Ok (V (V u)) ∧ Ok (X (V (V u)))) := by
  have r : u%9 = 0 ∨ u%9 = 1 ∨ u%9 = 2 ∨ u%9 = 3 ∨ u%9 = 4 ∨ u%9 = 5 ∨
      u%9 = 6 ∨ u%9 = 7 ∨ u%9 = 8 := by omega
  unfold Ok X V A C
  rcases r with r|r|r|r|r|r|r|r|r
  · left; rw [ite_eq_left (by omega)]; omega
  · right; left; rw [ite_eq_left (by omega)]; omega
  · right; right; rw [ite_eq_left (by omega)]; omega
  · left; rw [ite_eq_left (by omega)]; omega
  · left; rw [ite_eq_right (by omega)]; omega
  · right; left; rw [ite_eq_right (by omega)]; omega
  · right; right; rw [ite_eq_right (by omega)]; omega
  · left; rw [ite_eq_right (by omega)]; omega
  · right; right; rw [ite_eq_left (by omega)]; omega

theorem two_hit (u : Int) : Hit 2 2 u := by
  rcases two_cells u with ⟨a,b⟩ | ⟨a,b⟩ | ⟨a,b⟩
  · exact .go a (.wait (.wait (.go b (.nil _))))
  · exact .wait (.go a (.wait (.go b (.nil _))))
  · exact .wait (.wait (.go a (.go b (.nil _))))

theorem two_extra (v : Nat) (u : Int) (hv : 2 ≤ v) : Hit 2 v u := by
  induction v generalizing u with
  | zero => omega
  | succ v ih =>
    by_cases h : v=1
    · subst v; exact two_hit u
    · exact .wait (ih _ (by omega))

theorem pure_dichotomy (n : Nat) (u : Int) (h : Hit (n+1) 0 u) :
    Hit (n+1) 1 u ∨
      (Hit (n+1) 0 (2*u) ∧ ∀ b : Int, u = 2*b → Hit (n+1) 2 b) := by
  induction n generalizing u with
  | zero =>
    cases h with
    | go d _ =>
      by_cases e : u%3 = 0
      · right
        constructor
        · exact .go (by unfold Ok; omega) (.nil _)
        · intro b hb
          exact .wait (.wait (.go (by unfold Ok V; omega) (.nil _)))
      · left
        exact .wait (.go (by unfold Ok V; unfold Ok at d; omega) (.nil _))
  | succ n ih =>
    cases h with
    | go d hh =>
      rcases ih _ hh with p|⟨a,b⟩
      · exact .inl (.go d p)
      by_cases e : u%3 = 0
      · right
        constructor
        · apply Hit.go (by unfold Ok; omega)
          have hX : X (2*u) = 2*X u := by
            unfold X A
            rw [ite_eq_left e,ite_eq_left (by omega)]
            omega
          rw [hX]; exact a
        · intro z hz
          apply Hit.go (by unfold Ok; omega)
          apply b
          unfold X A
          rw [ite_eq_left e,ite_eq_left (by omega)]
          omega
      · left
        have d' : u%3 = 1 := by unfold Ok at d; omega
        apply Hit.wait
        apply Hit.go (by unfold Ok V; omega)
        rw [X,ite_eq_left ((launch u).mpr d'),first_pair d']
        rw [X,ite_eq_right e] at a
        exact a

theorem wait_pure (k : Nat) (u : Int) (h : Hit (k+2) 0 (V u)) : Hit (k+2) 2 u := by
  cases h with
  | go d hh =>
    rcases pure_dichotomy k _ hh with p|⟨a,b⟩
    · exact .wait (.go d p)
    by_cases e : (V u)%3 = 0
    · have d' := (launch u).mp e
      apply Hit.go (by unfold Ok; omega)
      apply b
      rw [X, ite_eq_left e,first_pair d',X, ite_eq_right (by omega)]
    · have d' : (V u)%3 = 1 := by unfold Ok at d; omega
      apply Hit.wait
      apply Hit.wait
      apply Hit.go (by unfold Ok V; unfold V at d'; omega)
      rw [X,ite_eq_left ((launch (V u)).mpr d'),first_pair d']
      rw [X,ite_eq_right e] at a
      exact a

theorem pad {k v : Nat} {u : Int} (h : Hit k v u) (hk : k ≥ 2) (hv : v ≥ 1) :
    Hit k (v+1) u := by
  induction h with
  | nil => omega
  | @go k v u d _ ih =>
    by_cases e : k = 1
    · subst k; exact two_extra _ _ (by omega)
    · exact .go d (ih (by omega) hv)
  | @wait k v u p ih =>
    cases v with
    | zero =>
      cases k with
      | zero => omega
      | succ k => exact wait_pure k u p
    | succ v => exact .wait (ih hk (by omega))

theorem pad_zero (k : Nat) (u : Int) (h : Hit (k+2) 0 u) : Hit (k+2) 2 u := by
  induction k generalizing u with
  | zero => exact two_hit u
  | succ k ih =>
    cases h with
    | go d g => exact .go d (ih _ g)

theorem support {k v : Nat} {u : Int} (hk : k ≥ 2) (hv : v ≥ 2) :
    Hit k v u ↔ ∃ j, j ≤ v ∧ Hit k j u := by
  constructor
  · exact fun h => ⟨v,Nat.le_refl v,h⟩
  · rintro ⟨j,hj,h⟩
    induction v with
    | zero => omega
    | succ v ih =>
      by_cases he : j = v+1
      · subst j; exact h
      by_cases two : v = 1
      · subst v
        cases j with
        | zero =>
          obtain ⟨m,hm⟩ : ∃ m, k = m+2 := ⟨k-2, by omega⟩
          subst k; exact pad_zero m _ h
        | succ j =>
          have hz : j = 0 := by omega
          subst j; exact pad h hk (by omega)
      · exact pad (ih (by omega) (by omega)) hk (by omega)

#print axioms divergence
#print axioms launch
#print axioms first_pair
#print axioms before
#print axioms before_step
#print axioms change
#print axioms change_step
#print axioms after
#print axioms after_step
#print axioms lift_A
#print axioms lift_C
#print axioms overlap
#print axioms pair_count
#print axioms occupied
#print axioms factor
#print axioms cutoff
#print axioms partial_row
#print axioms binomial
#print axioms gap_zero
#print axioms gap_one
#print axioms pascal
#print axioms budgets
#print axioms dual_total
#print axioms weighted_cell
#print axioms rank_mass
#print axioms fac_succ
#print axioms fac_pos
#print axioms gap_factorial
#print axioms slice_ratio
#print axioms increasing
#print axioms crossing
#print axioms forty
#print axioms unit_rank
#print axioms two_cells
#print axioms two_hit
#print axioms two_extra
#print axioms pure_dichotomy
#print axioms wait_pure
#print axioms pad
#print axioms pad_zero
#print axioms support

end Primorial.DualCensus
