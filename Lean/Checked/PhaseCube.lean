import Std

/-!
CH02. The A/C choice cube and ternary phase. The input variable is
u = (x+1)/2. Time jumps in u and x have opposite signs modulo 3.
-/

namespace Primorial.PhaseCube

inductive Letter where
  | A | C
  deriving DecidableEq

open Letter

def numA : List Letter → Nat
  | [] => 0
  | A :: w => numA w + 1
  | C :: w => numA w

def cost : List Letter → Nat
  | [] => 0
  | A :: w => cost w + 1
  | C :: w => cost w + 2

def sign (w : List Letter) := (-1 : Int) ^ numA w

theorem expenditure (w : List Letter) :
    cost w + numA w = 2 * w.length := by
  induction w with
  | nil => rfl
  | cons a w ih => cases a <;> simp only [cost, numA, List.length_cons] <;> omega

theorem sign_cons (w : List Letter) :
    sign (A::w) = -sign w ∧ sign (C::w) = sign w := by
  simp [sign, numA, Int.pow_succ]

theorem sign_cases (w : List Letter) :
    sign w = 1 ∨ sign w = -1 := by
  induction w with
  | nil => left; rfl
  | cons a w ih =>
    have := sign_cons w
    cases a <;> omega

theorem orientation (w : List Letter) :
    (2 : Int) ^ cost w % 3 = sign w % 3 := by
  induction w with
  | nil => rfl
  | cons a w ih =>
    cases a
    · rw [cost, Int.pow_succ, (sign_cons w).1]
      omega
    · rw [cost, Int.pow_succ, Int.pow_succ, (sign_cons w).2]
      omega

/-- The prefix and suffix are arbitrary, so the toggle may be in any position. -/
theorem edge (l r : List Letter) :
    sign (l ++ (A::r)) = -sign (l ++ (C::r)) := by
  induction l with
  | nil => rw [List.nil_append, List.nil_append, (sign_cons r).1, (sign_cons r).2]
  | cons a l ih =>
    rw [List.cons_append, List.cons_append]
    cases a
    · rw [(sign_cons _).1, (sign_cons _).1, ih]
    · rw [(sign_cons _).2, (sign_cons _).2, ih]

def words : Nat → List (List Letter)
  | 0 => [[]]
  | d + 1 => (words d).map (List.cons A) ++ (words d).map (List.cons C)

theorem words_count (d : Nat) :
    (words d).length = 2^d := by
  induction d with
  | zero => rfl
  | succ d ih =>
    rw [words, List.length_append, List.length_map, List.length_map, ih, Nat.pow_succ]
    omega

/-- Count the two signs among the extensions of any common prefix. -/
theorem balanced (l : List Letter) (d : Nat) (s : Int) (hs : s = 1 ∨ s = -1) :
    (words (d+1)).countP (fun w => sign (l ++ w) == s) = 2^d := by
  rw [words, List.countP_append, List.countP_map, List.countP_map, ← words_count d]
  suffices ∀ xs : List (List Letter),
      xs.countP (fun r => sign (l ++ (A::r)) == s) +
      xs.countP (fun r => sign (l ++ (C::r)) == s) = xs.length by
    exact this (words d)
  intro xs
  induction xs with
  | nil => rfl
  | cons r rs ih =>
    rw [List.countP_cons, List.countP_cons, List.length_cons, edge l r]
    have := sign_cases (l ++ (C::r))
    simp only [beq_iff_eq]
    split <;> split <;> omega

def vIter : Nat → Int → Int
  | 0, u => u
  | t+1, u => 4 * vIter t u - 1

theorem v_compose (t s : Nat) (u : Int) :
    vIter (t+s) u = vIter s (vIter t u) := by
  induction s with
  | zero => rfl
  | succ s ih =>
    change 4 * vIter (t+s) u - 1 = 4 * vIter s (vIter t u) - 1
    rw [ih]

theorem v_linear (t : Nat) (u : Int) :
    3*vIter t u - 1 = 4^t * (3*u - 1) := by
  induction t with
  | zero => simp [vIter]
  | succ t ih =>
    rw [vIter, Int.pow_succ]
    grind

theorem four_lift (j : Nat) :
    ∃ a : Int, (4 : Int)^(3^j) = 1 + 3^(j+1) * (1 + 3*a) := by
  induction j with
  | zero => exact ⟨0, rfl⟩
  | succ j ih =>
    obtain ⟨a, ha⟩ := ih
    refine ⟨a + 3^j * (1+3*a)^2 + (3^j)^2 * (1+3*a)^3, ?_⟩
    rw [Nat.pow_succ, Int.pow_mul, ha, Int.pow_succ 3 (j+1), Int.pow_succ 3 j]
    generalize (3 : Int)^j = b
    grind

