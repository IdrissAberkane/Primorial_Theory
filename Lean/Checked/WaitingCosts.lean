import Std

/-! CH09. The common-packet recurrence, its comparison principle
and the two-denominator example on the positive integers. -/
namespace Primorial.WaitingCosts

theorem packet_split (d D j p L : Nat) (h : D * p = L) :
    d + D * j = d + D * (j % p) + L * (j / p) := by
  rw [← h, Nat.add_assoc, Nat.mul_assoc, ← Nat.mul_add, Nat.mod_add_div]

theorem wait_read (D a j k : Nat) (h : 0 < D)
    (w : a + D * j = a + D * k) : j = k := by
  exact Nat.eq_of_mul_eq_mul_left h (Nat.add_left_cancel w)

theorem one_charge (L d D j p : Nat) (h : D * p = L) :
    d + D * (j + p) = (d + D * j) + L := by
  rw [Nat.mul_add, h, Nat.add_assoc]

/-- A list of lags retains multiplicities. Only lags ≤ n are used. -/
def conv (q : Nat) (a : Nat → Nat) (n : Nat) : List Nat → Nat
  | [] => 0
  | t :: ts => a (n - t) * q^t + conv q a n ts

def grow (C p n : Nat) := C * p^n
def lift (C q : Nat) (a : Nat → Nat) (n : Nat) := C * a n * q^n

theorem conv_mono (q n : Nat) (a b : Nat → Nat) (ts : List Nat)
    (h : ∀ t ∈ ts, a (n - t) ≤ b (n - t)) :
    conv q a n ts ≤ conv q b n ts := by
  induction ts with
  | nil => exact Nat.le_refl _
  | cons t ts ih =>
    rw [conv, conv]
    exact Nat.add_le_add (Nat.mul_le_mul_right _ (h t (by simp)))
      (ih fun i hi => h i (by simp [hi]))

