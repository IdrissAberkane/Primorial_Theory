import Std

/-! CH08. A finite product in cleared form. Each pair (a,b) represents a
factor a/b. The i-th contribution uses all earlier numerators and all
later denominators. No division or subtraction is needed in telescope. -/

namespace Primorial.BandError

abbrev Factor := Nat × Nat

def num : List Factor → Nat
  | [] => 1
  | f :: fs => f.1 * num fs

def den : List Factor → Nat
  | [] => 1
  | f :: fs => f.2 * den fs

def extra : List Factor → Nat
  | [] => 0
  | f :: fs => (f.1 - f.2) * den fs + f.1 * extra fs

theorem telescope (fs : List Factor) (h : ∀ f ∈ fs, f.2 ≤ f.1) :
    num fs = den fs + extra fs := by
  induction fs with
  | nil => simp [num, den, extra]
  | cons f fs ih =>
    have first := h f (by simp)
    have rest := ih (fun a ha => h a (by simp [ha]))
    rw [num, den, extra, rest]
    have eq := congrArg (· * den fs) (Nat.sub_add_cancel first)
    grind

theorem append_num (l r : List Factor) :
    num (l ++ r) = num l * num r := by
  induction l with
  | nil => simp [num]
  | cons a l ih => simp [num, ih, Nat.mul_assoc]

theorem append_den (l r : List Factor) :
    den (l ++ r) = den l * den r := by
  induction l with
  | nil => simp [den]
  | cons a l ih => simp [den, ih, Nat.mul_assoc]

theorem split_extra (l r : List Factor) :
    extra (l ++ r) = extra l * den r + num l * extra r := by
  induction l with
  | nil => simp [extra, num]
  | cons a l ih =>
    rw [List.cons_append, extra, extra, num, append_den, ih]
    grind

theorem next_term (l : List Factor) (a b : Nat) :
    extra (l ++ [(a,b)]) = extra l * b + num l * (a-b) := by
  rw [split_extra]
  simp [extra, den]

/- Physical variable Z = 3x+1. A or C sends Z to h(Z-1)/3.
   The parameter j counts vertical moves and i counts earlier X moves. -/

inductive Reach : Nat → Nat → Nat → Prop
  | root : Reach 0 0 4
  | move {i j Z} : Reach i j Z → Reach i (j+1) (4*Z)
  | hit {i j Z Y h} : Reach i j Z → (h = 2 ∨ h = 4) →
      4 ≤ Y → 3*Y = h*(Z-1) → Reach (i+1) j Y

theorem acv (x y h : Nat) (he : h*x = 3*y + 1) :
    3*(3*y+1) = h*((3*x+1)-1) := by
  rw [← he, Nat.add_sub_cancel]
  grind

theorem launch_bound {i j Z : Nat} (h : Reach i j Z) :
    4 ≤ Z ∧ 4^(j+1) ≤ 2^i * Z := by
  induction h with
  | root => decide
  | @move i j Z _ ih =>
    rw [Nat.pow_succ 4 (j+1)]
    exact ⟨by omega, by have := Nat.mul_le_mul_right 4 ih.2; grind⟩
  | @hit i j Z Y h _ hh hY he ih =>
    have hz : Z ≤ 2*Y := by rcases hh with rfl | rfl <;> omega
    refine ⟨hY, Nat.le_trans ih.2 ?_⟩
    rw [Nat.pow_succ, Nat.mul_assoc]
    exact Nat.mul_le_mul_left _ hz

theorem power_gap (z m : Nat) (hz : 1 ≤ z) :
    z * z^m ≤ z * (z-1)^m + m * z^m := by
  induction m with
  | zero => simp
  | succ m ih =>
    have h := Nat.mul_le_mul_right (z-1) ih
    have h' := Nat.mul_le_mul_left (m*z^m) (Nat.sub_le z 1)
    have e : z-1+1 = z := by omega
    have e' := congrArg (fun t => z*z^m*t) e
    rw [Nat.pow_succ, Nat.pow_succ]
    grind

theorem factor_gap {a b z m : Nat} (hz : 2 ≤ z) (hab : b ≤ a)
    (ht : a*(z-1)^m ≤ b*z^m) : z*(a-b) ≤ m*a := by
  have hp := Nat.mul_le_mul_left a (power_gap z m (by omega))
  have hq := Nat.mul_le_mul_left z ht
  have he := congrArg (fun t => z^m * z * t) (Nat.sub_add_cancel hab)
  apply Nat.le_of_mul_le_mul_left _ (Nat.pow_pos (n := m) (show 0 < z by omega))
  grind

