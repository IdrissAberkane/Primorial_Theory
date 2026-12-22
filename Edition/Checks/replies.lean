import Std

/-! Conditional reply weights in any common integer units. For a nonempty
list of length q and positive sum N, divide both losses by 2qN to get
TV(μ,U) and TV(μ ⊗ U,U ⊗ μ), respectively. -/
namespace Primorial.Edition.Replies

def gap (x y : Nat) := (x-y) + (y-x)

def row (x : Nat) (xs : List Nat) := (xs.map (gap x)).sum

def centered (xs : List Nat) (x : Nat) := gap (xs.length * x) xs.sum

def loss (xs : List Nat) := (xs.map (centered xs)).sum

def swapLoss (xs : List Nat) := (xs.map fun x => row x xs).sum

theorem rowLower (x : Nat) (xs : List Nat) :
    centered xs x ≤ row x xs := by
  unfold centered row
  induction xs with
  | nil => simp [gap]
  | cons y ys ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul]
    unfold gap at *
    omega

theorem rowsLower (xs ys : List Nat) :
    (ys.map (centered xs)).sum ≤ (ys.map fun y => row y xs).sum := by
  induction ys with
  | nil => simp
  | cons y ys ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add (rowLower y xs) ih

theorem rowUpper (q t x : Nat) (ys : List Nat) :
    q * row x ys ≤ ys.length * gap (q*x) t +
      (ys.map fun y => gap (q*y) t).sum := by
  unfold row
  induction ys with
  | nil => simp
  | cons y ys ih =>
    have one : q * gap x y ≤ gap (q*x) t + gap (q*y) t := by
      simp only [gap, Nat.mul_add, Nat.mul_sub]
      omega
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul, Nat.mul_add]
    omega

theorem rowsUpper (xs ys : List Nat) :
    xs.length * (ys.map fun y => row y xs).sum ≤
      xs.length * (ys.map (centered xs)).sum + ys.length * loss xs := by
  induction ys with
  | nil => simp
  | cons y ys ih =>
    have one : xs.length * row y xs ≤ xs.length * centered xs y + loss xs :=
      rowUpper xs.length xs.sum y xs
    simp only [List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul, Nat.mul_add]
    omega

theorem swapBounds (xs : List Nat) (h : 0 < xs.length) :
    loss xs ≤ swapLoss xs ∧ swapLoss xs ≤ 2 * loss xs := by
  refine ⟨rowsLower xs xs, ?_⟩
  apply Nat.le_of_mul_le_mul_left _ h
  rw [Nat.two_mul, Nat.mul_add]
  exact rowsUpper xs xs

-- After putting the two marginal weights a and b on a common scale,
-- the shared diagonal is min a b. The two residuals have disjoint support.
-- D is their common total. Clear the residual denominator in a row or column.
theorem coupling (a b D : Nat) :
    (a-b)*(b-a) = 0 ∧
    D * min a b + (a-b)*D = D*a ∧
    D * min a b + (b-a)*D = D*b := by
  have left : min a b + (a-b) = a := by omega
  have right : min a b + (b-a) = b := by omega
  refine ⟨?_, ?_, ?_⟩
  · rcases Nat.le_total a b with h | h
    · rw [Nat.sub_eq_zero_of_le h, Nat.zero_mul]
    · rw [Nat.sub_eq_zero_of_le h, Nat.mul_zero]
  · rw [Nat.mul_comm (a-b), ← Nat.mul_add, left]
  · rw [Nat.mul_comm (b-a), ← Nat.mul_add, right]

-- Two simultaneous voids, displacement six. The first prime read is 5.
def targets := (List.range 6) ++ (List.range' 36 6)

def firstCounts :=
  (List.range 5).map fun i => (targets.filter fun n => n%5 == i).length

example : firstCounts = [3,3,2,2,2] ∧ loss firstCounts = 12 ∧
    swapLoss firstCounts = 12 := by decide +kernel

example : loss [0,2,1,1,1] = 10 ∧ swapLoss [0,2,1,1,1] = 16 := by decide +kernel

-- Sum both expected bills over the adaptive X tree, without simulating Y.
-- A node with N successful descendants has Q-weight N/12. For prime q
-- multiply the local losses by (N/12)/(2qN)/q, then clear 24 * 210².
-- Start at 5, then index the unread primes by the last X reply modulo
-- their number. Zero-probability branches contribute nothing.
def bills : Nat → List Nat → Nat → List Nat → Nat × Nat
  | 0, _, _, _ => (0,0)
  | depth+1, primes, index, xs =>
    if xs.isEmpty || primes.isEmpty then (0,0) else
    let q := primes[index % primes.length]!
    let part := fun r => xs.filter fun x => x%q == r
    let counts := (List.range q).map fun r => (part r).length
    let children := (List.range q).map fun r =>
      bills depth (primes.erase q) r (part r)
    let factor := (210/q)^2
    (factor * loss counts + (children.map Prod.fst).sum,
     factor * swapLoss counts + (children.map Prod.snd).sum)

set_option maxHeartbeats 800000 in
example : bills 4 [2,3,5,7] 2 targets = (4*105067,4*105067) ∧
    24 * 210^2 = 4*264600 := by decide +kernel

-- Weighted disagreement, in units of 1/210, minimized over successful words.
def distance (x y : Nat) : Nat :=
  ([2,3,5,7].map fun q => if x%q == y%q then 0 else 210/q).sum

def nearest (y : Nat) := (targets.map fun x => distance x y).foldl min 210

def shellCounts :=
  let ds := (List.range 210).map nearest
  [0,30,42,70,72].map fun r => ds.count r

set_option maxHeartbeats 2000000 in
set_option maxRecDepth 20000 in
example : shellCounts = [12,72,36,20,70] := by decide +kernel

end Primorial.Edition.Replies
