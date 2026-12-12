import Std

/-! CH10. Denominator-cleared counts and the affine and cubic steps
for the signed launch phase laws. -/
namespace Primorial.PhaseOccupancy

/-- Adding at most B new indicators to a cell of height at most A. -/
theorem square_step (a b A B : Nat) (ha : a ≤ A) (hb : b ≤ B) :
    (a+b)^2 ≤ a^2 + (2*A+B)*b := by
  have hh := Nat.mul_le_mul_right b (show 2*a+b ≤ 2*A+B by omega)
  have he : (a+b)^2 = a^2 + (2*a+b)*b := by grind
  rw [he]
  omega

theorem pair_step (a b i : Nat) (ha : a ≤ 2*i) (hb : b ≤ 2) :
    (a+b)^2 ≤ a^2 + 2*(2*i+1)*b := by
  rw [show 2*(2*i+1) = 2*(2*i)+2 by omega]
  exact square_step a b (2*i) 2 ha hb

theorem one_step (a r : Nat) (ha : a ≤ 2*r) :
    (a+1)^2 ≤ a^2 + (4*r+1) := by
  have h := square_step a 1 (2*r) 1 ha (by decide)
  rw [Nat.mul_one] at h
  omega

/-- 4 times the sum of (2i−1) times 3^(r−i), for 1 ≤ i ≤ r. -/
def pairCost : Nat → Nat
 | 0 => 0
 | r+1 => 3*pairCost r + 4*(2*r+1)

theorem second_moment (r : Nat) :
    pairCost r + (4*r+1) + 3 = 4*3^r := by
  induction r with
  | zero => decide
  | succ r ih =>
    rw [pairCost, Nat.pow_succ]
    omega

theorem center_cost (r c : Nat) (hc : c ≤ pairCost r + (4*r+1)) :
    c + 3 ≤ 4*3^r := by
  rw [← second_moment]
  omega

/-- Common affine numerator of a pure inverse occurrence. -/
def K (s B : Int) (j : Nat) (y : Int) : Int :=
  (3*s+1)*B^j + 3^(j+1)*(y-s)

theorem linear_shift (s B : Int) (j : Nat) (y h : Int) :
    K s B j (y+h) = K s B j y + 3^(j+1)*h := by
  unfold K
  grind

theorem poleA (j : Nat) (y : Int) :
    K (-1) 2 j y = 3^(j+1)*(y+1)-2^(j+1) := by
  unfold K
  rw [Int.pow_succ (2 : Int)]
  grind

theorem poleC (j : Nat) (y : Int) :
    K 1 4 j y = 3^(j+1)*(y-1)+4^(j+1) := by
  unfold K
  rw [Int.pow_succ (4 : Int)]
  grind

def lift (n d : Nat) : Nat :=
  d + 3^(n+1)*d^2 + 3^(2*n+1)*d^3

theorem cubic_step (n d : Nat) :
    (1+3^(n+1)*d)^3 = 1+3^(n+2)*lift n d := by
  unfold lift
  rw [Nat.pow_succ 3 (2*n), Nat.two_mul n, Nat.pow_add 3 n n]
  rw [Nat.pow_succ 3 (n+1), Nat.pow_succ 3 n]
  generalize 3^n = x
  grind

def D : Nat → Nat
 | 0 => 1
 | n+1 => lift n (D n)

theorem power_law (n : Nat) : 4^(3^n) = 1+3^(n+1)*D n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [Nat.pow_succ 3 n, Nat.pow_mul, ih, cubic_step, D]

theorem lift_remainder (n d : Nat) :
    lift n d % 3^(n+1) = d % 3^(n+1) := by
  unfold lift
  rw [show 2*n+1 = n+1+n by omega, Nat.pow_add 3 (n+1) n]
  rw [Nat.mul_assoc (3^(n+1)) (3^n), Nat.add_mul_mod_self_left, Nat.add_mul_mod_self_left]

/-- Total occurrences in both streams from levels 1 through n at scale 3^n. -/
def hits : Nat → Nat
 | 0 => 0
 | n+1 => 3*hits n + 2

theorem hit_count (n : Nat) : hits n + 1 = 3^n := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [hits, Nat.pow_succ]
    omega

theorem tail (r n : Nat) : 3^r * (hits n + 1) = 3^(r+n) := by
  rw [hit_count, Nat.pow_add]