theorem factor_upper {a b z m : Nat} (hz : 2 ≤ z)
    (ht : a*(z-1)^m ≤ b*z^m) : a ≤ 2^m*b := by
  have h := Nat.mul_le_mul_left b (Nat.pow_le_pow_left (show z ≤ 2*(z-1) by omega) m)
  rw [Nat.mul_pow] at h
  apply Nat.le_of_mul_le_mul_left _ (Nat.pow_pos (n := m) (show 0 < z-1 by omega))
  grind

theorem product_upper (l : List Factor) (M : Nat) (h : ∀ f ∈ l, f.1 ≤ M*f.2) :
    num l ≤ M^l.length * den l := by
  induction l with
  | nil => simp [num, den]
  | cons f l ih =>
    have hp := ih (fun a ha => h a (by simp [ha]))
    have hq := Nat.mul_le_mul (h f (by simp)) hp
    rw [List.length_cons, Nat.pow_succ, num, den]
    grind

theorem prefix_size (l : List Factor) {j z a b m : Nat} (h : Reach l.length j z)
    (hu : ∀ f ∈ l, f.1 ≤ 2^m*f.2) (hab : b ≤ a)
    (ht : a*(z-1)^m ≤ b*z^m) :
    4^(j+1) * (num l * (a-b)) ≤
      2^l.length * m * (2^m)^(l.length+1) * (den l*b) := by
  obtain ⟨hz,hl⟩ := launch_bound h
  have h1 := Nat.mul_le_mul_right (num l * (a-b)) hl
  have h2 := Nat.mul_le_mul_left (2^l.length * num l) (factor_gap (by omega) hab ht)
  have h3 := Nat.mul_le_mul_left (2^l.length * m)
    (Nat.mul_le_mul (product_upper l _ hu) (factor_upper (by omega) ht))
  rw [Nat.pow_succ (2^m)]
  grind

/- The common weight before correction depends on n-2v. For a finite
prefix cutoff, every signed suffix count can advance by its period. -/

theorem homothety (n e v P : Nat) :
    2^(n+2*P) * (2^e * 4^v) = 2^n * (2^e * 4^(v+P)) := by
  rw [Nat.pow_add, Nat.pow_mul, Nat.pow_add]
  rw [show (2:Nat)^2 = 4 by decide]
  grind

theorem equal_increments (a b c d : Int) :
    a - b = c - d ↔ a - c = b - d := by omega

def truncated (jobs : List Nat) (w : Nat → Int) (D : Nat → Nat → Int) (v : Nat) :=
  (jobs.map (fun j => w j * D j (v-j))).sum

theorem cycle (jobs : List Nat) (w : Nat → Int) (D : Nat → Nat → Int)
    {P H L v : Nat} (h : ∀ j ∈ jobs, j ≤ L) (hv : L + H ≤ v)
    (period : ∀ j ∈ jobs, ∀ t ≥ H, D j (t+P) = D j t) :
    truncated jobs w D (v+P) = truncated jobs w D v := by
  unfold truncated
  apply congrArg List.sum
  apply List.map_inj_left.mpr
  intro j hj
  have := h j hj
  rw [show v+P-j = v-j+P by omega, period j hj (v-j) (by omega)]

theorem trit_range (a b c : Int) (h₁ : a ≤ b) (h₂ : b ≤ c) :
    let N := a+b+c
    (3*a-N).natAbs + (3*b-N).natAbs + (3*c-N).natAbs ≤ 4*(c-a).natAbs := by
  omega

end Primorial.BandError

#print axioms Primorial.BandError.telescope
#print axioms Primorial.BandError.append_num
#print axioms Primorial.BandError.append_den
#print axioms Primorial.BandError.split_extra
#print axioms Primorial.BandError.next_term
#print axioms Primorial.BandError.acv
#print axioms Primorial.BandError.launch_bound
#print axioms Primorial.BandError.power_gap
#print axioms Primorial.BandError.factor_gap
#print axioms Primorial.BandError.factor_upper
#print axioms Primorial.BandError.product_upper
#print axioms Primorial.BandError.prefix_size
#print axioms Primorial.BandError.homothety
#print axioms Primorial.BandError.equal_increments
#print axioms Primorial.BandError.cycle
#print axioms Primorial.BandError.trit_range
