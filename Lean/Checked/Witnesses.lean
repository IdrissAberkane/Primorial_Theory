import Std

/-!
CH03 · The two rooted addresses of each of 31 and 27 (ARC §11).
All actions use u = (x + 1)/2. Words are written in chronological order.
The step guards remove the stationary root edges G and C.
-/

namespace Primorial.Witnesses

/-- Reading a reversed list gives access to the final edge first.
    The recursion evaluates all earlier edges before taking that edge. -/
def walk {L : Type} (step : L → Nat → Option Nat) (start : Nat) : List L → Option Nat
  | [] => some start
  | l :: w => (walk step start w).bind (step l)

def rooted {L : Type} (step : L → Nat → Option Nat) (w : List L) :=
  walk step 1 w.reverse

/-- Each allowed edge ends above the root and can be undone uniquely. -/
def Reversible {L : Type} (step : L → Nat → Option Nat) (peel : Nat → L × Nat) :=
  ∀ l u y, step l u = some y → 1 < y ∧ peel y = (l, u)

theorem last_edge {L : Type} {step : L → Nat → Option Nat} {peel : Nat → L × Nat}
    (h : Reversible step peel) {l : L} {w : List L} {y : Nat}
    (hw : walk step 1 (l :: w) = some y) :
    1 < y ∧ (peel y).1 = l ∧ walk step 1 w = some (peel y).2 := by
  rw [walk] at hw
  cases he : walk step 1 w with
  | none => simp [he] at hw
  | some u =>
    rw [he] at hw
    obtain ⟨hy, hp⟩ := h l u y hw
    simp [hp, hy]

/-- Comparison uses only the two given paths, so the proof requires
    no termination assumption about the inverse orbit of a general y. -/