theorem split_count (r n : Nat) : hits (r+n) = 3^n*hits r + hits n := by
  have h := hit_count (r+n)
  rw [Nat.pow_add, ← hit_count r, ← hit_count n] at h
  rw [← hit_count n]
  grind

/-- Numerator and denominator of the probability of missing every
independent indicator up to and including layer n. -/
def absent : Nat → Nat
 | 0 => 1
 | n+1 => absent n * (3^(n+1)-1)^2

def trials (n : Nat) : Nat := 3^(n*(n+1))

theorem trial_step (n : Nat) :
    trials (n+1) = trials n * (3^(n+1))^2 := by
  unfold trials
  rw [← Nat.pow_mul, ← Nat.pow_add]
  congr 1
  grind

theorem miss_step (n : Nat) :
    absent (n+1) * trials n * (3^(n+1))^2 =
    absent n * trials (n+1) * (3^(n+1)-1)^2 := by
  rw [absent, trial_step]
  simp only [Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]

theorem miss_first : absent 2 = 256 ∧ trials 2 = 729 := by decide

/-- Sum of absolute count errors against one visit to each residue. -/
def lOne (xs : List Nat) : Nat :=
  (xs.map fun c => (c-1)+(1-c)).sum

theorem lOne_count (xs : List Nat) :
    lOne xs + xs.length = xs.sum + 2*xs.count 0 := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    simp only [lOne, List.map_cons, List.sum_cons, List.length_cons, List.count_cons] at *
    by_cases h : x = 0
    · simp [h]
      omega
    · simp [h]
      omega

theorem empty_tv (xs : List Nat) (h : xs.sum = xs.length) :
    lOne xs = 2*xs.count 0 := by
  have he := lOne_count xs
  omega

theorem tv_scale (xs : List Nat) (h : xs.sum = xs.length) (g : Nat) :
    lOne xs * 3^g ≤ 2 * (xs.length * 3^g) := by
  rw [empty_tv xs h, Nat.mul_assoc]
  have he : xs.count 0 ≤ xs.length := List.count_le_length
  exact Nat.mul_le_mul_left 2 (Nat.mul_le_mul_right _ he)

/-- The iterate of V on a rational pole, keeping the denominator b. -/
def moved (b a : Int) : Nat → Int
 | 0 => a
 | h+1 => 4*moved b a h + b

theorem pole_shift (b a : Int) (h : Nat) :
    3*moved b a h + b = 4^h*(3*a+b) := by
  induction h with
  | zero => simp [moved]
  | succ h ih =>
    rw [moved, Int.pow_succ]
    grind

/-- Cleared covariance row sums after the off-diagonal terms cancel. -/
theorem diagonal_sum (v : Int) (rows : List Int) (h : ∀ s ∈ rows, s = v) :
    rows.sum = (rows.length : Int) * v := by
  induction rows with
  | nil => simp
  | cons s ss ih =>
    have hs := h s (by simp)
    have ht := ih (fun z hz => h z (by simp [hz]))
    rw [List.sum_cons, hs, ht, List.length_cons, Int.natCast_add,
        Int.natCast_one, Int.add_mul, Int.one_mul, Int.add_comm]

end Primorial.PhaseOccupancy

#print axioms Primorial.PhaseOccupancy.square_step
#print axioms Primorial.PhaseOccupancy.pair_step
#print axioms Primorial.PhaseOccupancy.one_step
#print axioms Primorial.PhaseOccupancy.second_moment
#print axioms Primorial.PhaseOccupancy.center_cost
#print axioms Primorial.PhaseOccupancy.linear_shift
#print axioms Primorial.PhaseOccupancy.poleA
#print axioms Primorial.PhaseOccupancy.poleC
#print axioms Primorial.PhaseOccupancy.cubic_step
#print axioms Primorial.PhaseOccupancy.power_law
#print axioms Primorial.PhaseOccupancy.lift_remainder
#print axioms Primorial.PhaseOccupancy.hit_count
#print axioms Primorial.PhaseOccupancy.tail
#print axioms Primorial.PhaseOccupancy.split_count
#print axioms Primorial.PhaseOccupancy.trial_step
#print axioms Primorial.PhaseOccupancy.miss_step
#print axioms Primorial.PhaseOccupancy.miss_first
#print axioms Primorial.PhaseOccupancy.lOne_count
#print axioms Primorial.PhaseOccupancy.empty_tv
#print axioms Primorial.PhaseOccupancy.tv_scale
#print axioms Primorial.PhaseOccupancy.pole_shift
#print axioms Primorial.PhaseOccupancy.diagonal_sum