theorem propagate {M q : Nat} {ts : List Nat} {a b : Nat → Nat}
    (lags : ∀ t ∈ ts, 0 < t ∧ t ≤ M)
    (base : ∀ n, n < M → a n ≤ b n)
    (lo : ∀ n, M ≤ n → a n ≤ conv q a n ts)
    (hi : ∀ n, M ≤ n → conv q b n ts ≤ b n) :
    ∀ n, a n ≤ b n := by
  intro n
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : n < M
    · exact base n h
    · have h' := Nat.le_of_not_gt h
      apply Nat.le_trans (lo n h')
      apply Nat.le_trans _ (hi n h')
      refine conv_mono _ _ _ _ _ ?_
      intro t ht
      have := lags t ht
      exact ih (n - t) (by omega)

theorem lift_conv (C q n : Nat) (ts : List Nat) (a : Nat → Nat)
    (h : ∀ t ∈ ts, t ≤ n) :
    conv q (lift C q a) n ts = C * conv 1 a n ts * q^n := by
  induction ts with
  | nil => simp [conv]
  | cons t ts ih =>
    have ht := h t (by simp)
    rw [conv, conv, ih (fun i hi => h i (by simp [hi])), Nat.one_pow, Nat.mul_one,
      Nat.mul_add, Nat.add_mul, lift, Nat.mul_assoc (C * a (n - t)),
      ← Nat.pow_add, Nat.sub_add_cancel ht]

theorem grow_conv (p q n M : Nat) (ts : List Nat)
    (h : ∀ t ∈ ts, t ≤ M) (hM : M ≤ n) :
    conv q (grow 1 p) n ts = p^(n-M) * conv q (grow 1 p) M ts := by
  induction ts with
  | nil => simp [conv]
  | cons t ts ih =>
    have ht := h t (by simp)
    rw [conv, conv, ih (fun i hi => h i (by simp [hi]))]
    simp only [grow, Nat.one_mul, Nat.mul_add, ← Nat.mul_assoc, ← Nat.pow_add]
    rw [show n-M+(M-t) = n-t by omega]

theorem lifted_solution {M : Nat} {ts : List Nat} {a : Nat → Nat}
    (lags : ∀ t ∈ ts, 0 < t ∧ t ≤ M)
    (recurs : ∀ n, M ≤ n → a n = conv 1 a n ts)
    (C q n : Nat) (hn : M ≤ n) :
    lift C q a n = conv q (lift C q a) n ts := by
  rw [lift_conv C q n ts a (fun t ht => Nat.le_trans (lags t ht).2 hn),
      ← recurs n hn]
  rfl

theorem rational_lower {M p q C : Nat} {ts : List Nat} {a : Nat → Nat}
    (lags : ∀ t ∈ ts, 0 < t ∧ t ≤ M)
    (recurs : ∀ n, M ≤ n → a n = conv 1 a n ts)
    (base : ∀ n, n < M → p^n ≤ C * a n * q^n)
    (poly : p^M ≤ conv q (grow 1 p) M ts) :
    ∀ n, p^n ≤ C * a n * q^n := by
  suffices hh : ∀ n, grow 1 p n ≤ lift C q a n by
    simpa [grow, lift] using hh
  apply propagate (q := q) lags
  · simpa [grow, lift] using base
  · intro n hn
    rw [grow_conv p q n M ts (fun t ht => (lags t ht).2) hn, grow, Nat.one_mul]
    apply Nat.le_trans _ (Nat.mul_le_mul_left (p^(n-M)) poly)
    rw [← Nat.pow_add, Nat.sub_add_cancel hn]
    exact Nat.le_refl _
  · intro n hn
    exact Nat.le_of_eq (lifted_solution lags recurs C q n hn).symm

theorem rational_upper {M p q : Nat} {ts : List Nat} {a : Nat → Nat}
    (lags : ∀ t ∈ ts, 0 < t ∧ t ≤ M)
    (recurs : ∀ n, M ≤ n → a n = conv 1 a n ts)
    (base : ∀ n, n < M → a n * q^n ≤ p^n)
    (poly : conv q (grow 1 p) M ts ≤ p^M) :
    ∀ n, a n * q^n ≤ p^n := by
  suffices hh : ∀ n, lift 1 q a n ≤ grow 1 p n by
    simpa [grow, lift] using hh
  apply propagate (q := q) lags
  · simpa [grow, lift] using base
  · intro n hn
    exact Nat.le_of_eq (lifted_solution lags recurs 1 q n hn)
  · intro n hn
    rw [grow_conv p q n M ts (fun t ht => (lags t ht).2) hn, grow, Nat.one_mul]
    apply Nat.le_trans (Nat.mul_le_mul_left (p^(n-M)) poly)
    rw [← Nat.pow_add, Nat.sub_add_cancel hn]
    exact Nat.le_refl _

def mixed : List Nat := [15, 2, 5, 8, 11, 14, 4, 9, 14]
def seed : List Nat := [1, 1, 2, 2, 4, 5, 8, 10, 16, 22, 33, 46, 67, 96, 140]

theorem bracket :
    1440899^15 < conv 1000000 (grow 1 1440899) 15 mixed ∧
    conv 1000000 (grow 1 1440900) 15 mixed < 1440900^15 := by decide

def partialSum (n : Nat) : List Nat → Nat
  | [] => 0
  | t :: ts => (if t ≤ n then seed[n-t]! else 0) + partialSum n ts

theorem initial_counts :
    ∀ n : Fin 15, seed[n.val]! = 1 + partialSum n.val mixed := by decide

theorem initial_bracket :
    ∀ n : Fin 15, 1440900^n.val ≤ 2 * seed[n.val]! * 1000000^n.val ∧
      seed[n.val]! * 1000000^n.val ≤ 1440899^n.val := by decide

theorem first_bounds :
    ∀ n : Fin 15, 1440899^n.val ≤ 2 * seed[n.val]! * 1000000^n.val ∧
      seed[n.val]! * 1000000^n.val ≤ 1440900^n.val := by decide

theorem mixed_bounds {a : Nat → Nat}
    (base : ∀ n, n < 15 → a n = seed[n]!)
    (recurs : ∀ n, 15 ≤ n → a n = conv 1 a n mixed) (n : Nat) :
    1440899^n ≤ 2 * a n * 1000000^n ∧ a n * 1000000^n ≤ 1440900^n := by
  have lags : ∀ t ∈ mixed, 0 < t ∧ t ≤ 15 := by decide
  constructor
  · apply rational_lower lags recurs _ (Nat.le_of_lt bracket.1)
    intro k hk
    rw [base k hk]
    exact (first_bounds ⟨k, hk⟩).1
  · apply rational_upper lags recurs _ (Nat.le_of_lt bracket.2)
    intro k hk
    rw [base k hk]
    exact (first_bounds ⟨k, hk⟩).2

inductive Letter where | V | X | Y
open Letter

def denom : Letter → Nat
  | V => 1
  | X => 3
  | Y => 5

def Step (b : Letter) (u y : Nat) : Prop := 16 * u = denom b * y + 1

theorem parent_unique {i j : Letter} {u w y : Nat}
    (h : Step i u y) (k : Step j w y) : i = j ∧ u = w := by
  cases i <;> cases j <;> simp [Step, denom] at * <;> omega

theorem expand {i : Letter} {u y : Nat} (h : Step i u y) : u < y := by
  cases i <;> simp [Step, denom] at h <;> omega

/-- Lists in this relation put the last executed action first. -/
inductive Path (r : Nat) : List Letter → Nat → Prop
  | root : Path r [] r
  | follow {w : List Letter} {u y : Nat} {i : Letter} :
      Path r w u → Step i u y → Path r (i :: w) y

theorem path_grows {r y : Nat} {w : List Letter} (h : Path r w y) : r ≤ y := by
  induction h with
  | root => exact Nat.le_refl _
  | follow _ step ih => exact Nat.le_trans ih (Nat.le_of_lt (expand step))

theorem addresses {r y : Nat} {v w : List Letter}
    (h : Path r v y) (k : Path r w y) : v = w := by
  induction h generalizing w with
  | root =>
    cases k with
    | root => rfl
    | follow hp step => have := path_grows hp; have := expand step; omega
  | follow hp step ih =>
    cases k with
    | root => have := path_grows hp; have := expand step; omega
    | follow hp' step' =>
      obtain ⟨rfl, rfl⟩ := parent_unique step step'
      rw [ih hp']

#print axioms packet_split
#print axioms propagate
#print axioms initial_counts
#print axioms initial_bracket
#print axioms mixed_bounds
#print axioms addresses
#print axioms bracket
#print axioms parent_unique
end Primorial.WaitingCosts
