import Std

/-! CH15.5. ACV in the positive half-coordinate. -/
namespace Primorial.BinaryPolarization

theorem box_upper (s v m : Int) (h : s ≤ v + 3*m) (g : 0 ≤ m) :
    s - v ≤ 4*m := by omega

theorem suffix_lower (T R v s m : Int) (spend : v ≤ s + 2*m)
    (loss : T-v ≤ R) : T-s-2*m ≤ R := by omega

theorem suffix_upper (T R v s m : Int) (spend : s ≤ v + 3*m)
    (loss : R ≤ T-v+m) : R ≤ T-s+4*m := by omega

theorem split_identity (T d s R i : Int) :
    d * R - T * (d-i) =
    d*(R-T+s) - (d*s-i*(T+4*d)) - 4*i*d := by grind

theorem terminal_delete (n b t : Nat) (h : 3*n = 4^t * (3*b - 1) + 1)
    (B : Nat) : n ≤ B ↔ 4^t * (3*b - 1) + 1 ≤ 3*B := by omega

theorem terminal_v (u v : Int) (h : v = 4*u-1) :
    3*v-1 = 4*(3*u-1) := by omega

theorem last_a (u v : Int) (h : 3*v = 2*u) :
    3*v-1 = 2*u-1 := by omega

theorem last_c (u v : Int) (h : 3*v = 4*u-1) :
    3*v-1 = 2*(2*u-1) := by omega

theorem repeat_v (a b : Int) (l : Nat) (h : 3*b-1 = 4^l*(3*a-1)) :
    3*(4*b-1)-1 = 4^(l+1)*(3*a-1) := by
  rw [terminal_v b (4*b-1) rfl, h, Int.pow_succ]; grind

theorem scaled_parity (l : Nat) : (4:Int)^l = 2^(2*l) := by
  rw [Int.pow_mul]; rfl

theorem shallower (l : Nat) (t : Nat) (p : Nat) (hp : p ≤ 1) :
    2*l+p ≥ 2*t ↔ l ≥ t := by omega

theorem shell_bound (u b h B : Nat) (hu : 3*u = 2^h * (2*b-1) + 1) :
    u ≤ B ↔ 2^h * (2*b-1) + 1 ≤ 3*B := by omega

theorem birth_even (u b : Nat) (hb : 1 ≤ b) (h : 3*u = (2*b-1)+1) :
    b%3=0 ∧ 3*u=2*b := by omega

theorem birth_odd (u b : Nat) (hb : 1 ≤ b) (h : 3*u = 2*(2*b-1)+1) :
    b%3=1 ∧ 3*u=4*b-1 := by omega

theorem remove_shell (h : Nat) (u v b c : Int)
    (x : 3*u - 1 = 2^h*(2*b-1)) (y : 3*v - 1 = 2^h*(2*c-1)) :
    3*(u-v) = 2^(h+1)*(b-c) := by
  rw [Int.pow_succ]; grind

theorem cylinders (h m r : Nat) (hr : h+1+r = m) (u v b c t : Int)
    (x : 3*u - 1 = 2^h*(2*b-1)) (y : 3*v - 1 = 2^h*(2*c-1))
    (z : b-c = 2^r*t) : 3*(u-v) = 2^m*t := by
  rw [remove_shell h u v b c x y, z, ← hr, ← Int.mul_assoc, ← Int.pow_add]

theorem clipped_order (a b n : Nat) :
    min (n*a) (n*b) = n*min a b := by
  by_cases h : a ≤ b
  · rw [Nat.min_eq_left h, Nat.min_eq_left (Nat.mul_le_mul_left n h)]
  · have g : b ≤ a := by omega
    rw [Nat.min_eq_right g, Nat.min_eq_right (Nat.mul_le_mul_left n g)]

theorem example_overlap : (7+7+6:Nat) + (3+1+1) + (1+1+2) + (0+2+2) +
    (3+1+2) + 4 = 43 ∧ 3+3+3+2+3+4 = 18 ∧ (18:Nat)*8 = 3*48 := by decide

end Primorial.BinaryPolarization

#print axioms Primorial.BinaryPolarization.box_upper
#print axioms Primorial.BinaryPolarization.suffix_lower
#print axioms Primorial.BinaryPolarization.suffix_upper
#print axioms Primorial.BinaryPolarization.split_identity
#print axioms Primorial.BinaryPolarization.terminal_delete
#print axioms Primorial.BinaryPolarization.terminal_v
#print axioms Primorial.BinaryPolarization.last_a
#print axioms Primorial.BinaryPolarization.last_c
#print axioms Primorial.BinaryPolarization.repeat_v
#print axioms Primorial.BinaryPolarization.scaled_parity
#print axioms Primorial.BinaryPolarization.shallower
#print axioms Primorial.BinaryPolarization.shell_bound
#print axioms Primorial.BinaryPolarization.birth_even
#print axioms Primorial.BinaryPolarization.birth_odd
#print axioms Primorial.BinaryPolarization.remove_shell
#print axioms Primorial.BinaryPolarization.cylinders
#print axioms Primorial.BinaryPolarization.clipped_order
#print axioms Primorial.BinaryPolarization.example_overlap
