import Std

/-! Defects for weighted atomic populations, their inverse problem and the cut bound. -/
namespace Primorial.DefectFlow

variable {X Y : Type}
def eval (p : List (X × Int)) (f : X → Int) : Int :=
  (p.map fun (x,n) => n * f x).sum

def move (g : X → Y) (p : List (X × Int)) : List (Y × Int) :=
  p.map fun (x,n) => (g x,n)

theorem dual (p : List (X × Int)) (g : X → Y) (f : Y → Int) :
    eval (move g p) f = eval p (f ∘ g) := by
  simp [eval, move, List.map_map, Function.comp_def]

def B (g : X → X) (p : List (X × Int)) (f : X → Int) : Int :=
  eval (move g p) f - eval p f

theorem cocycle (g h : X → X) (p : List (X × Int)) (f : X → Int) :
    B (g ∘ h) p f = B h p (f ∘ g) + B g p f := by
  simp only [B, dual, Function.comp_def]
  omega

theorem total (g : X → X) (p : List (X × Int)) (a : Int) :
    B g p (fun _ => a) = 0 := by simp [B, dual, Function.comp_def]

theorem cancel (g h : X → X) (p : List (X × Int)) (f : X → Int)
    (inv : ∀ x, g (h x) = x) : B h p (f ∘ g) = - B g p f := by
  have hc := cocycle g h p f
  have hz : B (g ∘ h) p f = 0 := by simp [B, dual, Function.comp_def, inv]
  omega

def work (f : X → Int) (es : List (X × X × Int)) : Int :=
  (es.map fun (x,y,w) => w * (f y - f x)).sum

theorem annihilator (f : X → Int) (legal : X → X → Prop) :
    (∀ es : List (X × X × Int), (∀ e ∈ es, legal e.1 e.2.1) → work f es = 0) ↔
    (∀ x y, legal x y → f y = f x) := by
  constructor
  · intro h x y he
    have hu := h [(x,y,1)] (by simpa using he)
    simp [work] at hu
    omega
  · intro h es
    induction es with
    | nil => simp [work]
    | cons e es ih =>
      obtain ⟨x,y,w⟩ := e
      intro ok
      have hy := h x y (ok (x,y,w) (by simp))
      have hz := ih (fun e he => ok e (by simp [he]))
      simp only [work, List.map_cons, List.sum_cons] at *
      rw [hy, Int.sub_self, Int.mul_zero, Int.zero_add]
      exact hz

def walk (f : X → Int) (x : X) (xs : List X) : Int :=
  match xs with
  | [] => 0
  | y :: ys => (f y - f x) + walk f y ys

theorem telescope (f : X → Int) (x : X) (xs : List X) (z : X) :
    walk f x (xs ++ [z]) = f z - f x := by
  induction xs generalizing x with
  | nil => simp [walk]
  | cons y ys ih => rw [List.cons_append, walk, ih y]; omega

theorem gradient_test (a b : X → Int) (s : X → X)
    (h : ∀ x, a (s x) - a x = b (s x) - b x) (x : X) :
    (a (s x) - b (s x)) = a x - b x := by
  have := h x
  omega

theorem restore (mu : X → Int) (s : X → X) (b : X → Int)
    (h : ∀ x, b (s x) = mu x - mu (s x)) (x : X) :
    mu (s x) = mu x - b (s x) := by
  have := h x
  omega

theorem offset (a : X → Int) (k : Int) (x y : X) :
    (a x + k) - (a y + k) = a x - a y := by omega

theorem min_charge (a : X → Int) (i : X) (m : ∀ x, a i ≤ a x) (k : Int) :
    (∀ x, 0 ≤ a x + k) ↔ -a i ≤ k := by
  constructor
  · intro h; have := h i; omega
  · intro h x; have := m x; omega

theorem normalizer (n p w k : Int) (h : p + n*k = w) :
    n*k = w-p := by omega

theorem cut_atom (m k : Int) : k * (m-k) + (m-k) * k = 2*k*(m-k) := by grind

theorem positive_part (x y : Int) : max (x-y) 0 + max (y-x) 0 = (x-y).natAbs := by
  omega

theorem level_step (x y a b : Nat) (hx : x ≤ y) :
    (x+a) + (y+b) = (x+x) + (y-x) + (a+b) := by omega

theorem sharp_seven (k : Nat) (hk : k ≤ 7) : k*(7-k) ≤ 12 := by
  have hh : ∀ i : Fin 8, i.val*(7-i.val) ≤ 12 := by decide
  exact hh ⟨k,by omega⟩

end Primorial.DefectFlow

#print axioms Primorial.DefectFlow.dual
#print axioms Primorial.DefectFlow.cocycle
#print axioms Primorial.DefectFlow.total
#print axioms Primorial.DefectFlow.cancel
#print axioms Primorial.DefectFlow.annihilator
#print axioms Primorial.DefectFlow.telescope
#print axioms Primorial.DefectFlow.gradient_test
#print axioms Primorial.DefectFlow.restore
#print axioms Primorial.DefectFlow.offset
#print axioms Primorial.DefectFlow.min_charge
#print axioms Primorial.DefectFlow.normalizer
#print axioms Primorial.DefectFlow.cut_atom
#print axioms Primorial.DefectFlow.positive_part
#print axioms Primorial.DefectFlow.level_step
#print axioms Primorial.DefectFlow.sharp_seven