theorem u_jump (j : Nat) (u : Int) :
    ∃ s : Int, vIter (3^j) u - u = 3^j * (-1 + 3*s) := by
  obtain ⟨a,ha⟩ := four_lift j
  refine ⟨u + a*(3*u-1), ?_⟩
  have h := v_linear (3^j) u
  rw [ha, Int.pow_succ] at h
  generalize (3 : Int)^j = b at *
  grind

theorem x_jump (j : Nat) (u : Int) :
    ((2 * vIter (3^j) u - 1) - (2*u-1)) % (3^(j+1)) = (3 : Int)^j % (3^(j+1)) := by
  obtain ⟨s,hs⟩ := u_jump j u
  apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
  apply Int.emod_eq_zero_of_dvd
  refine ⟨-1+2*s, ?_⟩
  rw [Int.pow_succ]
  generalize (3 : Int)^j = b at *
  grind

/-- Equations over the integers impose exact division at every letter. -/
def runs : List Letter → Int → Int → Prop
  | [], u, y => u = y
  | A::w, u, y => ∃ a, 3*a = 2*u ∧ runs w a y
  | C::w, u, y => ∃ a, 3*a = 4*u - 1 ∧ runs w a y

theorem slope {u v y z : Int} {w : List Letter}
    (hu : runs w u y) (hv : runs w v z) :
    (3 : Int)^w.length * (z-y) = 2^(cost w) * (v-u) := by
  induction w generalizing u v with
  | nil => simp only [runs] at hu hv; simp [hu, hv, cost]
  | cons a w ih =>
    cases a
    · obtain ⟨p,hp,yp⟩ := hu
      obtain ⟨q,hq,zq⟩ := hv
      have := ih yp zq
      rw [List.length_cons, cost, Int.pow_succ, Int.pow_succ]
      grind
    · obtain ⟨p,hp,yp⟩ := hu
      obtain ⟨q,hq,zq⟩ := hv
      have := ih yp zq
      rw [List.length_cons, cost, Int.pow_succ, Int.pow_succ, Int.pow_succ]
      grind

theorem translated_run {u y : Int} {w : List Letter} (h : runs w u y) (t : Int) :
    runs w (u + 3^w.length * t) (y + 2^(cost w) * t) := by
  induction w generalizing u t with
  | nil => simp only [runs] at h; simp [h, runs, cost]
  | cons a w ih =>
    cases a
    · obtain ⟨p,hp,yp⟩ := h
      rw [List.length_cons, cost, Int.pow_succ, Int.pow_succ]
      refine ⟨p + 3^w.length * (2*t), by grind, ?_⟩
      rw [Int.mul_assoc ((2 : Int)^cost w)]
      exact ih yp (2*t)
    · obtain ⟨p,hp,yp⟩ := h
      rw [List.length_cons, cost, Int.pow_succ, Int.pow_succ, Int.pow_succ]
      refine ⟨p + 3^w.length * (4*t), by grind, ?_⟩
      rw [show (2 : Int)^cost w * 2 * 2 * t = 2^cost w * (4*t) by grind]
      exact ih yp (4*t)

/-- A legal pair of launches separated by 3^(d+j) clock ticks.
    In u-coordinates the leading digit change is the negative of the slope. -/
theorem daughter_jump (w : List Letter) (j : Nat) (u y z : Int)
    (hy : runs w u y) (hz : runs w (vIter (3^(w.length+j)) u) z) :
    ∃ a : Int, z-y = 3^j * (-sign w + 3*a) := by
  have he := slope hy hz
  obtain ⟨s,hs⟩ := u_jump (w.length+j) u
  rw [hs, Int.pow_add] at he
  have hm := Int.emod_eq_emod_iff_emod_sub_eq_zero.mp (orientation w)
  obtain ⟨t,ht⟩ := Int.dvd_of_emod_eq_zero hm
  refine ⟨2^cost w * s - t, ?_⟩
  apply Int.eq_of_mul_eq_mul_left (show (3 : Int)^w.length ≠ 0 from Int.pow_ne_zero (by decide))
  rw [he]
  grind

/-- Convert the two outputs to original odd coordinates x = 2u - 1. -/
theorem phase_lift (w : List Letter) (j : Nat) (u y z : Int)
    (hy : runs w u y) (hz : runs w (vIter (3^(w.length+j)) u) z) :
    ((2*z-1) - (2*y-1)) % (3^(j+1)) = (3^j * sign w) % (3^(j+1)) := by
  obtain ⟨a,ha⟩ := daughter_jump w j u y z hy hz
  apply Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
  apply Int.emod_eq_zero_of_dvd
  refine ⟨2*a-sign w, ?_⟩
  rw [Int.pow_succ]
  grind

/-- Given one legal launch, the aligned launch always exists with the
    prescribed next digit, in the original odd-number coordinate. -/
