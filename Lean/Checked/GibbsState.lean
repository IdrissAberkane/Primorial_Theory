import Std

/-! Chapter 11. Cleared finite state balances, covariance algebra and the
    three minimal budget witnesses. The logarithm estimates and open-domain
    calculus are separate mathematical arguments in the manuscript. -/
namespace Primorial.GibbsState

variable {α : Type}

def weighted (xs : List α) (w f : α → Rat) : Rat :=
  (xs.map (fun x => w x * f x)).sum

theorem cons (xs : List α) (x : α) (w f : α → Rat) :
    weighted (x :: xs) w f = w x * f x + weighted xs w f := by
  simp [weighted]

theorem regroup {xs ys : List α} (w f : α → Rat) (h : xs.Perm ys) :
    weighted xs w f = weighted ys w f := by
  induction h with
  | nil => rfl
  | cons x _ ih => rw [cons, cons, ih]
  | swap x y xs => simp only [cons]; grind
  | trans _ _ ih ih' => exact ih.trans ih'

theorem split (xs : List α) (w f : α → Rat) (P : α → Bool) :
    weighted xs w f =
      weighted (xs.filter P) w f + weighted (xs.filter (fun x => !P x)) w f := by
  induction xs with
  | nil => change (0 : Rat) = 0+0; exact (Rat.zero_add 0).symm
  | cons x xs ih =>
    cases h : P x <;> simp only [List.filter_cons, h, Bool.not_false, Bool.not_true,
      Bool.false_eq_true, ite_false, ite_true, cons] <;> grind

theorem centered (xs : List α) (w f g : α → Rat) (a : Rat) :
    weighted xs w (fun x => (f x-a)*g x) =
    weighted xs w (fun x => f x*g x) - a*weighted xs w g := by
  induction xs with
  | nil => change 0 = 0 - a*0; grind
  | cons x xs ih => simp only [cons]; grind

def cov (xs : List α) (w f g : α → Rat) : Rat :=
  weighted xs w (fun x => f x*g x) - weighted xs w f * weighted xs w g

theorem response (xs : List α) (w f g : α → Rat) :
    weighted xs w (fun x => (f x-weighted xs w f)*g x) = cov xs w f g := by
  exact centered xs w f g _

theorem symmetry (xs : List α) (w f g : α → Rat) :
    cov xs w f g = cov xs w g f := by
  unfold cov
  rw [show (fun x => f x*g x) = (fun x => g x*f x) by funext x; exact Rat.mul_comm _ _,
      Rat.mul_comm (weighted xs w f)]

theorem quotient_step (z a b c : Rat) (hz : z ≠ 0) :
    (c*z-a*b)/(z*z) = c/z - (a/z)*(b/z) := by
  have hn : z*z ≠ 0 := by grind
  have h1 := Rat.div_mul_cancel (a := c*z-a*b) hn
  have h2 := Rat.div_mul_cancel (a := a) hz
  have h3 := Rat.div_mul_cancel (a := b) hz
  have h4 := Rat.div_mul_cancel (a := c) hz
  grind

theorem square_response (xs : List α) (w f : α → Rat)
    (u : Rat) (h : weighted xs w (fun _ => 1) = 1) :
    weighted xs w (fun x => (f x-u)^2) =
    cov xs w f f + (weighted xs w f-u)^2 := by
  suffices hh : weighted xs w (fun x => (f x-u)^2) =
      weighted xs w (fun x => f x*f x) - 2*u*weighted xs w f +
        u^2*weighted xs w (fun _ => 1) by
    rw [hh, h, cov]; grind
  clear h
  induction xs with
  | nil => change 0 = 0-2*u*0+u^2*0; grind
  | cons x xs ih => simp only [cons]; grind

theorem gibbs_gap (xs : List α) (p l e : α → Rat) (L : Rat)
    (hp : weighted xs p (fun _ => 1) = 1) :
    weighted xs p (fun x => l x - (-e x - L)) =
    weighted xs p l + weighted xs p e + L := by
  suffices hh : weighted xs p (fun x => l x - (-e x - L)) =
      weighted xs p l + weighted xs p e + L*weighted xs p (fun _ => 1) by
    rw [hh, hp, Rat.mul_one]
  clear hp
  induction xs with
  | nil => change 0 = 0+0+L*0; grind
  | cons x xs ih => simp only [cons]; grind

theorem flat (xs : List α) (p f : α → Rat) (a : Rat)
    (hp : weighted xs p (fun _ => 1) = 1) (hf : ∀ x ∈ xs, f x = a) :
    weighted xs p f = a := by
  suffices he : weighted xs p f = a * weighted xs p (fun _ => 1) by
    rw [he, hp, Rat.mul_one]
  clear hp
  induction xs with
  | nil => change 0 = a*0; grind
  | cons x xs ih =>
    have e := ih (fun y hy => hf y (by simp [hy]))
    rw [cons, cons, hf x (by simp), e]
    grind

theorem rank_box (K B : Nat) :
    (1 ≤ K ∧ 2 ≤ B ∧ 5 ≤ K+B) ↔
    (3 ≤ K ∧ 2 ≤ B) ∨ (2 ≤ K ∧ 3 ≤ B) ∨ (1 ≤ K ∧ 4 ≤ B) := by omega

def V (x : Nat) := 4*x+1
def A (x : Nat) := (2*x-1)/3
def C (x : Nat) := (4*x-1)/3
def Z (x : Nat) := 3*x+1

theorem starting_edges :
    V 1 = 5 ∧ 5%3 = 2 ∧ A 5 = 3 ∧ V 3 = 13 ∧ 13%3 = 1 ∧ C 13 = 17 ∧
    V 5 = 21 ∧ 21%3 = 0 ∧ 3%3 = 0 := by decide

theorem first_witness :
    17%3 = 2 ∧ A 17 = 11 ∧ Z 11 * Z 5 ≠ Z 3 * Z 17 := by decide

theorem second_witness :
    V 21 = 85 ∧ 85%3 = 1 ∧ C 85 = 113 ∧ Z 113 * Z 13 ≠ Z 17 * Z 85 := by decide

theorem third_witness :
    V 85 = 341 ∧ 341%3 = 2 ∧ A 341 = 227 ∧ Z 227 * Z 5 ≠ Z 3 * Z 341 := by decide

theorem eliminate (a b : Rat) (h : a ≠ b) (p s : Rat)
    (ha : p + s*a = 0) (hb : p + s*b = 0) : s = 0 := by grind

end Primorial.GibbsState

#print axioms Primorial.GibbsState.cons
#print axioms Primorial.GibbsState.regroup
#print axioms Primorial.GibbsState.split
#print axioms Primorial.GibbsState.centered
#print axioms Primorial.GibbsState.response
#print axioms Primorial.GibbsState.symmetry
#print axioms Primorial.GibbsState.quotient_step
#print axioms Primorial.GibbsState.square_response
#print axioms Primorial.GibbsState.gibbs_gap
#print axioms Primorial.GibbsState.flat
#print axioms Primorial.GibbsState.rank_box
#print axioms Primorial.GibbsState.starting_edges
#print axioms Primorial.GibbsState.first_witness
#print axioms Primorial.GibbsState.second_witness
#print axioms Primorial.GibbsState.third_witness
#print axioms Primorial.GibbsState.eliminate