theorem rooted_unique {L : Type} {step : L → Nat → Option Nat} {peel : Nat → L × Nat}
    (h : Reversible step peel) {w v : List L} {y : Nat}
    (hw : rooted step w = some y) (hv : rooted step v = some y) : w = v := by
  suffices aux : ∀ a b t, walk step 1 a = some t → walk step 1 b = some t → a = b by
    exact List.reverse_inj.mp (aux _ _ _ hw hv)
  intro a
  induction a with
  | nil =>
    intro b t ha hb
    cases b with
    | nil => rfl
    | cons l b =>
      have ht := (last_edge h hb).1
      simp [walk] at ha
      omega
  | cons l a ih =>
    intro b t ha hb
    obtain ⟨ht, hl, hu⟩ := last_edge h ha
    cases b with
    | nil =>
      simp [walk] at hb
      omega
    | cons k b =>
      obtain ⟨_, hk, hv'⟩ := last_edge h hb
      rw [← hl, ← hk, ih _ _ hu hv']

inductive Binary | S | G deriving DecidableEq
inductive Edge | A | C | V deriving DecidableEq
open Binary Edge

def sg : Binary → Nat → Option Nat
  | S, u => if 0 < u then some (2*u) else none
  | G, u => if 1 < u then some (2*u - 1) else none

def unSG (y : Nat) : Binary × Nat :=
  if y % 2 = 0 then (S, y/2) else (G, (y+1)/2)

def acv : Edge → Nat → Option Nat
  | A, u => if 0 < u ∧ u % 3 = 0 then some (2*u/3) else none
  | C, u => if 1 < u ∧ u % 3 = 1 then some ((4*u-1)/3) else none
  | V, u => if 0 < u then some (4*u-1) else none

def unACV (y : Nat) : Edge × Nat :=
  if y % 2 = 0 then (A, 3*y/2)
  else if y % 4 = 1 then (C, (3*y+1)/4)
  else (V, (y+1)/4)

theorem sg_inverse : Reversible sg unSG := by
  intro l u y h
  cases l <;> simp only [sg] at h <;> split at h <;>
    simp_all only [Option.some.injEq, reduceCtorEq, unSG] <;>
    split <;> simp <;> omega

theorem acv_inverse : Reversible acv unACV := by
  intro l u y h
  cases l <;> simp only [acv] at h <;> split at h <;>
    simp_all only [Option.some.injEq, reduceCtorEq, unACV] <;>
    split <;> (try split) <;> simp <;> omega

def w31 : List Edge :=
  [V,A,V,V,A,A,A,V,C,V,C,C,C,V,
   A,A,A,A,V,A,A,A,A,A,C,A,C,A,A,A,V,
   C,A,A,A,C,A,A,C,A,C,C,A,A,A,A]

def w27 := w31 ++ [C,A]

theorem acv_endpoints :
    rooted acv w31 = some 16 ∧ acv C 16 = some 21 ∧ acv A 21 = some 14 ∧
    rooted acv w27 = some 14 := by
  decide

theorem sg_endpoints :
    rooted sg [S,S,S,S] = some 16 ∧ rooted sg [S,S,G,S] = some 14 ∧
    2 * 16 - 1 = 31 ∧ 2 * 14 - 1 = 27 := by
  decide

theorem exact_addresses :
    (∀ w, rooted acv w = some 16 ↔ w = w31) ∧
    (∀ w, rooted acv w = some 14 ↔ w = w27) ∧
    (∀ w, rooted sg w = some 16 ↔ w = [S,S,S,S]) ∧
    (∀ w, rooted sg w = some 14 ↔ w = [S,S,G,S]) := by
  have one {L : Type} {step : L → Nat → Option Nat} {peel : Nat → L × Nat}
      (h : Reversible step peel) {a : List L} {y : Nat} (ha : rooted step a = some y) :
      ∀ w, rooted step w = some y ↔ w = a :=
    fun w => ⟨fun hw => rooted_unique h hw ha, fun he => he.symm ▸ ha⟩
  exact ⟨one acv_inverse acv_endpoints.1, one acv_inverse acv_endpoints.2.2.2,
    one sg_inverse sg_endpoints.1, one sg_inverse sg_endpoints.2.1⟩

/-- One start per maximal nonempty constant segment. -/
def runs {L : Type} [DecidableEq L] : List L → Nat
  | [] => 0
  | l :: w => 1 + (((l :: w).zip w).filter fun p => p.1 != p.2).length

def cost (w : List Edge) :=
  let a := w.count A
  let c := w.count C
  let v := w.count V
  (w.length, a, c, v, a+c, a+2*c+2*v)

theorem exact_costs :
    ([S,S,S,S].length, runs [S,S,S,S]) = (4,1) ∧
    ([S,S,G,S].length, runs [S,S,G,S]) = (4,3) ∧
    cost w31 = (46,27,11,8,38,65) ∧ cost w27 = (48,28,12,8,40,68) ∧
    (runs w31, runs w27) = (25,27) ∧
    (runs (w31.map (· == V)), runs (w27.map (· == V))) = (14,14) := by
  decide

/-- A triple (M,d,D) represents M*u = d + D*y, all terms nonnegative. -/
abbrev Form := Nat × Nat × Nat

def coeff : Edge → Form
  | A => (2,0,3)
  | C => (4,1,3)
  | V => (4,1,1)

def push (f : Form) (l : Edge) : Form :=
  let (m,d,r) := f
  let (a,b,c) := coeff l
  (a*m, a*d+b*r, c*r)

def balance (f : Form) (u y : Nat) := f.1*u = f.2.1 + f.2.2*y

theorem edge_balance {l : Edge} {u y : Nat} (h : acv l u = some y) :
    balance (coeff l) u y := by
  cases l <;> simp only [acv] at h <;> split at h <;>
    simp_all only [Option.some.injEq, reduceCtorEq, coeff, balance] <;> omega

theorem push_balance {l : Edge} {f : Form} {t u y : Nat}
    (hf : balance f t u) (h : acv l u = some y) : balance (push f l) t y := by
  obtain ⟨m,d,r⟩ := f
  have he := edge_balance h
  simp only [push, balance] at *
  grind

def form (w : List Edge) := w.foldl push (1,0,1)

theorem affine_balance {w : List Edge} {x y : Nat} (h : walk acv x w.reverse = some y) :
    balance (form w) x y := by
  suffices aux : ∀ a t, walk acv x a = some t → balance (form a.reverse) x t by
    simpa using aux _ _ h
  intro a
  induction a with
  | nil =>
    intro t ht
    simp [walk] at ht
    subst t
    simp [balance, form]
  | cons l a ih =>
    intro t ht
    rw [walk] at ht
    cases he : walk acv x a with
    | none => simp [he] at ht
    | some u =>
      rw [he] at ht
      simpa only [form, List.reverse_cons, List.foldl_append, List.foldl_cons, List.foldl_nil]
        using push_balance (l := l) (y := t) (ih u he) ht

theorem rooted_balance {w : List Edge} {y : Nat} (h : rooted acv w = some y) :
    balance (form w) 1 y :=
  affine_balance h

theorem edge_shift {l : Edge} {u y : Nat} (h : acv l u = some y) (n : Nat) :
    acv l (u + (coeff l).2.2 * n) = some (y + (coeff l).1 * n) := by
  cases l <;> simp only [acv] at h <;> split at h <;>
    simp_all [coeff, acv] <;> omega

/-- The entire arithmetic progression of lifts preserves every guard. -/
theorem rooted_shift {w : List Edge} {y : Nat} (h : rooted acv w = some y) (n : Nat) :
    walk acv (1 + (form w).2.2 * n) w.reverse = some (y + (form w).1 * n) := by
  suffices aux : ∀ a t, walk acv 1 a = some t → ∀ j,
      walk acv (1 + (form a.reverse).2.2 * j) a = some (t + (form a.reverse).1 * j) by
    simpa using aux _ _ h n
  intro a
  induction a with
  | nil =>
    intro t ht j
    simp [walk] at ht
    subst t
    rfl
  | cons l a ih =>
    intro t ht j
    rw [walk] at ht
    cases he : walk acv 1 a with
    | none => simp [he] at ht
    | some u =>
      rw [he] at ht
      have hh := edge_shift (l := l) (y := t) (u := u) ht ((form a.reverse).1 * j)
      have hi := ih u he ((coeff l).2.2 * j)
      have eq : form (l :: a).reverse = push (form a.reverse) l := by
        simp [form]
      rw [eq, walk]
      simp only [push, Nat.mul_assoc, Nat.mul_left_comm (coeff l).2.2 (form a.reverse).2.2]
      rw [hi, Nat.mul_left_comm (form a.reverse).1 (coeff l).2.2]
      exact hh

theorem affine_forms :
    form w31 = (2^65, 15279860664651229808, 3^38) ∧
    form w27 = (2^68, 124940588752555822642, 3^40) := by
  decide

/-- A rooted word with coprime coefficients has no additional inputs.
    Start above zero so that x - 1 is the ordinary integer difference. -/
theorem rooted_cylinder {w : List Edge} {b x y : Nat} (h : rooted acv w = some b)
    (hx : 0 < x) (hc : Nat.Coprime (form w).2.2 (form w).1) :
    walk acv x w.reverse = some y ↔
      ∃ n, x = 1 + (form w).2.2 * n ∧ y = b + (form w).1 * n := by
  constructor
  · intro hy
    have h1 := rooted_balance h
    have h2 := affine_balance hy
    unfold balance at h1 h2
    have hd : (form w).2.2 ∣ (form w).1 * (x-1) := by
      rw [Nat.mul_sub, h2, h1, Nat.add_sub_add_left, ← Nat.mul_sub]
      exact Nat.dvd_mul_right _ _
    obtain ⟨n, hn⟩ := hc.dvd_of_dvd_mul_left hd
    have he : x = 1 + (form w).2.2 * n := by omega
    refine ⟨n, he, ?_⟩
    rw [he, rooted_shift h n] at hy
    exact (Option.some.inj hy).symm
  · rintro ⟨n, rfl, rfl⟩
    exact rooted_shift h n

theorem exact_cylinders {x y : Nat} (hx : 0 < x) :
    (walk acv x w31.reverse = some y ↔ ∃ n, x = 1 + 3^38*n ∧ y = 16 + 2^65*n) ∧
    (walk acv x w27.reverse = some y ↔ ∃ n, x = 1 + 3^40*n ∧ y = 14 + 2^68*n) := by
  constructor
  · have hc : Nat.Coprime (form w31).2.2 (form w31).1 := by rw [affine_forms.1]; decide
    simpa only [affine_forms.1] using rooted_cylinder (y := y) acv_endpoints.1 hx hc
  · have hc : Nat.Coprime (form w27).2.2 (form w27).1 := by rw [affine_forms.2]; decide
    simpa only [affine_forms.2] using rooted_cylinder (y := y) acv_endpoints.2.2.2 hx hc

theorem integer_equations :
    (2: Int)^65 - 15279860664651229808 = 16 * 3^38 ∧
    (2: Int)^68 - 124940588752555822642 = 14 * 3^40 ∧
    124940588752555822642 = 8 * 15279860664651229808 + 2 * 3^38 := by
  decide

theorem codes :
    16 < 2^65 ∧ 14 < 2^68 ∧
    (3^38 * 16 + 15279860664651229808) % 2^65 = 0 ∧
    (3^40 * 14 + 124940588752555822642) % 2^68 = 0 ∧
    2^65 + 16 = 36893488147419103248 ∧ 2^68 + 14 = 295147905179352825870 := by
  decide

end Primorial.Witnesses

#print axioms Primorial.Witnesses.last_edge
#print axioms Primorial.Witnesses.rooted_unique
#print axioms Primorial.Witnesses.sg_inverse
#print axioms Primorial.Witnesses.acv_inverse
#print axioms Primorial.Witnesses.acv_endpoints
#print axioms Primorial.Witnesses.sg_endpoints
#print axioms Primorial.Witnesses.exact_addresses
#print axioms Primorial.Witnesses.exact_costs
#print axioms Primorial.Witnesses.edge_balance
#print axioms Primorial.Witnesses.push_balance
#print axioms Primorial.Witnesses.affine_balance
#print axioms Primorial.Witnesses.rooted_balance
#print axioms Primorial.Witnesses.edge_shift
#print axioms Primorial.Witnesses.rooted_shift
#print axioms Primorial.Witnesses.affine_forms
#print axioms Primorial.Witnesses.rooted_cylinder
#print axioms Primorial.Witnesses.exact_cylinders
#print axioms Primorial.Witnesses.integer_equations
#print axioms Primorial.Witnesses.codes
