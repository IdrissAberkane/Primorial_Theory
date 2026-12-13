import Std

/-! Transport under a change of arithmetic, the nested partition test,
    and frequency orbits at modulus seventeen. -/
namespace Primorial.PhaseChange

variable {X Y : Type}
def diff (g : X → X) (f : X → Int) (x : X) := f (g x) - f x

theorem square (g : X → X) (h : Y → Y) (p : X → Y) (f : Y → Int) (x : X) :
    diff g (f ∘ p) x - diff h f (p x) = f (p (g x)) - f (h (p x)) := by
  simp only [diff, Function.comp_apply]; omega

theorem test [DecidableEq Y] (g : X → X) (h : Y → Y) (p : X → Y) :
    (∀ x f, diff g (f ∘ p) x = diff h f (p x)) ↔ ∀ x, p (g x) = h (p x) := by
  constructor
  · intro eqn x
    have e := eqn x (fun y => if y = p (g x) then 1 else 0)
    by_cases h0 : h (p x) = p (g x)
    · exact h0.symm
    · simp [diff, h0] at e; omega
  · intro h0 x f; simp [diff, h0]

theorem square_loss (n c a : Int) :
    (n*a-c)*(n*a-c) = n*n*(a*a)-2*n*a*c+c*c := by grind

theorem pair_test (a b : Int) :
    (a+b)^2 - a^2 - b^2 = 2*a*b := by grind

theorem first_bit (b d : Bool) (x y : Nat)
    (eqn : b.toNat + 2*x = d.toNat + 2*y) : b = d ∧ x = y := by
  cases b <;> cases d <;> simp_all <;> omega

def code (l : List Bool) : Nat := l.foldr (fun b t => b.toNat + 2*t) 0

theorem decode (a b : List Bool) (len : a.length = b.length)
    (e : code a = code b) : a = b := by
  induction a generalizing b with
  | nil => cases b <;> simp_all
  | cons x xs ih =>
    cases b with
    | nil => simp at len
    | cons y ys =>
      have p := first_bit x y (code xs) (code ys) e
      rw [p.1, ih ys (by simpa using len) p.2]

theorem collision (a b : X → Y) (x y : X)
    (rel : ∀ z w, a z = a w ↔ b z = b w) (h : a x = a y) :
    b x = b y := (rel x y).mp h

theorem mass_pair (m n : Nat) : n*n - m*n = n*(n-m) := by
  rw [Nat.mul_sub, Nat.mul_comm m]

theorem square_cell (n c : Nat) (bound : 2*c ≤ n) :
    2*(c*c) ≤ c*n := by
  rw [← Nat.mul_assoc, Nat.mul_comm c n]
  exact Nat.mul_le_mul_right c bound

theorem majority (n a b : Nat) (ha : n < 2*a) (hb : n < 2*b) : n < a+b := by
  omega

theorem heavy_bound (n m q : Nat) (b : q ≤ m*n) :
    n*(n-m) ≤ n*n - q := by
  rw [Nat.mul_sub, Nat.mul_comm n m]; omega

theorem conflict (f t : X → X) (r : X → X → Prop)
    (rel : ∀ x y, r x y ↔ r (t x) (t y))
    (x y : X) (h : r x y) (k : ¬r (f x) (f y)) :
    f x ≠ t x ∨ f y ≠ t y := by
  by_cases u : f x = t x
  · right; intro v; apply k; rw [u,v]; exact (rel x y).mp h
  · exact Or.inl u

def sgOrbit (i : Nat) : Bool := [1,2,4,8,9,13,15,16].contains (i%17)

theorem double_orbit : ∀ i : Fin 17, sgOrbit (2*i.val) = sgOrbit i.val := by decide
theorem sign_orbit : ∀ i : Fin 17, sgOrbit (17-i.val) = sgOrbit i.val := by decide
theorem triple_switch : ∀ i : Fin 16,
    sgOrbit (3*(i.val+1)) = !sgOrbit (i.val+1) := by decide

theorem acv_switch : ∀ i : Fin 16,
    sgOrbit (12*(i.val+1)) = !sgOrbit (i.val+1) := by decide

theorem three_order : ∀ j : Fin 15, 3^(j.val+1)%17 ≠ 1 := by decide

theorem exchange (u : Int) : (26+64*u) - (25+64*u) = 1 := by omega

end Primorial.PhaseChange

#print axioms Primorial.PhaseChange.square
#print axioms Primorial.PhaseChange.test
#print axioms Primorial.PhaseChange.square_loss
#print axioms Primorial.PhaseChange.pair_test
#print axioms Primorial.PhaseChange.first_bit
#print axioms Primorial.PhaseChange.decode
#print axioms Primorial.PhaseChange.collision
#print axioms Primorial.PhaseChange.mass_pair
#print axioms Primorial.PhaseChange.square_cell
#print axioms Primorial.PhaseChange.majority
#print axioms Primorial.PhaseChange.heavy_bound
#print axioms Primorial.PhaseChange.conflict
#print axioms Primorial.PhaseChange.double_orbit
#print axioms Primorial.PhaseChange.sign_orbit
#print axioms Primorial.PhaseChange.triple_switch
#print axioms Primorial.PhaseChange.acv_switch
#print axioms Primorial.PhaseChange.three_order
#print axioms Primorial.PhaseChange.exchange
