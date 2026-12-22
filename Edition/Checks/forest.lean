import Std

/-! Arithmetic checks for the Mersenne Forest.
The geometric sums and finite examples are explicit. The bounds take the
local densities and edge capacities as inputs. They do not prove primitive
divisor existence, an independence law, or nonexistence of odd solutions. -/
namespace Primorial.Edition.Forest

/-- The m terms of the geometric sum. For a prime p, R p (e+1) is σ(p^e). -/
def R (b : Int) : Nat → Int
  | 0 => 0
  | n+1 => b * R b n + 1

theorem geometric (b : Int) (m : Nat) :
    (b-1) * R b m = b^m-1 := by
  induction m with
  | zero => simp [R]
  | succ m ih =>
    rw [R, Int.pow_succ]
    have := congrArg (fun z : Int => b*z) ih
    grind

theorem splitSum (b : Int) (m n : Nat) :
    R b (m+n) = R b m + b^m * R b n := by
  induction m with
  | zero => simp [R]
  | succ m ih =>
    rw [Nat.succ_add, R, ih, R, Int.pow_succ]
    grind

theorem splitIndex (b : Int) (d k : Nat) :
    R b (d*k) = R b d * R (b^d) k := by
  induction k with
  | zero => simp [R]
  | succ k ih =>
    rw [Nat.mul_succ, Nat.add_comm, splitSum, ih, R]
    grind

/-- A factor at index d is inherited by every multiple of d, at this base. -/
theorem transfer (b q : Int) (d m : Nat) (hd : d ∣ m) (hq : q ∣ R b d) :
    q ∣ R b m := by
  obtain ⟨k, rfl⟩ := hd
  rw [splitIndex]
  exact Int.dvd_mul_of_dvd_left hq

/-- If b is 1 modulo q the sum is congruent to its length. -/
theorem unitResidue (b q : Int) (m : Nat) (h : q ∣ b-1) :
    q ∣ R b m ↔ q ∣ (m : Int) := by
  have diff : q ∣ R b m - (m : Int) := by
    induction m with
    | zero => simp [R]
    | succ m ih =>
      have step : R b (m+1) - (↑(m+1) : Int) =
          (b-1) * R b m + (R b m - (m : Int)) := by
        rw [R]
        grind
      rw [step]
      exact Int.dvd_add (Int.dvd_mul_of_dvd_left h) ih
  constructor
  · intro hq
    have h' := Int.dvd_sub hq diff
    rwa [show R b m - (R b m - ↑m) = ↑m by omega] at h'
  · intro hm
    simpa using Int.dvd_add diff hm

/-- A supplied inverse of b−1 modulo q lets us cancel that factor. -/
theorem invertibleDifference (b q u v : Int) (m : Nat)
    (inverse : (b-1)*u = 1+q*v) :
    q ∣ R b m ↔ q ∣ b^m-1 := by
  rw [← geometric]
  constructor
  · exact Int.dvd_mul_of_dvd_right
  · intro h
    have step : R b m = (b-1)*R b m*u - q*(v*R b m) := by
      have := congrArg (fun z : Int => z * R b m) inverse
      grind
    exact step ▸ Int.dvd_sub (Int.dvd_mul_of_dvd_left h) (Int.dvd_mul_right q (v*R b m))

/-- Each pair records the number of assigned edges and the available
valuation at one receiver. Repeated edges use separate units. -/
theorem capacity (bins : List (Nat × Nat))
    (localBound : ∀ t ∈ bins, t.1 ≤ t.2) :
    (bins.map Prod.fst).sum ≤ (bins.map Prod.snd).sum := by
  induction bins with
  | nil => simp
  | cons t ts ih =>
    have ht := localBound t (by simp)
    have hs := ih (fun s h => localBound s (by simp [h]))
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add ht hs

/-- On a product space the volume shrinks exponentially in the number of
tested coordinates. The sum of the marginal deficits grows at least linearly. -/
theorem densityBounds (ds : List Rat)
    (localBound : ∀ x ∈ ds, 0 ≤ x ∧ x ≤ 1/2) :
    0 ≤ ds.prod ∧ ds.prod ≤ (1/2 : Rat)^ds.length ∧
      (ds.length : Rat)/2 ≤ (ds.map (fun x => 1-x)).sum := by
  induction ds with
  | nil => decide +kernel
  | cons x xs ih =>
    obtain ⟨lo, hi⟩ := localBound x (by simp)
    obtain ⟨pos, bound, cost⟩ := ih (fun t h => localBound t (by simp [h]))
    simp only [List.prod_cons, List.length_cons, Rat.pow_succ, List.map_cons, List.sum_cons]
    refine ⟨Rat.mul_nonneg lo pos, ?_, ?_⟩
    · rw [Rat.mul_comm x]
      exact Rat.le_trans (Rat.mul_le_mul_of_nonneg_right bound lo)
        (Rat.mul_le_mul_of_nonneg_left hi (Rat.le_trans pos bound))
    · grind

