import Std
set_option exponentiation.threshold 2048
set_option maxRecDepth 8192

/-! Integer components of the numerical upper bound and the phase supply. -/
namespace Primorial.FrontierPhases

theorem one_wait (f g h : Nat) (bound : 3*f+g ≤ 3*h) (t : Nat) :
    3^(t+1)*f + 3^t*g ≤ 3^(t+1)*h := by
  have hh := Nat.mul_le_mul_left (3^t) bound
  rw [Nat.mul_add, ← Nat.mul_assoc, ← Nat.mul_assoc] at hh
  rw [Nat.pow_succ]
  exact hh

theorem telescoping (x y z a b : Nat)
    (u : a+y ≤ x) (v : b+z ≤ y) : a+b+z ≤ x := by omega

theorem cutoff (x y z : Nat) (h : x ≤ y) :
    z*x ≤ z*y := Nat.mul_le_mul_left z h

theorem ceiling (e H : Nat) (h : H ≤ e+1) :
    2^H ≤ 2*2^e := by
  rw [Nat.mul_comm, ← Nat.pow_succ]
  exact Nat.pow_le_pow_right (by decide) h

theorem majorant : 170+119 = 17*17 := by decide

theorem trit_bits : 3^200 < 2^317 := by decide

theorem weight_bits : 17^1585 < 10^1585 * 2^1214 := by decide

theorem multiplicity_bits : 267^200 < 250^200*2^19 := by decide

theorem fraction_bits :
    100^250 < 19^250*2^599 ∧ 57^100*2^81 < 100^100 := by decide

theorem exponent (k t H : Nat)
    (a : 5000*k ≤ 2501*H) (b : 2500*H ≤ 15000*t+3*H) :
    13090*k+4792*H ≤ 9995*H+8100*t := by omega

theorem terminal_cap (t q v : Nat) (h : v+1=t+3*q) :
    18*t+1+v = 19*t+3*q := by omega

theorem binary_room : 4^100 < 3^100*2^42 := by decide

theorem triple (m q n : Nat) (h : q ≤ n) :
    3^m*q ≤ 3^m*n := Nat.mul_le_mul_left _ h

theorem census :
    17679*(46512*10^11) < 6740*29^11 ∧
    6740*29^11 ≤ 17680*(46512*10^11) := by decide

end Primorial.FrontierPhases
#print axioms Primorial.FrontierPhases.one_wait
#print axioms Primorial.FrontierPhases.telescoping
#print axioms Primorial.FrontierPhases.cutoff
#print axioms Primorial.FrontierPhases.ceiling
#print axioms Primorial.FrontierPhases.majorant
#print axioms Primorial.FrontierPhases.trit_bits
#print axioms Primorial.FrontierPhases.weight_bits
#print axioms Primorial.FrontierPhases.multiplicity_bits
#print axioms Primorial.FrontierPhases.fraction_bits
#print axioms Primorial.FrontierPhases.exponent
#print axioms Primorial.FrontierPhases.terminal_cap
#print axioms Primorial.FrontierPhases.binary_room
#print axioms Primorial.FrontierPhases.triple
#print axioms Primorial.FrontierPhases.census
