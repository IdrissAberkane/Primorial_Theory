import Std

/-! CH06. Weighted translates of a centred test. An entire constant
    component can be removed on every independently balanced axis. -/
namespace Primorial.Residual
open Lean.Grind
variable {A : Type} [CommRing A]

abbrev Axis (A : Type) := List (Int × A)

def step (f : Int → A) (x : Int) : Axis A → A
  | [] => 0
  | (u,w)::ds => w*f (x+u) + step f x ds

def plain (f : Int → A) (x : Int) : Axis A → A
  | [] => 0
  | (u,_)::ds => f (x+u) + plain f x ds

def balanced (f : Int → A) (ds : Axis A) : Prop := ∀ x, plain f x ds = 0

def lower (c : A) (ds : Axis A) := ds.map fun (u,w) => (u,w-c)

theorem remove (f : Int → A) (x : Int) (ds : Axis A) (c : A) :
    step f x ds = c * plain f x ds + step f x (lower c ds) := by
  induction ds with
  | nil => simp only [step, plain, lower, List.map_nil]; grind
  | cons d ds ih =>
    obtain ⟨u,w⟩ := d
    simp only [step, plain, lower, List.map_cons] at *
    grind

theorem interchange (f : Int → A) (x : Int) (ds es : Axis A) :
    plain (fun y => step f y es) x ds =
    step (fun y => plain f y ds) x es := by
  induction ds with
  | nil =>
    induction es with
    | nil => rfl
    | cons e es h =>
      obtain ⟨v,a⟩ := e
      simp only [plain, step] at *
      grind
  | cons d ds ih =>
    obtain ⟨u,w⟩ := d
    rw [plain, ih]
    clear ih
    induction es with
    | nil => simp only [step]; grind
    | cons e es h =>
      obtain ⟨v,a⟩ := e
      simp only [step, plain, show x+u+v=x+v+u by omega] at *
      grind

theorem preserved (f : Int → A) (ds es : Axis A) (h : balanced f ds) :
    balanced (fun y => step f y es) ds := by
  intro x
  rw [interchange]
  induction es with
  | nil => rfl
  | cons e es ih =>
    obtain ⟨v,a⟩ := e
    rw [step, h, ih]
    grind

def applyBox (f : Int → A) : List (Axis A × A) → Int → A
  | [] => f
  | (ds,_)::rest => applyBox (fun y => step f y ds) rest

def reduced (xs : List (Axis A × A)) :=
  xs.map fun (ds,c) => (lower c ds,c)

theorem all_axes (f : Int → A) (xs : List (Axis A × A))
    (h : ∀ a ∈ xs, balanced f a.1) :
    applyBox f xs = applyBox f (reduced xs) := by
  induction xs generalizing f with
  | nil => rfl
  | cons a xs ih =>
    obtain ⟨ds,c⟩ := a
    have hc : balanced f ds := h (ds,c) (by simp)
    have he : (fun y => step f y ds) = (fun y => step f y (lower c ds)) := by
      funext y
      rw [remove f y ds c, hc y]
      grind
    simp only [applyBox, reduced, List.map_cons]
    rw [he]
    exact ih _ (fun b hb => preserved f b.1 _ (h b (by simp [hb])))

theorem two_axes (a b c d : A) :
    (a-1)*(b-1) - (c-1)*(d-1) =
    (a*b-c*d) - (a-c) - (b-d) := by grind

theorem three_uniform (x : Int) :
    let f := fun y : Int => if y%3=0 then (2:Int) else -1
    plain f x [(0,1),(1,1),(2,1)] = 0 := by
  simp only [plain]
  split <;> split <;> split <;> omega

/-- Cleared counts for a 3-by-3 additive box with phases +1 and -1. -/
theorem nine (a b c d e f : A) :
    3*(a*d+b*e+c*f) - (a+b+c)*(d+e+f) =
    3*((a-1)*(d-1)+(b-1)*(e-1)+(c-1)*(f-1))
      - (a+b+c-3)*(d+e+f-3) := by
  grind