theorem hostExamples :
    (2:Int)^6-1 = 63 ∧ ¬ (27:Int) ∣ 2^6-1 ∧ (27:Int) ∣ 2^18-1 ∧
    (∀ m : Fin 18, 0 < m.val → ¬ (27:Int) ∣ 2^m.val-1) := by
  decide +kernel

/-- Both donors have order three at the common receiver.
The extra order-nine receiver belongs to the first donor. -/
theorem orderExamples :
    (13:Int) ∣ 3^3-1 ∧ (13:Int) ∣ 29^3-1 ∧ (757:Int) ∣ 3^9-1 ∧
    (∀ m : Fin 3, 0 < m.val → ¬ (13:Int) ∣ 3^m.val-1 ∧ ¬ (13:Int) ∣ 29^m.val-1) ∧
    (∀ m : Fin 9, 0 < m.val → ¬ (757:Int) ∣ 3^m.val-1) := by
  decide +kernel

theorem sharedReceiver :
    R 3 9 = 13*757 ∧ R 29 3 = 13*67 ∧
    (13:Int)^2 ∣ R 3 9 * R 29 3 ∧ ¬ (13:Int)^3 ∣ R 3 9 * R 29 3 := by
  decide +kernel

/-- The two losses at a coordinate can be paid from its exponent.
The extremal case e = 2 gives equality. -/
theorem exponentCost (e : Nat) : (e * (e+1))^2 ≤ 6^e := by
  induction e with
  | zero => decide
  | succ e ih =>
    by_cases small : e < 2
    · have h : e = 0 ∨ e = 1 := by omega
      rcases h with rfl | rfl <;> decide
    have step : (e+1)*(e+2) ≤ e*(e+1)*2 := by
      calc
        _ ≤ (e+1)*(e*2) := Nat.mul_le_mul_left _ (by omega)
        _ = _ := by rw [← Nat.mul_assoc, Nat.mul_comm (e+1) e]
    apply Nat.le_trans (Nat.pow_le_pow_left step 2)
    rw [Nat.mul_pow, Nat.pow_succ 6]
    exact Nat.mul_le_mul ih (by decide)

theorem exponentProduct (es : List Nat) :
    ((es.map (fun e => e*(e+1))).prod)^2 ≤ 6^es.sum := by
  induction es with
  | nil => decide
  | cons e es ih =>
    rw [List.map_cons, List.prod_cons, List.sum_cons, Nat.mul_pow, Nat.pow_add]
    exact Nat.mul_le_mul (exponentCost e) ih

/-- For a finite reference with H passing points out of V, the input
is the column estimate after multiplying and clearing denominators.
The conclusion bounds the square of the passing fraction times N². -/
theorem projectedVolume (es : List Nat) (H V N : Nat)
    (estimate : H*N ≤ V * (es.map (fun e => e*(e+1))).prod) :
    H^2*N^2 ≤ V^2*6^es.sum := by
  have square := Nat.pow_le_pow_left estimate 2
  rw [Nat.mul_pow, Nat.mul_pow V] at square
  exact Nat.le_trans square (Nat.mul_le_mul_left _ (exponentProduct es))

/-- In the projected test, h is the pivotal lift depth and a the target.
The two hypotheses supply the geometric mass and the conditional lift
probability, written with denominators cleared. -/
theorem pivotCancellation (q mass lift : Rat) (h a : Nat) (depth : h ≤ a)
    (geometricMass : mass * q^h = q-1)
    (unitFraction : (q-1)*q^(a-h)*lift = 1) :
    mass*lift*q^a = 1 := by
  have split (j : Nat) : q^h * q^j = q^(h+j) := by
    induction j with
    | zero => simp
    | succ j ih =>
      rw [Rat.pow_succ q j, ← Rat.mul_assoc, ih, Nat.add_succ, Rat.pow_succ]
  calc
    _ = (mass*q^h)*q^(a-h)*lift := by
      rw [Rat.mul_assoc mass (q^h), split, Nat.add_sub_of_le depth]
      grind
    _ = 1 := by rw [geometricMass, unitFraction]