theorem launch_lift {w : List Letter} {u y : Int} (hy : runs w u y) (j : Nat) :
    ∃ z, runs w (vIter (3^(w.length+j)) u) z ∧
      ((2*z-1) - (2*y-1)) % (3^(j+1)) = (3^j * sign w) % (3^(j+1)) := by
  obtain ⟨s,hs⟩ := u_jump (w.length+j) u
  rw [Int.pow_add, Int.mul_assoc] at hs
  have hz := translated_run hy (3^j * (-1+3*s))
  rw [show u + 3^w.length * (3^j * (-1+3*s)) = vIter (3^(w.length+j)) u by omega] at hz
  exact ⟨_, hz, phase_lift w j u y _ hy hz⟩

theorem aa (u : Int) : (∃ y, runs [A,A] u y) ↔ u % 9 = 0 := by
  simp only [runs]
  constructor
  · rintro ⟨y,p,hp,q,hq,_⟩
    omega
  · intro h
    exact ⟨4*(u/9),6*(u/9),by omega,4*(u/9),by omega,rfl⟩

theorem ac (u : Int) : (∃ y, runs [A,C] u y) ↔ u % 9 = 6 := by
  simp only [runs]
  constructor
  · rintro ⟨y,p,hp,q,hq,_⟩
    omega
  · intro h
    exact ⟨5+8*(u/9),4+6*(u/9),by omega,5+8*(u/9),by omega,rfl⟩

theorem ca (u : Int) : (∃ y, runs [C,A] u y) ↔ u % 9 = 7 := by
  simp only [runs]
  constructor
  · rintro ⟨y,p,hp,q,hq,_⟩
    omega
  · intro h
    exact ⟨6+8*(u/9),9+12*(u/9),by omega,6+8*(u/9),by omega,rfl⟩

theorem cc (u : Int) : (∃ y, runs [C,C] u y) ↔ u % 9 = 1 := by
  simp only [runs]
  constructor
  · rintro ⟨y,p,hp,q,hq,_⟩
    omega
  · intro h
    exact ⟨1+16*(u/9),1+12*(u/9),by omega,1+16*(u/9),by omega,rfl⟩

theorem period (t : Nat) :
    vIter (t+9) 1 % 9 = vIter t 1 % 9 := by
  rw [v_compose]
  have h := u_jump 2 (vIter t 1)
  obtain ⟨s,hs⟩ := h
  change vIter 9 (vIter t 1) - vIter t 1 = 9 * (-1+3*s) at hs
  omega

theorem seats (t : Nat) :
    ((∃ y, runs [A,A] (vIter t 1) y) ↔ t % 9 = 4) ∧
    ((∃ y, runs [A,C] (vIter t 1) y) ↔ t % 9 = 7) ∧
    ((∃ y, runs [C,A] (vIter t 1) y) ↔ t % 9 = 3) ∧
    ((∃ y, runs [C,C] (vIter t 1) y) ↔ t % 9 = 0) := by
  rw [aa, ac, ca, cc]
  induction t using Nat.strongRecOn with
  | ind t ih =>
    by_cases h : t < 9
    · have h₀ : ∀ i : Fin 9,
          (vIter i.val 1 % 9 = 0 ↔ i.val % 9 = 4) ∧
          (vIter i.val 1 % 9 = 6 ↔ i.val % 9 = 7) ∧
          (vIter i.val 1 % 9 = 7 ↔ i.val % 9 = 3) ∧
          (vIter i.val 1 % 9 = 1 ↔ i.val % 9 = 0) := by decide
      exact h₀ ⟨t,h⟩
    · have hp := period (t-9)
      rw [show t-9+9=t by omega] at hp
      rw [hp, show t%9=(t-9)%9 by omega]
      exact ih (t-9) (by omega)

end Primorial.PhaseCube

#print axioms Primorial.PhaseCube.expenditure
#print axioms Primorial.PhaseCube.sign_cons
#print axioms Primorial.PhaseCube.sign_cases
#print axioms Primorial.PhaseCube.orientation
#print axioms Primorial.PhaseCube.edge
#print axioms Primorial.PhaseCube.words_count
#print axioms Primorial.PhaseCube.balanced
#print axioms Primorial.PhaseCube.v_compose
#print axioms Primorial.PhaseCube.v_linear
#print axioms Primorial.PhaseCube.four_lift
#print axioms Primorial.PhaseCube.u_jump
#print axioms Primorial.PhaseCube.x_jump
#print axioms Primorial.PhaseCube.slope
#print axioms Primorial.PhaseCube.translated_run
#print axioms Primorial.PhaseCube.daughter_jump
#print axioms Primorial.PhaseCube.phase_lift
#print axioms Primorial.PhaseCube.launch_lift
#print axioms Primorial.PhaseCube.aa
#print axioms Primorial.PhaseCube.ac
#print axioms Primorial.PhaseCube.ca
#print axioms Primorial.PhaseCube.cc
#print axioms Primorial.PhaseCube.period
#print axioms Primorial.PhaseCube.seats
