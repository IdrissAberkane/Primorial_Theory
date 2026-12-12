import Std

/-! CH09. Prefix-free cuts, product witnesses and the growth certificate. -/
namespace Primorial.VerticalCuts

variable {α : Type} [DecidableEq α]

def Cut (v : α) (j : Nat) (w : List α) : Prop :=
  w.count v = j ∧ (w = [] ∨ ∃ l, w = l ++ [v])

theorem strip {v : α} {x y : List α} {j : Nat}
    (a : Cut v j x) (b : Cut v j (x ++ y)) : y = [] := by
  have h := b.1
  rw [List.count_append, a.1] at h
  have no : v ∉ y := List.count_eq_zero.mp (by omega)
  rcases b.2 with he | ⟨l,he⟩
  · simp at he
    exact he.2
  rcases List.append_eq_append_iff.mp he with ⟨s,_,hy⟩|⟨s,_,hy⟩
  · simp [hy] at no
  · have hl := congrArg List.length hy
    simp at hl
    by_cases hz : y.length = 0
    · exact List.length_eq_zero_iff.mp hz
    have hs : s = [] := List.length_eq_zero_iff.mp (by omega)
    simp [hs] at hy
    simp [← hy] at no

theorem recover {v : α} {x y a b : List α} {j : Nat}
    (hx : Cut v j x) (hy : Cut v j y) (h : x ++ a = y ++ b) :
    x = y ∧ a = b := by
  rcases List.append_eq_append_iff.mp h with ⟨s,rfl,ha⟩ | ⟨s,rfl,hb⟩
  · have := strip hx hy
    simp [this] at ha ⊢
    exact ha
  · have := strip hy hx
    simp [this] at hb ⊢
    exact hb.symm

theorem appendCut (v : α) {j : Nat} {w : List α} (hw : Cut v j w)
    (l : List α) (hl : v ∉ l) : Cut v (j+1) (w ++ l ++ [v]) := by
  constructor
  · simp [List.count_append, hw.1, List.count_eq_zero.mpr hl]
  · exact Or.inr ⟨_,rfl⟩

theorem splitBirth (n q b : Nat) (hq : 0 < q) (hb : b < q) :
    (n*q+b)/q = n ∧ (n*q+b)%q = b := by
  rw [Nat.add_comm, Nat.add_mul_div_right _ _ hq, Nat.div_eq_of_lt hb]
  simp [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hb]

theorem budget (j m q : Nat) (hq : 0 < q) :
    1+j+(m+1)*(3*q-2) = 1+j+m*(3*q-2)+(3*q-2) ∧ 0 < 3*q-2 := by
  rw [Nat.succ_mul, Nat.add_assoc]
  omega

theorem joint_card (N q m : Nat) : N*q^(m+1) = N*q^m*q := by
  rw [Nat.pow_succ, Nat.mul_assoc]

theorem fibres (N q r s : Nat) :
    q^r * (N*q^s) = N*q^(r+s) := by
  rw [Nat.pow_add, Nat.mul_left_comm]

theorem terminal_reserve (m q i j : Nat) (hi : i ≤ m) (hj : j ≤ 3^m*q-1) :
    i+j ≤ m+(3^m*q-1) := Nat.add_le_add hi hj

def Super (M : Nat → Nat) : Prop :=
  ∀ i j, M i * M j ≤ M (i+j)

theorem powers {M : Nat → Nat} (h : Super M) (h0 : M 0 = 1)
    (j k : Nat) : (M j)^k ≤ M (k*j) := by
  induction k with
  | zero => simp [h0]
  | succ k ih =>
    rw [Nat.pow_succ, Nat.succ_mul]
    exact Nat.le_trans (Nat.mul_le_mul_right _ ih) (h (k*j) j)

theorem block_floor {M : Nat → Nat} (h : Super M) (h0 : M 0 = 1)
    (h1 : ∀ i, 1 ≤ M i) (j k r : Nat) :
    (M j)^k ≤ M (k*j+r) := by
  have t := Nat.mul_le_mul (powers h h0 j k) (h1 r)
  rw [Nat.mul_one] at t
  exact Nat.le_trans t (h _ _)

-- Scaled finite transform. The weight of the last row is handled separately.
def poly (a b : Nat) (F : Nat → Nat) : Nat → Nat
 | 0 => 0
 | n+1 => a^n * F 0 + b * poly a b (fun i => F (i+1)) n

theorem telescope (a b : Nat) (F : Nat → Nat) (n : Nat) :
    a * poly a b F n + b^n * F n =
    b * poly a b (fun i => F (i+1)) n + a^n * F 0 := by
  induction n generalizing F with
  | zero => simp [poly]
  | succ n ih =>
    have h := congrArg (b * ·) (ih (fun i => F (i+1)))
    simp only [poly, Nat.pow_succ, Nat.mul_add, Nat.mul_assoc, Nat.mul_left_comm,
      Nat.mul_comm] at h ⊢
    omega

theorem subweight (a b : Nat) (F : Nat → Nat) (n : Nat)
    (h : a^n * F 0 ≤ b^n * F n) :
    a * poly a b F n ≤ b * poly a b (fun i => F (i+1)) n := by
  have := telescope a b F n
  omega

theorem transfer (a b x y X Y : Nat) (hv : a*x ≤ b*y)
    (hx : y ≤ X) : a*x + Y ≤ b*X + Y := by
  have := Nat.mul_le_mul_left b hx
  omega

theorem ceiling_three (a b t : Nat) (ht : 0 < t)
    (h : a * (3*t) ≤ b * (3*t) + a * (2*t)) : a ≤ 3*b := by
  have e : a*t ≤ (3*b)*t := by
    rw [Nat.mul_assoc]
    rw [← Nat.mul_assoc a, ← Nat.mul_assoc b, ← Nat.mul_assoc a,
      Nat.mul_comm a 3, Nat.mul_comm b 3, Nat.mul_comm a 2,
      Nat.mul_assoc, Nat.mul_assoc, Nat.mul_assoc] at h
    omega
  exact Nat.le_of_mul_le_mul_right e ht

theorem example_lower :
    256480788 * (46512 * 10^20) < 6740 * 29^20 ∧
    6740 * 29^20 ≤ 256480789 * (46512 * 10^20) := by decide

end Primorial.VerticalCuts

#print axioms Primorial.VerticalCuts.strip
#print axioms Primorial.VerticalCuts.recover
#print axioms Primorial.VerticalCuts.appendCut
#print axioms Primorial.VerticalCuts.splitBirth
#print axioms Primorial.VerticalCuts.budget
#print axioms Primorial.VerticalCuts.joint_card
#print axioms Primorial.VerticalCuts.fibres
#print axioms Primorial.VerticalCuts.terminal_reserve
#print axioms Primorial.VerticalCuts.powers
#print axioms Primorial.VerticalCuts.block_floor
#print axioms Primorial.VerticalCuts.telescope
#print axioms Primorial.VerticalCuts.subweight
#print axioms Primorial.VerticalCuts.transfer
#print axioms Primorial.VerticalCuts.ceiling_three
#print axioms Primorial.VerticalCuts.example_lower