/-- Sum the bounds after averaging over all the other depths. The local
contribution of each pivot is at most one in units of q^(−a). -/
theorem pivotBound (q : Rat) (a : Nat) (terms : List Rat)
    (localBound : ∀ t ∈ terms, t * q^a ≤ 1) :
    terms.sum * q^a ≤ (terms.length : Rat) := by
  induction terms with
  | nil => simp
  | cons t ts ih =>
    have ht := localBound t (by simp)
    have hs := ih (fun s h => localBound s (by simp [h]))
    rw [List.sum_cons, List.length_cons]
    grind

/-! Finite steps in the two families with unbounded excess volume. -/

/-- The prescribed exponents satisfy the Euler parity restrictions.
The second identity counts the three roots at the receiver 13. -/
theorem exceptionalExponents (l b w : Nat) (hb : b = 6*l + 2) (hw : w % 4 = 2) :
    (3^b * w - 1) % 4 = 1 ∧ Nat.gcd (b+1) 12 = 3 := by
  have residue (j : Nat) : 3^j * w % 4 = 2 := by
    induction j with
    | zero => simpa
    | succ j ih =>
      rw [Nat.pow_succ, Nat.mul_right_comm, Nat.mul_mod, ih]
  refine ⟨?_, ?_⟩
  · have := residue b
    omega
  · rw [Nat.gcd_comm, Nat.gcd_rec]
    have r : (b+1)%12 = 3 ∨ (b+1)%12 = 9 := by omega
    rcases r with r | r <;> rw [r] <;> decide

/-- Convert the two local masses to the excess over the reference 1/N.
The hypotheses supply the local counts, not a multiperfect number. -/
theorem singularVolume (b j e : Nat) (hb : b = 2*j) (p r : Rat)
    (three : p * (2 * 3^(b/2)) = 1) (thirteen : r * (6 * 13^e) = 1) :
    3^b * 13^e * p * r = 3^j / 12 := by
  have split (t : Nat) : (3:Rat)^(j+t) = 3^j * 3^t := by
    induction t with
    | zero => simp
    | succ t ih =>
      rw [Nat.add_succ, Rat.pow_succ, ih, Rat.pow_succ (3:Rat) t, Rat.mul_assoc]
  rw [show b/2 = j by omega] at three
  rw [show b = j+j by omega, split]
  have h := Rat.div_mul_cancel (a := (3 : Rat)^j) (b := 12) (by decide)
  calc
    _ = (3^j/12) * (p * (2 * 3^j)) * (r * (6 * 13^e)) := by grind
    _ = _ := by rw [three, thirteen, Rat.mul_one, Rat.mul_one]

private theorem squareUnit (u d : Int) (hu : ¬ 3 ∣ u) (h : 3 ∣ u*d*d) :
    3 ∣ d := by
  have hd := Int.emod_eq_zero_of_dvd h
  rw [Int.mul_emod, Int.mul_emod u] at hd
  have r : u % 3 = 1 ∨ u % 3 = 2 := by omega
  have s : d % 3 = 0 ∨ d % 3 = 1 ∨ d % 3 = 2 := by omega
  rcases s with s | s | s
  · exact Int.dvd_of_emod_eq_zero s
  all_goals rcases r with r | r <;> rw [r, s] at hd <;> contradiction

/-- A stationary expansion with unit quadratic coefficient gives exactly
one residue class at half precision. Apply after clearing unit denominators. -/
theorem criticalBall (j : Nat) (u d L : Int) (hu : ¬ 3 ∣ u)
    (flat : (3:Int)^(2*j) ∣ L) :
    (3:Int)^(2*j) ∣ L*d + 3*(u*d*d) ↔ (3:Int)^j ∣ d := by
  rw [Int.dvd_add_right (Int.dvd_mul_of_dvd_left flat)]
  clear flat L
  induction j generalizing d with
  | zero => simp
  | succ j ih =>
    rw [show 2*(j+1) = 2*j+2 by omega, Int.pow_add, Int.pow_succ (3:Int) j]
    have eq (z : Int) : (3:Int)^(2*j)*3^2 ∣ 3*(u*(z*3)*(z*3)) ↔
        (3:Int)^j*3 ∣ z*3 := by
      rw [show 3*(u*(z*3)*(z*3)) = 3*(u*z*z)*3^2 by grind,
          Int.mul_dvd_mul_iff_right (by decide), Int.mul_dvd_mul_iff_right (by decide), ih]
    constructor
    · intro h
      have hh : 3 ∣ u*d*d := by
        have h9 := Int.dvd_trans (Int.dvd_mul_left ((3:Int)^(2*j)) (3^2)) h
        rw [show (3:Int)^2 = 3*3 by decide, Int.mul_dvd_mul_iff_left (by decide)] at h9
        exact h9
      obtain ⟨z, hz⟩ := squareUnit u d hu hh
      rw [Int.mul_comm] at hz
      rw [hz] at h ⊢
      exact (eq z).mp h
    · intro h
      obtain ⟨z, hz⟩ := Int.dvd_trans (Int.dvd_mul_left ((3:Int)^j) 3) h
      rw [Int.mul_comm] at hz
      rw [hz] at h ⊢
      exact (eq z).mpr h

