import Std

/-! CH10 (37)–(44). Mass algebra and chronological leaves with maximal trit cost. -/
namespace Primorial.BakerEntropy

-- Four units per single-letter Jacobian. Coordinates are u mod 3.
def evenMass (a : Int) := 6*a
def oddMass (a b c : Int) := a + 4*b + c

theorem row_sums (a b c : Int) :
    evenMass a + oddMass a b c = 7*a + 4*b + c := by
  unfold evenMass oddMass
  omega

theorem balanced (a b c : Int) :
    7*a + 4*b + c = 4*(a+b+c) ↔ a = c := by omega

theorem haar (a : Int) : evenMass a = oddMass a a a := by
  unfold evenMass oddMass
  omega

-- Tilt affects both the data and the reference. Compare densities by cross multiplication.
theorem cancel_tilt (l u p z : Nat) :
    (l*p)*u = l*u*p ∧ (l*p)*(u*z) = (l*u)*(p*z) := by
  constructor <;> simp only [Nat.mul_comm, Nat.mul_left_comm]

-- Integer form of splitting a joint log sum into cell and conditional scores.
def score (f : Nat → Int) (s : List Nat) : Int := (s.map f).sum

theorem split_score (s : List Nat) (f g : Nat → Int) :
    score f s = score g s + score (fun i => f i - g i) s := by
  induction s with
  | nil => simp [score]
  | cons i s ih =>
    unfold score at *
    simp only [List.map_cons, List.sum_cons]
    omega

theorem weighted_bound (s : List Nat) (l t : Nat → Nat) (M : Nat)
    (h : ∀ i ∈ s, l i ≤ M) :
    (s.map (fun i => l i * t i)).sum ≤ M * (s.map t).sum := by
  induction s with
  | nil => simp
  | cons i s ih =>
    simp only [List.map_cons, List.sum_cons, Nat.mul_add]
    exact Nat.add_le_add (Nat.mul_le_mul_right _ (h i (by simp)))
      (ih (fun j hj => h j (by simp [hj])))

inductive Letter where
  | A | C | V
open Letter

def k : Letter → Nat
  | A | C => 1
  | V => 0
def e : Letter → Nat
  | A => 1
  | C | V => 2
def trits (s : List Letter) := (s.map k).sum
def bits (s : List Letter) := (s.map e).sum

theorem budget (s : List Letter) : trits s ≤ bits s := by
  induction s with
  | nil => exact Nat.le_refl 0
  | cons c s ih =>
    unfold trits bits at *
    cases c <;> simp only [List.map_cons, List.sum_cons, k, e] <;> omega

theorem equal_budget (s : List Letter) (h : trits s = bits s) :
    s = List.replicate (bits s) A := by
  induction s with
  | nil => rfl
  | cons c s ih =>
    have hb := budget s
    have hc : k c + trits s = e c + bits s := by simpa [trits,bits] using h
    cases c with
    | A =>
      have hd : trits s = bits s := by simpa [k,e] using hc
      rw [show bits (A::s) = bits s + 1 by simp [bits,e,Nat.add_comm]]
      exact congrArg (List.cons A) (ih hd)
    | C => simp only [k,e] at hc; omega
    | V => simp only [k,e] at hc; omega

-- The first chronological letter is decoded last. Before it, fewer than m bits were read.
theorem full_cost (c : Letter) (s : List Letter) (m : Nat)
    (h : bits s < m) (hk : k c + trits s = m) :
    (c = A ∨ c = C) ∧ s = List.replicate (m-1) A := by
  have hb := budget s
  have hp : c = A ∨ c = C := by
    cases c <;> simp [k] at * <;> omega
  have hc : k c = 1 := by rcases hp with rfl | rfl <;> rfl
  have hs := equal_budget s (by omega)
  rw [show bits s = m - 1 by omega] at hs
  exact ⟨hp,hs⟩

theorem other_stop (c : Letter) (s : List Letter) (m : Nat)
    (h : bits s < m) (hne : ¬ ((c = A ∨ c = C) ∧ s = List.replicate (m-1) A)) :
    k c + trits s < m := by
  have hb := budget s
  have hc : k c ≤ 1 := by cases c <;> decide
  have hn : k c + trits s ≠ m := fun e => hne (full_cost c s m h e)
  omega

theorem cancel_triple (a b c d t : Int) (h : a+b+c = 3*d) :
    t*a + t*b + t*c = 3*t*d := by
  rw [← Int.mul_add, ← Int.mul_add, h]
  grind

theorem overrun (m : Nat) :
    2 * 2^m = 2^(m+1) := by rw [Nat.pow_succ, Nat.mul_comm]

theorem grouped (a c d : Int) :
    2*a + (c+d) - 4*d = 2*(a-d) + (c-d) := by omega

theorem two_packets (m q T : Nat) :
    (3^m*q)*T*2^m = (2^m*q)*T*3^m := by
  simp only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

theorem stronger (m : Nat) : (2:Nat)^(m+1) < 3^(m+1) := by
  induction m with
  | zero => decide
  | succ m ih => rw [Nat.pow_succ 2 (m+1), Nat.pow_succ 3 (m+1)]; omega

theorem extra_cells :
    (4*0-1 : Int) % 9 = 8 ∧ (4*3-1 : Int) % 9 = 2 ∧
    (2*0 : Int) % 9 = 0 ∧ (2*1 : Int) % 9 = 2 := by decide

end Primorial.BakerEntropy
#print axioms Primorial.BakerEntropy.row_sums
#print axioms Primorial.BakerEntropy.balanced
#print axioms Primorial.BakerEntropy.haar
#print axioms Primorial.BakerEntropy.cancel_tilt
#print axioms Primorial.BakerEntropy.split_score
#print axioms Primorial.BakerEntropy.weighted_bound
#print axioms Primorial.BakerEntropy.budget
#print axioms Primorial.BakerEntropy.equal_budget
#print axioms Primorial.BakerEntropy.full_cost
#print axioms Primorial.BakerEntropy.other_stop
#print axioms Primorial.BakerEntropy.cancel_triple
#print axioms Primorial.BakerEntropy.overrun
#print axioms Primorial.BakerEntropy.grouped
#print axioms Primorial.BakerEntropy.two_packets
#print axioms Primorial.BakerEntropy.stronger
#print axioms Primorial.BakerEntropy.extra_cells
