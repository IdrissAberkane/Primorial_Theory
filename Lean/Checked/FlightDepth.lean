import Std

/-! Chapter 9. Quotient transport, multiplication of continuations, and
an upper bound on the number of short horizontal flights. -/
namespace Primorial.FlightDepth

theorem layer (q m x y e z n : Nat) (hq : 0 < q)
    (h₁ : q*y + z = e*x) (h₂ : q*m + z = e*(x+q*n)) :
    m = y + e*n := by
  apply Nat.eq_of_mul_eq_mul_left hq
  grind

theorem first_layer (q x y e z : Nat) (hx : x ≤ q) (hq : 0 < q)
    (h : q*y + z = e*x) : y ≤ e := by
  apply Nat.le_of_mul_le_mul_left _ hq
  have := Nat.mul_le_mul_left e hx
  rw [Nat.mul_comm e q] at this
  omega

theorem depth_split (v j : Nat) (hv : 11 ≤ v) (hj : j ≤ 9) :
    3*v-4 = 3*j + (3*(v-j)-4) ∧ 2 ≤ v-j := by omega

theorem double_step (v j : Nat) (hv : 11 ≤ v) (hj : j ≤ 9) :
    2^((v-2)/9) ≤ 2 * 2^((v-j-2)/9) := by
  rw [Nat.mul_comm, ← Nat.pow_succ]
  apply Nat.pow_le_pow_right (by decide)
  omega

theorem branch_count (f : Nat → Nat)
    (start : ∀ v, 2 ≤ v → v ≤ 10 → 1 ≤ f v)
    (split : ∀ v, 11 ≤ v → ∃ j, 1 ≤ j ∧ j ≤ 9 ∧ 2*f (v-j) ≤ f v)
    (v : Nat) (hv : 2 ≤ v) : 2^((v-2)/9) ≤ f v := by
  induction v using Nat.strongRecOn with
  | ind v ih =>
    by_cases small : v ≤ 10
    · rw [show (v-2)/9 = 0 by omega, Nat.pow_zero]
      exact start v hv small
    obtain ⟨j,hj,hj',h⟩ := split v (by omega)
    exact Nat.le_trans (double_step v j (by omega) hj')
      (Nat.le_trans (Nat.mul_le_mul_left _ (ih (v-j) (by omega) (by omega))) h)

theorem from27 (v : Nat) (hv : 10 ≤ v) :
    40 + (3*(v-8)-4) = 3*v+12 ∧ (v-8-2)/9 = (v-10)/9 := by omega

theorem short_rate : 2^4 * 43^5 * 10^4 < 29^4 * 32^5 := by decide

inductive Cut (V X : Nat → Nat) (legal : Nat → Prop) :
    Nat → Nat → Nat → Nat → Prop where
  | empty (x v k) : Cut V X legal x v k 0
  | stop (x v k) : Cut V X legal x v k 1
  | up {x v k a} (s : Cut V X legal (V x) v k a) :
      Cut V X legal x (v+1) k a
  | across {x v k b} (ok : legal x) (t : Cut V X legal (X x) v k b) :
      Cut V X legal x v (k+1) b
  | split {x v k a b} (ok : legal x)
      (s : Cut V X legal (V x) v (k+1) a)
      (t : Cut V X legal (X x) (v+1) k b) :
      Cut V X legal x (v+1) (k+1) (a+b)

theorem cut_bound {f V X : Nat → Nat} {legal : Nat → Prop}
    (uf : ∀ x, f (V x) ≤ 2*f x)
    (bf : ∀ x, legal x → 43*f (V x) + 64*f (X x) ≤ 86*f x)
    {m : Nat} (low : ∀ x, m ≤ f x)
    {x v k n : Nat} (h : Cut V X legal x v k n) :
    n*32^k*m ≤ f x * 2^v * 43^k := by
  induction h with
  | empty => simp
  | stop x v k =>
    rw [Nat.one_mul, Nat.mul_comm]
    have hb := Nat.le_trans (low x) (Nat.le_mul_of_pos_right (f x) (Nat.pow_pos (by decide : 0 < 2) (n:=v)))
    exact Nat.mul_le_mul hb (Nat.pow_le_pow_left (by decide : 32 ≤ 43) k)
  | @up x v k a _ ih =>
    have := Nat.mul_le_mul_right (43^k) (Nat.mul_le_mul_right (2^v) (uf x))
    rw [Nat.pow_succ]
    grind
  | @across x v k b ok _ ih =>
    have h₁ : 32*f (X x) ≤ 43*f x := by have := bf x ok; omega
    have := Nat.mul_le_mul_right (43^k) (Nat.mul_le_mul_right (2^v) h₁)
    have := Nat.mul_le_mul_left 32 ih
    rw [Nat.pow_succ, Nat.pow_succ 43]
    grind
  | @split x v k a b ok _ _ iha ihb =>
    have h₁ := Nat.mul_le_mul_right (43^k) (Nat.mul_le_mul_right (2^v) (bf x ok))
    have h₂ := Nat.mul_le_mul_left 32 ihb
    rw [Nat.pow_succ 43] at iha
    rw [Nat.pow_succ 2] at h₂
    rw [Nat.pow_succ 2, Nat.pow_succ 43]
    have h₃ := Nat.add_le_add iha h₂
    rw [Nat.pow_succ 32] at h₃ ⊢
    grind

end Primorial.FlightDepth
#print axioms Primorial.FlightDepth.layer
#print axioms Primorial.FlightDepth.first_layer
#print axioms Primorial.FlightDepth.depth_split
#print axioms Primorial.FlightDepth.double_step
#print axioms Primorial.FlightDepth.branch_count
#print axioms Primorial.FlightDepth.from27
#print axioms Primorial.FlightDepth.short_rate
#print axioms Primorial.FlightDepth.cut_bound

namespace Primorial.FlightDepth

theorem spare (v j e : Nat) (he : e + 1 ≤ (v-2)/9) (hj : j ≤ 9) :
    2 ≤ v-j ∧ e ≤ (v-j-2)/9 ∧
    3*v-4+(e+1) = (3*j+1) + (3*(v-j)-4+e) := by omega

theorem packed (b v t K d k : Nat) (hv : t+b ≤ v)
    (hk : 3*b+16+d+k ≤ K) :
    b+(v-b-t)+t = v ∧
    (3*b+16+(K-d-k-16-3*b))+d+k = K := by omega

theorem fixed_run (s : Nat) (hs : 5 ≤ s) :
    40 + 13 + (3*(s-3)-4) = 3*(s+8)+16 ∧
    1+(s-3-2)/9 = (s+4)/9 := by omega

end Primorial.FlightDepth
#print axioms Primorial.FlightDepth.spare
#print axioms Primorial.FlightDepth.packed
#print axioms Primorial.FlightDepth.fixed_run