/-- Bernoulli's lower bound for keeping all the remaining depths at one. -/
theorem keepOtherDepths (x : Rat) (hx : 0 ≤ x) (hi : x ≤ 1) (t : Nat) :
    1 - (t : Rat)*x ≤ (1-x)^t := by
  induction t with
  | zero => simp <;> grind
  | succ t ih =>
    rw [Rat.pow_succ]
    have h := Rat.mul_le_mul_of_nonneg_right ih (show 0 ≤ 1-x by grind)
    have h' := Rat.mul_nonneg (Rat.natCast_nonneg (a := t)) (Rat.mul_nonneg hx hx)
    grind

/-- Select any of t disjoint choices for the uniquely deepest entry.
Each of the remaining entries contributes its depth-one mass. -/
theorem deepPivot (q mass lift : Rat) (h a t : Nat) (depth : h ≤ a)
    (geometricMass : mass * q^h = q-1)
    (unitFraction : (q-1)*q^(a-h)*lift = 1) :
    ((t : Rat) * (1-1/q)^(t-1) * (mass*lift)) * q^a =
      (t : Rat) * (1-1/q)^(t-1) := by
  rw [Rat.mul_assoc, pivotCancellation q mass lift h a depth geometricMass unitFraction,
      Rat.mul_one]

/-- When q is large enough, the aggregate from these disjoint choices
is at least t/2 times the single-pivot scale. -/
theorem manyPivots (q : Rat) (a t : Nat) (p : Rat)
    (hq : 1 ≤ q) (large : 2 * (↑(t-1) : Rat) ≤ q)
    (mass : (t : Rat) * (1-1/q)^(t-1) ≤ p*q^a) :
    (t : Rat) / 2 ≤ p*q^a := by
  have pq : 0 < q := by grind
  have inv := Rat.div_mul_cancel (a := 1) (b := q) (by grind)
  have lo : (0 : Rat) ≤ 1 / q := Rat.le_of_mul_le_mul_right (by grind) pq
  have hi : (1 / q : Rat) ≤ 1 := Rat.le_of_mul_le_mul_right (by grind) pq
  have x := keepOtherDepths _ lo hi (t-1)
  have y := Rat.mul_le_mul_of_nonneg_right large lo
  have z := Rat.mul_le_mul_of_nonneg_left (show 1 ≤ 2 * (1-1/q)^(t-1) by grind)
    (Rat.natCast_nonneg (a := t))
  apply Rat.le_of_mul_le_mul_right _ (show (0:Rat) < 2 by decide)
  rw [Rat.div_mul_cancel (by decide)]
  grind

/-- Actual order layers and the lifted threes in the two-row example. -/
theorem allocatedFactors :
    R 5 3 = 31 ∧ R (5^3) 3 = 19*829 ∧
    R 7 3 = 3*19 ∧ R (7^3) 3 = 3*37*1063 ∧
    (19:Int)^2 ∣ R 5 9 * R 7 9 ∧ ¬ (19:Int)^3 ∣ R 5 9 * R 7 9 ∧
    (3:Int)^2 ∣ R 7 9 ∧ ¬ (3:Int)^3 ∣ R 7 9 := by
  decide +kernel

theorem distinctOrders :
    (19:Int) ∣ 5^9-1 ∧ (19:Int) ∣ 7^3-1 ∧
    (∀ m : Fin 9, 0 < m.val → ¬ (19:Int) ∣ 5^m.val-1) ∧
    (∀ m : Fin 3, 0 < m.val → ¬ (19:Int) ∣ 7^m.val-1) := by
  decide +kernel