/-- A nonnegative residual with one dominant vertex fixes the excess cell. -/
theorem dominant (u v w base tail : Int)
    (hu : base ≤ u) (hv : 0 ≤ v) (hw : 0 ≤ w)
    (ht : v+w ≤ tail) (hc : 62*tail ≤ base) (hp : 0 < base) :
    3*u > u+v+w ∧ 3*v < u+v+w ∧ 3*w < u+v+w := by omega

theorem lower_projection (r t x : Int) (hr : 62*t ≤ r) (hx : r-t ≤ x) :
    62*x ≥ 61*r := by omega


/-- After bounding each power by its value at s=2, the rational
    distortion comparison used here has numerator 133*121^2. -/
theorem spread_quarter : 4 * (133 * 121^2 - 117^3) < 117^3 := by decide

/-- N vertices. The input inequality is 6N times the share bound.
    p/h is the largest weighted share. -/
theorem five_suffice (p h N : Int) (hp : 0 < h) (hn : 32 ≤ N)
    (hu : 6*N*p ≤ (2*N+3)*h) : 20*p < 7*h := by
  apply Classical.byContradiction
  intro hb
  have hc : 0 ≤ N*(20*p-7*h) := Int.mul_nonneg (by omega) (by omega)
  have he : 0 ≤ (N-32)*h := Int.mul_nonneg (by omega) (by omega)
  grind

theorem six_or_more (p h N : Int) (hp : 0 < h) (hn : 64 ≤ N)
    (hu : 6*N*p ≤ (2*N+5)*h) : 20*p < 7*h := by
  apply Classical.byContradiction
  intro hb
  have hc : 0 ≤ N*(20*p-7*h) := Int.mul_nonneg (by omega) (by omega)
  have he : 0 ≤ (N-64)*h := Int.mul_nonneg (by omega) (by omega)
  grind

theorem small_even (p h N : Int) (hp : 0 < h) (hn : 0 ≤ N) (hs : N ≤ 16)
    (hl : (2*N+3)*h ≤ 6*N*p) : 7*h < 20*p := by
  apply Classical.byContradiction
  intro hb
  have hc : 0 ≤ N*(7*h-20*p) := Int.mul_nonneg hn (by omega)
  have he : 0 ≤ (16-N)*h := Int.mul_nonneg (by omega) (by omega)
  grind

theorem small_odd (p h N : Int) (hp : 0 < h) (hn : 0 ≤ N) (hs : N ≤ 8)
    (hl : (2*N+1)*h ≤ 6*N*p) : 7*h < 20*p := by
  apply Classical.byContradiction
  intro hb
  have hc : 0 ≤ N*(7*h-20*p) := Int.mul_nonneg hn (by omega)
  have he : 0 ≤ (8-N)*h := Int.mul_nonneg (by omega) (by omega)
  grind

/-- Balanced part B and full mass W, after clearing denominators. -/
theorem fortieth (W B cell : Int) (hb : 39*W ≤ 40*B)
    (hu : 3*cell ≤ B+3*(W-B)) : 20*cell ≤ 7*W := by omega

end Primorial.Residual
#print axioms Primorial.Residual.remove
#print axioms Primorial.Residual.interchange
#print axioms Primorial.Residual.preserved
#print axioms Primorial.Residual.all_axes
#print axioms Primorial.Residual.two_axes
#print axioms Primorial.Residual.three_uniform
#print axioms Primorial.Residual.nine
#print axioms Primorial.Residual.dominant
#print axioms Primorial.Residual.lower_projection
#print axioms Primorial.Residual.spread_quarter
#print axioms Primorial.Residual.five_suffice
#print axioms Primorial.Residual.six_or_more
#print axioms Primorial.Residual.small_even
#print axioms Primorial.Residual.small_odd
#print axioms Primorial.Residual.fortieth
