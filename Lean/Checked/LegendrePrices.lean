import Std

/-! Chapter 23. Cleared finite components of the fixed-orientation Legendre estimates. -/
namespace Primorial.LegendrePrices

-- CH23.LEM010. L = p² − p. The kernel tail uses p² / (4L) ≤ 3/8.
theorem window_width (p : Nat) (hp : 3 ≤ p) :
    8*(p*p) ≤ 12*(p*p-p) := by
  have := Nat.mul_le_mul_right p hp
  omega

theorem half_grid (a b : Int) (h : a-b=1 ∨ b-a=1) :
    4*a*b+1 = (a+b)*(a+b) := by
  have e : (a-b)*(a-b) = 1 := by
    rcases h with hab | hba
    · rw [hab]; decide
    · rw [show a-b = -1 by omega]; decide
  grind

theorem square_nonnegative (x : Int) : 0 ≤ x*x := by
  by_cases h : 0 ≤ x
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

theorem cross_bound (a b : Int) : 2*a*b ≤ a*a+b*b := by
  have := square_nonnegative (a-b)
  have e : (a-b)*(a-b) = a*a+b*b-2*a*b := by grind
  omega

-- T/D bounds the reciprocal-square sum. R/D includes the diagonal and two tails.
theorem kernel_budget (D T R : Int) (ht : T ≤ 2*D)
    (hr : 64*R ≤ 4*(64*D+2*9*T)) : 4*R ≤ 25*D := by omega

theorem weighted_square (x y : Int) :
    20*(x+y)*(x+y) ≤ 28*(x*x)+70*(y*y) := by
  have := square_nonnegative (2*x-5*y)
  have e : 28*(x*x)+70*(y*y)-20*(x+y)*(x+y) =
      2*((2*x-5*y)*(2*x-5*y)) := by grind
  omega

-- J, X, Y, S are scaled by a common denominator. X and Y are the two energies.
theorem sparse_budget (J X Y S : Int) (hx : 4*X ≤ 25*J) (hy : Y ≤ J)
    (hs : 20*S ≤ 28*X+70*Y) : 4*S ≤ 49*J := by omega

-- CH23.THM011. Each pair is the pair of uncomplemented bits at one prime.
def overlap : List (Bool × Bool) → Int
  | [] => 0
  | (a,b) :: xs => (if a=b then 1 else -1) + overlap xs

def disagreements : List (Bool × Bool) → Nat
  | [] => 0
  | (a,b) :: xs => (if a=b then 0 else 1) + disagreements xs

theorem overlap_identity (xs : List (Bool × Bool)) :
    overlap xs + 2*(disagreements xs : Int) = xs.length := by
  induction xs with
  | nil => rfl
  | cons p xs ih =>
    obtain ⟨a,b⟩ := p
    simp only [overlap, disagreements, List.length_cons]
    split <;> omega

def pairProduct (c : Int) : List (Bool × Bool) → Int
  | [] => 1
  | (a,b) :: xs => (if a=b then 1 else c) * pairProduct c xs

theorem pair_power (c : Int) (xs : List (Bool × Bool)) :
    pairProduct c xs = c^(disagreements xs) := by
  induction xs with
  | nil => simp [pairProduct, disagreements]
  | cons p xs ih =>
    obtain ⟨a,b⟩ := p
    by_cases h : a=b
    · simp [pairProduct, disagreements, h, ih]
    · simp [pairProduct, disagreements, h, ih, Nat.add_comm 1, Int.pow_succ, Int.mul_comm]

theorem increment_square (s d : Int) :
    (s+d)*(s+d) ≤ 2*(s*s)+2*(d*d) := by
  have h := cross_bound s d
  have e : (s+d)*(s+d) = s*s+d*d+2*s*d := by grind
  omega

theorem sixth_gap (j : Nat) (hj : 1 ≤ j) :
    (j+1)^6 ≤ j^6 + 63*j^5 := by
  have h1 := Nat.mul_le_mul_left j hj
  have h2 := Nat.mul_le_mul_left (j*j) hj
  have h3 := Nat.mul_le_mul_left (j*j*j) hj
  have h4 := Nat.mul_le_mul_left (j*j*j*j) hj
  have e : (j+1)^6 = j^6 + 6*j^5 + 15*(j*j*j*j) + 20*(j*j*j) +
      15*(j*j) + 6*j + 1 := by grind
  have e5 : j^5 = j*j*j*j*j := by grind
  simp only [Nat.mul_one] at h1 h2 h3 h4
  omega

