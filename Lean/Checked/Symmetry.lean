import Std

/-!
CH02. Signed affine actions on integer representatives, their reductions and
the compound successor. A true Boolean selects reflection in that coordinate.
-/

namespace Primorial.Symmetry

def signed (b : Bool) (x : Int) : Int := if b then -x else x

structure Aff where
  flip : Bool
  shift : Int

def act (g : Aff) (x : Int) : Int := signed g.flip x + g.shift

/-- Apply h first, followed by g. -/
def compose (g h : Aff) : Aff :=
  ⟨g.flip ^^ h.flip, g.shift + signed g.flip h.shift⟩

def inverse (g : Aff) : Aff := ⟨g.flip, -(signed g.flip g.shift)⟩

def unit : Aff := ⟨false, 0⟩

theorem action_law (g h : Aff) (x : Int) :
    act (compose g h) x = act g (act h x) := by
  rcases g with ⟨b, u⟩
  rcases h with ⟨c, v⟩
  cases b <;> cases c <;> simp [compose, act, signed] <;> omega

theorem associative (g h k : Aff) :
    compose (compose g h) k = compose g (compose h k) := by
  rcases g with ⟨b, u⟩
  rcases h with ⟨c, v⟩
  rcases k with ⟨d, w⟩
  cases b <;> cases c <;> cases d <;> simp [compose, signed] <;> omega

theorem unit_law (g : Aff) :
    compose g unit = g ∧ compose unit g = g := by
  rcases g with ⟨b, u⟩
  cases b <;> simp [compose, unit, signed]

theorem inverse_law (g : Aff) :
    compose g (inverse g) = unit ∧ compose (inverse g) g = unit := by
  rcases g with ⟨b, u⟩
  cases b <;> simp [compose, inverse, unit, signed] <;> omega

/-- Every input and offset may be reduced before acting. -/
theorem descent (b : Bool) (u x m : Int) :
    act ⟨b,u⟩ x % m = act ⟨b,u % m⟩ (x % m) % m := by
  cases b
  · exact Int.add_emod x u m
  · change (-x + u) % m = (-(x % m) + u % m) % m
    rw [show -x + u = u - x by omega, Int.sub_emod u x m]
    congr 1
    omega

/-- Translation conjugation, including the successor when t = 1. -/
theorem conjugate (g : Aff) (t x : Int) :
    act g (act (inverse g) x + t) = x + signed g.flip t := by
  rcases g with ⟨b,u⟩
  cases b <;> simp [act, inverse, signed] <;> omega

/-- Detect exactly which moduli cannot distinguish the two signs. -/
theorem sign_kernel (m : Int) (hm : 2 ≤ m) :
    (∀ x : Int, (-x) % m = x % m) ↔ m = 2 := by
  constructor
  · intro h
    have e := Int.emod_eq_emod_iff_emod_sub_eq_zero.mp (h 1).symm
    by_cases h2 : m = 2
    · exact h2
    rw [Int.emod_eq_of_lt (by decide) (by omega)] at e
    omega
  · rintro rfl x
    omega

theorem same_action (g h : Aff) (m : Int) (hm : 2 ≤ m) :
    (∀ x, act g x % m = act h x % m) ↔
      g.shift % m = h.shift % m ∧ (g.flip = h.flip ∨ m = 2) := by
  constructor
  · intro eq
    have u : g.shift % m = h.shift % m := by
      simpa [act, signed] using eq 0
    refine ⟨u, ?_⟩
    by_cases same : g.flip = h.flip
    · exact Or.inl same
    right
    apply (sign_kernel m hm).mp
    intro x
    have a := eq x
    unfold act at a
    rw [Int.add_emod, Int.add_emod (signed h.flip x), u] at a
    have e := Int.emod_eq_emod_iff_emod_sub_eq_zero.mp a
    rw [show signed g.flip x % m + h.shift % m - (signed h.flip x % m + h.shift % m) =
          signed g.flip x % m - signed h.flip x % m by omega] at e
    have hsign := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr e
    rw [Int.emod_emod, Int.emod_emod] at hsign
    cases b : g.flip <;> cases c : h.flip <;> simp [b, c, signed] at hsign same
    · exact hsign.symm
    · exact hsign
  · rintro ⟨u,v⟩ x
    unfold act
    rw [Int.add_emod, Int.add_emod (signed h.flip x), u]
    rcases v with v | rfl
    · rw [v]
    · cases g.flip <;> cases h.flip <;> simp [signed] <;> omega

def mirror (b : Bool) (c x : Int) := if b then c - x else x

theorem mirror_xor (b d : Bool) (c x : Int) :
    mirror b c (mirror d c x) = mirror (b ^^ d) c x := by
  cases b <;> cases d <;> simp [mirror] <;> omega

theorem mirror_twice (c d x : Int) :
    mirror true c (mirror true d x) = x + (c - d) := by
  simp [mirror]
  omega

theorem mirror_two (c x : Int) :
    mirror true c x % 2 = (x + c) % 2 := by
  simp [mirror]
  omega

section Coordinates

variable {ι : Type} [DecidableEq ι]