/-- Linear step of (13j), with separate exports and overhead.
This argument applies to scaled rational weights as well. -/
theorem allocationBalance (outgoing incoming inside exported overhead size budget : Rat)
    (row : outgoing + inside + exported = size + overhead)
    (col : size ≤ incoming + inside)
    (cap : overhead ≤ budget) (external : 0 ≤ exported) :
    outgoing ≤ incoming + budget := by
  grind

/-- The selected divisor, its original core and its three CRT marks. -/
theorem divisorTrajectory :
    (3*7*127 : Nat) = 2667 ∧ Nat.gcd 2667 45 = 3 ∧
    2667 % 8 = 3 ∧ 2667 % 7 = 0 ∧ 2667 % 31 = 1 ∧ 2667 % 127 = 0 ∧
    (45*7*31*127 : Nat) ∣ 2^420-1 := by
  decide +kernel

/-- Extending by a prime congruent to one keeps every old residue. -/
theorem frozenMark (D W j : Nat) :
    (D * (1+j*W)) % W = D % W := by
  rw [Nat.mul_add, Nat.mul_one, ← Nat.mul_assoc, Nat.add_mul_mod_self_right]

/-- Every passed coordinate creates two subsets, every failure only one. -/
theorem nestedBinSize (D U L : Nat) (bounded : U ≤ L) :
    (D * 2^U) * 2^(L-U) = D * 2^L := by
  rw [Nat.mul_assoc, ← Nat.pow_add, Nat.add_sub_of_le bounded]

/-- Two rows crossing the cut for three, including the shortened factor. -/
theorem threeCutRows :
    R 5 3 = 31 ∧ R 17 3 = 307 ∧ R 4913 3 = 19 * 1270657 ∧
    R 17 9 = R 17 3 * R 4913 3 ∧
    31 % 3 = 1 ∧ 307 % 3 = 1 ∧ 19 % 3 = 1 ∧ 1270657 % 3 = 1 := by
  decide

/-- Clearing denominators in (38) given the export and capacity bounds. -/
theorem cutCapacity (l inside outside allowance paid : Int)
    (low : (l-1)*inside ≤ l*paid)
    (high : l*paid ≤ l*(outside+allowance)) :
    (2*l-1)*inside ≤ l*(inside+outside+allowance) := by
  simp only [Int.sub_mul, Int.one_mul, Int.mul_add, Int.mul_assoc] at *
  omega

/-- The gap above 7/32 in the two-bit example, after clearing denominators. -/
theorem twoPassGap (n d : Int) :
    0 ≤ 4 * (d*d + 3*n*n + (d-n)*(d-n)) - 7*d*d := by
  have sq : 0 ≤ (4*n-d)*(4*n-d) := by
    by_cases h : 0 ≤ 4*n-d
    · exact Int.mul_nonneg h h
    · have h' : 0 ≤ -(4*n-d) := by omega
      have hx := Int.mul_nonneg h' h'
      rw [Int.neg_mul, Int.mul_neg, Int.neg_neg] at hx
      exact hx
  grind

#print axioms threeCutRows
#print axioms cutCapacity
#print axioms twoPassGap

#print axioms divisorTrajectory
#print axioms frozenMark
#print axioms nestedBinSize
#print axioms allocatedFactors
#print axioms distinctOrders
#print axioms allocationBalance
#print axioms exceptionalExponents
#print axioms criticalBall
#print axioms singularVolume
#print axioms keepOtherDepths
#print axioms deepPivot
#print axioms manyPivots
#print axioms exponentCost
#print axioms exponentProduct
#print axioms projectedVolume
#print axioms pivotCancellation
#print axioms pivotBound
#print axioms transfer
#print axioms unitResidue
#print axioms invertibleDifference
#print axioms capacity
#print axioms densityBounds
#print axioms hostExamples
#print axioms orderExamples
#print axioms sharedReceiver
/-- The selected columns separate 21 at multiplicity three from 28 at two. -/
theorem adapterExamples :
    (R 3 2 * R 7 2 - 3*21) % 31 = 0 ∧
    (R 3 2 * R 7 2 - 3*21) % 127 ≠ 0 ∧
    R 2 3 * R 7 2 - 2*28 = 0 := by decide

/-- After CRT, a nonnegative discrepancy smaller than the modulus must vanish. -/
theorem stopAtProduct (q d : Nat) (passes : q ∣ d) (small : d < q) :
    d = 0 := by
  by_cases h : d = 0
  · exact h
  · exact False.elim (Nat.not_le.mpr small (Nat.le_of_dvd (Nat.pos_of_ne_zero h) passes))

#print axioms adapterExamples
#print axioms stopAtProduct
end Primorial.Edition.Forest