-- CH23.COR010. r + s + 2 is the number of questions.
theorem likelihood_difference (u v : Int) (r s : Nat) :
    u^r*v^(s+2) - 2*u^(r+1)*v^(s+1) + u^(r+2)*v^s =
      u^r*v^s*((u-v)*(u-v)) := by
  simp only [Int.pow_succ]
  grind

theorem likelihood_convex (u v : Int) (hu : 0 ≤ u) (hv : 0 ≤ v) (r s : Nat) :
    0 ≤ u^r*v^(s+2) - 2*u^(r+1)*v^(s+1) + u^(r+2)*v^s := by
  rw [likelihood_difference]
  exact Int.mul_nonneg (Int.mul_nonneg (Int.pow_nonneg hu) (Int.pow_nonneg hv))
    (square_nonnegative _)

theorem mixture_convex (rows : List (Nat × Nat)) (r s : Nat) :
    0 ≤ (rows.map (fun (u,v) => (u:Int)^r*(v:Int)^(s+2) -
      2*(u:Int)^(r+1)*(v:Int)^(s+1) + (u:Int)^(r+2)*(v:Int)^s)).sum := by
  induction rows with
  | nil => exact Int.le_refl 0
  | cons p xs ih =>
    obtain ⟨u,v⟩ := p
    rw [List.map_cons, List.sum_cons]
    exact Int.add_nonneg (likelihood_convex u v (by omega) (by omega) r s) ih

theorem rising_tail (f : Nat → Int) (k : Nat)
    (h : ∀ i, i+2 ≤ k → 0 ≤ f i - 2*f (i+1) + f (i+2))
    (a b : Nat) (hab : a ≤ b) (hbk : b+1 ≤ k) (ha : f a < f (a+1)) :
    f a < f (b+1) ∧ f b < f (b+1) := by
  induction b with
  | zero =>
    have : a = 0 := by omega
    subst a
    exact ⟨ha, ha⟩
  | succ b ih =>
    by_cases he : a = b+1
    · subst a; exact ⟨ha,ha⟩
    change f a < f (b+2) ∧ f (b+1) < f (b+2)
    have := h b hbk
    obtain ⟨h₁,h₂⟩ := ih (by omega) (by omega)
    omega

theorem sublevel_interval (f : Nat → Int) (k : Nat)
    (h : ∀ i, i+2 ≤ k → 0 ≤ f i - 2*f (i+1) + f (i+2))
    (a b c : Nat) (hab : a ≤ b) (hbc : b ≤ c) (hck : c ≤ k)
    (t : Int) (ha : f a ≤ t) (hc : f c ≤ t) : f b ≤ t := by
  induction b with
  | zero =>
    have : a = 0 := by omega
    subst a
    exact ha
  | succ b ih =>
    by_cases he : a = b+1
    · subst a; exact ha
    have hb := ih (by omega) (by omega)
    by_cases hr : f (b+1) ≤ t
    · exact hr
    have pos : f b < f (b+1) := by omega
    obtain ⟨d,rfl⟩ : ∃ d, c=d+1 := ⟨c-1, by omega⟩
    by_cases he : d=b
    · subst d
      exact hc
    have hnext : f (b+1) < f (b+2) := by have := h b (by omega); omega
    have := (rising_tail f k h (b+1) d (by omega) hck hnext).1
    omega

end Primorial.LegendrePrices
#print axioms Primorial.LegendrePrices.window_width
#print axioms Primorial.LegendrePrices.half_grid
#print axioms Primorial.LegendrePrices.square_nonnegative
#print axioms Primorial.LegendrePrices.cross_bound
#print axioms Primorial.LegendrePrices.kernel_budget
#print axioms Primorial.LegendrePrices.weighted_square
#print axioms Primorial.LegendrePrices.sparse_budget
#print axioms Primorial.LegendrePrices.overlap_identity
#print axioms Primorial.LegendrePrices.pair_power
#print axioms Primorial.LegendrePrices.increment_square
#print axioms Primorial.LegendrePrices.sixth_gap
#print axioms Primorial.LegendrePrices.likelihood_difference
#print axioms Primorial.LegendrePrices.likelihood_convex
#print axioms Primorial.LegendrePrices.mixture_convex
#print axioms Primorial.LegendrePrices.rising_tail
#print axioms Primorial.LegendrePrices.sublevel_interval