def step (i : ι) (x : ι → Int) (j : ι) : Int :=
  if j = i then x j + 1 else x j

def compound : List ι → (ι → Int) → ι → Int
  | [], x => x
  | i :: is, x => step i (compound is x)

theorem commute (i j : ι) (x : ι → Int) :
    step i (step j x) = step j (step i x) := by
  funext k
  by_cases a : k = i <;> by_cases b : k = j <;> simp [step, a, b] <;> grind

/-- A list of distinct axes advances just the coordinates it contains. -/
theorem selected_steps (axes : List ι) (hd : axes.Nodup) (x : ι → Int) (i : ι) :
    compound axes x i = if i ∈ axes then x i + 1 else x i := by
  induction axes with
  | nil => simp [compound]
  | cons j js ih =>
    obtain ⟨hn,hjs⟩ := List.nodup_cons.mp hd
    by_cases he : i = j
    · subst i
      simp [compound, step, ih hjs, hn]
    · simp [compound, step, he, ih hjs]

theorem peano (axes : List ι) (hd : axes.Nodup) (hall : ∀ i, i ∈ axes)
    (x : ι → Int) : compound axes x = fun i => x i + 1 := by
  funext i
  rw [selected_steps axes hd x i, ite_eq_left (hall i)]

theorem reflected_successor (axes : List ι) (hd : axes.Nodup)
    (hall : ∀ i, i ∈ axes) (g : ι → Aff) (x : ι → Int) (i : ι) :
    act (g i) (compound axes (fun j => act (inverse (g j)) (x j)) i) =
      x i + signed (g i).flip 1 := by
  rw [peano axes hd hall]
  exact conjugate _ _ _

end Coordinates

/-- An exponent box is ordered by the usual order on each component.
    The quotient by a divisor corresponds to reversing each chain. -/
theorem reverse_chain (a b k : Nat) (ha : a ≤ k) (hb : b ≤ k) :
    k - (k - a) = a ∧ (a ≤ b ↔ k-b ≤ k-a) ∧
    k - min a b = max (k-a) (k-b) ∧ k - max a b = min (k-a) (k-b) := by
  omega

/-- Only the ends of an exponent chain have lattice complements. -/
theorem complemented (a k : Nat) (ha : a ≤ k) :
    (∃ b, b ≤ k ∧ min a b = 0 ∧ max a b = k) ↔ a = 0 ∨ a = k := by
  constructor
  · rintro ⟨b,hb,h₁,h₂⟩
    omega
  · intro h
    exact ⟨k-a, by omega⟩

/-- Selections of positions, retaining repeated values and the empty selection. -/
def selections {α : Type} : List α → List (List α)
  | [] => [[]]
  | d :: ds => selections ds ++ (selections ds).map (List.cons d)

def pascal : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _ + 1 => 0
  | n+1, k+1 => pascal n (k+1) + pascal n k

theorem by_order {α : Type} (ds : List α) (k : Nat) :
    (selections ds).countP (fun u => u.length == k) = pascal ds.length k := by
  induction ds generalizing k with
  | nil => cases k <;> simp [selections, pascal]
  | cons d ds ih =>
    rw [selections, List.countP_append, List.countP_map, ih, List.length_cons]
    cases k with
    | zero =>
      have h : ((fun u : List α => u.length == 0) ∘ List.cons d) = (fun _ => false) := by
        funext u
        simp
      rw [h, List.countP_false]
      simp [pascal]
    | succ k =>
      have h : ((fun u : List α => u.length == k+1) ∘ List.cons d) =
          (fun u : List α => u.length == k) := by
        funext u
        simp
      rw [h, ih, pascal]

def diff (d : Int) (f : Int → Int) (x : Int) := f (x + d) - f x

def iterDiff : List Int → (Int → Int) → Int → Int
  | [], f => f
  | d :: ds, f => iterDiff ds (diff d f)

/-- A nonempty selection either omits the head or includes it. -/
def mixed : List Int → (Int → Int) → List (Int → Int)
  | [], _ => []
  | d :: ds, f => mixed ds f ++ (diff d f :: mixed ds (diff d f))

theorem all_orders (ds : List Int) (f : Int → Int) :
    (selections ds).map (fun ks => iterDiff ks f) = f :: mixed ds f := by
  induction ds generalizing f with
  | nil => rfl
  | cons d ds ih =>
    rw [selections, List.map_append, List.map_map, ih f,
        show ((fun ks => iterDiff ks f) ∘ List.cons d) =
          (fun ks => iterDiff ks (diff d f)) by rfl, ih (diff d f)]
    rfl

theorem diff_commute (a b : Int) (f : Int → Int) :
    diff a (diff b f) = diff b (diff a f) := by
  funext x
  unfold diff
  rw [show x + a + b = x + b + a by omega]
  omega

theorem mixed_count (ds : List Int) (f : Int → Int) :
    (mixed ds f).length + 1 = 2^ds.length := by
  induction ds generalizing f with
  | nil => simp [mixed]
  | cons d ds ih =>
    simp only [mixed, List.length_cons, List.length_append, Nat.pow_succ]
    have h₁ := ih f
    have h₂ := ih (diff d f)
    omega

