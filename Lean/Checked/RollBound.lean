import Std

/-! CH09.THM019 and CH09.THM020. Signed digits, doubled moments and the three-step affine identity. -/
namespace Primorial.RollBound

/-- Here x and y are odd coordinates. The multipliers for A and C are 2 and 4. -/
theorem clear_X (x y m : Int) (h : 3*y = m*x-1) :
    3*(3*y+1) = m*((3*x+1)-1) := by grind

/-- Z coordinates. The first wait multiplies by u, and each following
multiplier includes a letter and the wait after that letter. -/
theorem three_steps (x u a b c y z t : Int)
    (hy : 3*y = a*(u*x-1)) (hz : 3*z = b*(y-1)) (ht : 3*t = c*(z-1)) :
    27*t = a*b*c*u*x - a*b*c - 3*b*c - 9*c := by
  grind

/-- true denotes a negative coefficient. The least significant place comes first. -/
def offset (D : Nat) : List Bool → Int
  | [] => 0
  | s :: ss => (if s then (D:Int)-1 else 0) + (D:Int)*offset D ss

def value (D : Nat) : List Bool → List Nat → Int
  | s :: ss, a :: as => (if s then -(a:Int) else (a:Int)) + (D:Int)*value D ss as
  | _, _ => 0

def digit (D : Nat) (s : Bool) (a : Nat) := if s then D-1-a else a

theorem flip (D a : Nat) (s : Bool) (h : a < D) :
    digit D s a < D ∧
    (if s then -(digit D s a : Int) else (digit D s a : Int)) +
      (if s then (D:Int)-1 else 0) = (a:Int) := by
  cases s <;> simp [digit] <;> omega

theorem signed_box (D : Nat) (hd : 0 < D) (ss : List Bool) (r : Nat)
    (hr : r < D^ss.length) :
    ∃ ds : List Nat, ds.length = ss.length ∧ (∀ x ∈ ds, x < D) ∧
      value D ss ds + offset D ss = (r:Int) := by
  induction ss generalizing r with
  | nil =>
    simp at hr
    exact ⟨[], rfl, by simp, by simp [offset,value,show r = 0 by omega]⟩
  | cons s ss ih =>
    rw [List.length_cons, Nat.pow_succ] at hr
    have hu : r / D < D^ss.length := (Nat.div_lt_iff_lt_mul hd).mpr hr
    obtain ⟨ds,hl,hb,hv⟩ := ih (r / D) hu
    obtain ⟨hlow,he⟩ := flip D (r%D) s (Nat.mod_lt r hd)
    refine ⟨digit D s (r%D) :: ds, by simp [hl], ?_, ?_⟩
    · simpa using And.intro hlow hb
    · rw [value,offset]
      have h : ((r%D:Int) + D*((r/D:Nat):Int)) = r := by
        exact_mod_cast Nat.mod_add_div r D
      grind

/-- Pairs consist of coefficient and abscissa. -/
def moment (j : Nat) : List (Int × Int) → Int
  | [] => 0
  | (a,x) :: ts => a*x^j + moment j ts

def stretch (u v : Int) (ts : List (Int × Int)) :=
  ts.map (fun p => (u*p.1, v*p.2))

theorem append_moment (j : Nat) (ts ss : List (Int × Int)) :
    moment j (ts ++ ss) = moment j ts + moment j ss := by
  induction ts with
  | nil => simp [moment]
  | cons p ts ih =>
    obtain ⟨a,x⟩ := p
    rw [List.cons_append,moment,moment,ih]
    omega

theorem stretch_moment (j : Nat) (u v : Int) (ts : List (Int × Int)) :
    moment j (stretch u v ts) = u*v^j*moment j ts := by
  induction ts with
  | nil => simp [moment,stretch]
  | cons p ts ih =>
    obtain ⟨a,x⟩ := p
    unfold stretch at *
    rw [List.map_cons,moment,moment,ih,Int.mul_pow]
    grind

theorem double_moment (h d j : Nat) (w : Int) (ts : List (Int × Int)) :
    moment j (stretch 1 (3^h) ts ++ stretch (3^d*w) 1 ts) =
      (3^(h*j) + 3^d*w)*moment j ts := by
  rw [append_moment,stretch_moment,stretch_moment,Int.pow_mul,Int.one_pow]
  grind

/-- Adding a multiple of the next precision to a leading trit keeps that trit. -/
theorem first_digit (q a b u t : Int) (hq : 0 < q)
    (hu : ¬ 3 ∣ u) (h : a-b = q*(u+3*t)) :
    q ∣ a-b ∧ ¬ 3*q ∣ a-b := by
  refine ⟨⟨u+3*t,h⟩, ?_⟩
  rintro ⟨k,hk⟩
  have he : q*(u+3*t) = q*(3*k) := by grind
  have h' := Int.eq_of_mul_eq_mul_left (by omega : q ≠ 0) he
  exact hu ⟨k-t,by omega⟩

end Primorial.RollBound

#print axioms Primorial.RollBound.clear_X
#print axioms Primorial.RollBound.three_steps
#print axioms Primorial.RollBound.flip
#print axioms Primorial.RollBound.signed_box
#print axioms Primorial.RollBound.append_moment
#print axioms Primorial.RollBound.stretch_moment
#print axioms Primorial.RollBound.double_moment
#print axioms Primorial.RollBound.first_digit
