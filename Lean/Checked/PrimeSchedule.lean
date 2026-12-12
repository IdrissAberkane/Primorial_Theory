import Std

/-! Finite algebra for the entropy balances in Chapter 10.
    Natural numbers model cleared nonnegative weights. The real entropy
    and Fourier arguments are given in the manuscript. -/
namespace Primorial.PrimeSchedule

theorem gain_drop (whole afterI afterJ both : Int) :
    (whole - afterI) - (afterJ - both) = whole + both - afterI - afterJ := by
  omega

theorem telescope (a b c : Int) : a - b + (b - c) = a - c := by omega

def charge (c : Nat → Nat) : List Nat → Nat
  | [] => 0
  | i :: is => c i + charge c is

theorem collect (w c : Nat → Nat) (m : Nat) (is : List Nat)
    (bound : ∀ i ∈ is, w i ≤ m) :
    charge (fun i => w i * c i) is ≤ m * charge c is := by
  induction is with
  | nil => simp [charge]
  | cons i is ih =>
    simp only [charge, Nat.mul_add]
    exact Nat.add_le_add (Nat.mul_le_mul_right _ (bound i (by simp)))
      (ih (fun j hj => bound j (by simp [hj])))

theorem hidden (pooled recorded info cap : Nat)
    (split : pooled + info = recorded) (bound : recorded ≤ cap) :
    pooled ≤ cap ∧ (pooled = recorded ↔ info = 0) := by omega

theorem chord (a b x y : Nat) (h : b * x ≤ a * y) :
    (a + b) * x ≤ a * (x + y) := by
  rw [Nat.add_mul, Nat.mul_add]
  exact Nat.add_le_add_left h _

theorem support_bound (j d n : Nat) (hd : d ≤ j) (hj : j ≤ n) :
    (j - d) + (n - j) = n - d := by omega

theorem survivor (active n : Nat) (h : active ≤ n) :
    n - active + active = n := by omega

theorem mode_power (a t : Nat) : a^t * a^t = a^(2*t) := by
  rw [← Nat.pow_add, Nat.two_mul]

theorem powers_drop (a b t : Nat) (h : a ≤ b) :
    a^(2*t) ≤ b^(2*t) := Nat.pow_le_pow_left h _

theorem four_axis (t : Nat) : 2^t * 2^t = 4^t := by
  rw [← Nat.mul_pow]

theorem contraction_split (b c q r d : Nat) (h : b = c*q + r) :
    b*d - c*(q*d) = r*d := by
  rw [h, Nat.add_mul, Nat.mul_assoc]
  omega

theorem signed_row (b : Nat) (h : 0 < b) :
    (b-1)^2 + (b+1)^2 + b^2 = 3*b^2 + 2 := by
  cases b with
  | zero => omega
  | succ b =>
    simp only [Nat.succ_sub_one]
    grind

theorem phase_mass (x : Nat) : 3*(4*x+1)+1 = 4*(3*x+1) := by omega

def iterate (V : Nat → Nat) (x : Nat) : Nat → Nat
  | 0 => x
  | n+1 => V (iterate V x n)

theorem phase_iter (x : Nat) (V : Nat → Nat)
    (hv : ∀ a, 3 * V a + 1 = 4*(3*a+1)) (n : Nat) :
    3*iterate V x n+1 = 4^n*(3*x+1) := by
  induction n with
  | zero => simp [iterate]
  | succ n ih =>
    rw [iterate, hv, ih, Nat.pow_succ]
    simp only [Nat.mul_left_comm, Nat.mul_comm]

end Primorial.PrimeSchedule
#print axioms Primorial.PrimeSchedule.gain_drop
#print axioms Primorial.PrimeSchedule.telescope
#print axioms Primorial.PrimeSchedule.collect
#print axioms Primorial.PrimeSchedule.hidden
#print axioms Primorial.PrimeSchedule.chord
#print axioms Primorial.PrimeSchedule.support_bound
#print axioms Primorial.PrimeSchedule.survivor
#print axioms Primorial.PrimeSchedule.mode_power
#print axioms Primorial.PrimeSchedule.powers_drop
#print axioms Primorial.PrimeSchedule.four_axis
#print axioms Primorial.PrimeSchedule.contraction_split
#print axioms Primorial.PrimeSchedule.signed_row
#print axioms Primorial.PrimeSchedule.phase_mass
#print axioms Primorial.PrimeSchedule.phase_iter