theorem expansion (ds : List Int) (f : Int → Int) (x : Int) :
    ((mixed ds f).map (fun h => h x)).sum = f (x + ds.sum) - f x := by
  induction ds generalizing f with
  | nil => simp [mixed]
  | cons d ds ih =>
    simp only [mixed, List.map_cons, List.map_append, List.sum_cons, List.sum_append]
    rw [ih f, ih (diff d f)]
    unfold diff
    rw [show x + ds.sum + d = x + (d + ds.sum) by omega]
    omega

/-- At each modulus the sum of the CRT directions reduces to 1.
    The test function here acts on residues represented by integers. -/
theorem peano_difference (ds : List Int) (m x : Int) (f : Int → Int)
    (hs : ds.sum % m = 1 % m) :
    ((mixed ds (fun t => f (t % m))).map (fun h => h x)).sum =
      f ((x + 1) % m) - f (x % m) := by
  rw [expansion, Int.add_emod x ds.sum, hs, ← Int.add_emod x 1 m]

/-- CRT directions for 2, 3 and 5, in that order. -/
def axes30 : List Int := [15,10,6]

theorem idempotents_30 :
    (15 : Int)^2 % 30 = 15 ∧ (10 : Int)^2 % 30 = 10 ∧
    (6 : Int)^2 % 30 = 6 ∧ (15 * 10 : Int) % 30 = 0 ∧
    (15 * 6 : Int) % 30 = 0 ∧ (10 * 6 : Int) % 30 = 0 ∧
    axes30.sum % 30 = 1 := by
  decide

theorem successor_30 (x : Int) :
    (x + 15) % 2 = (x + 1) % 2 ∧ (x + 15) % 15 = x % 15 ∧
    (x + 10) % 3 = (x + 1) % 3 ∧ (x + 10) % 10 = x % 10 ∧
    (x + 6) % 5 = (x + 1) % 5 ∧ (x + 6) % 6 = x % 6 ∧
    (x + 15 + 10 + 6) % 30 = (x + 1) % 30 := by
  omega

theorem expansion_30 (f : Int → Int) (x : Int) (p : ∀ t, f (t + 30) = f t) :
    (mixed axes30 f).length = 7 ∧
    ((mixed axes30 f).map (fun h => h x)).sum = f (x + 1) - f x := by
  constructor
  · have h := mixed_count axes30 f
    rw [show (2 : Nat)^axes30.length = 8 by decide] at h
    omega
  · rw [expansion, show axes30.sum = 31 by decide,
        show x + 31 = (x + 1) + 30 by omega, p]

/-- At modulus 30, the partial mirror through c/2 in the 3-direction
    is the map x ↦ 11x + 10c. It preserves the complementary residue. -/
theorem r3_30 (c x : Int) :
    (11*x + 10*c) % 3 = (c-x) % 3 ∧
    (11*x + 10*c) % 10 = x % 10 ∧
    (11*(11*x + 10*c) + 10*c) % 30 = x % 30 ∧
    (11*(11*x + 10*c + 1) + 10*c) % 30 = (x + 11) % 30 := by
  omega

/-- CH02.THM001. Preserving the directed successor fixes the entire orbit
    once the image of zero is chosen. -/
theorem peano_rigidity (M : Nat) (f : Nat → Nat) (h0 : f 0 < M)
    (step : ∀ n, f (n+1) = (f n+1) % M) (n : Nat) :
    f n = (f 0+n) % M := by
  induction n with
  | zero => exact (Nat.mod_eq_of_lt h0).symm
  | succ n ih => rw [step, ih, Nat.mod_add_mod, Nat.add_assoc]

end Primorial.Symmetry

#print axioms Primorial.Symmetry.action_law
#print axioms Primorial.Symmetry.associative
#print axioms Primorial.Symmetry.unit_law
#print axioms Primorial.Symmetry.inverse_law
#print axioms Primorial.Symmetry.descent
#print axioms Primorial.Symmetry.conjugate
#print axioms Primorial.Symmetry.sign_kernel
#print axioms Primorial.Symmetry.same_action
#print axioms Primorial.Symmetry.mirror_xor
#print axioms Primorial.Symmetry.mirror_twice
#print axioms Primorial.Symmetry.mirror_two
#print axioms Primorial.Symmetry.commute
#print axioms Primorial.Symmetry.selected_steps
#print axioms Primorial.Symmetry.peano
#print axioms Primorial.Symmetry.reflected_successor
#print axioms Primorial.Symmetry.reverse_chain
#print axioms Primorial.Symmetry.complemented
#print axioms Primorial.Symmetry.by_order
#print axioms Primorial.Symmetry.all_orders
#print axioms Primorial.Symmetry.diff_commute
#print axioms Primorial.Symmetry.mixed_count
#print axioms Primorial.Symmetry.expansion
#print axioms Primorial.Symmetry.peano_difference
#print axioms Primorial.Symmetry.idempotents_30
#print axioms Primorial.Symmetry.successor_30
#print axioms Primorial.Symmetry.expansion_30
#print axioms Primorial.Symmetry.r3_30
#print axioms Primorial.Symmetry.peano_rigidity
