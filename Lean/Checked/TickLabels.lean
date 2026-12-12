import Std

/-! CH04.PROP005. The tick label and the integer occupying it. -/

namespace Primorial.TickLabels

def orbit : Nat → Nat
  | 0 => 1
  | n+1 => 4 * orbit n + 1

theorem at_121 : (¬ ∃ y : Int, 3*y+1 = 2*121) ∧ (3*161+1 : Int) = 4*121 := by
  omega

set_option maxRecDepth 8192 in
theorem launch : orbit 121 % 729 = 485 ∧ orbit 121 % 243 = 242 := by
  decide

theorem lifted_step (x y : Int) (hx : x % 729 = 485) (ha : 3*y+1 = 2*x) :
    y % 243 = 80 := by
  omega

set_option maxRecDepth 8192 in
theorem next_tick : orbit 202 % 243 = 80 := by
  decide

def nextA (x y p : Nat) : Bool :=
  3*y+1 == 2*x && orbit p % 243 == y % 243

set_option maxRecDepth 8192 in
theorem run_485 :
    orbit 121 % 243 = 485 % 243 ∧
    nextA 485 323 202 ∧ nextA 323 215 175 ∧ nextA 215 143 238 ∧
    nextA 143 95 64 ∧ nextA 95 63 170 ∧ 63 % 3 = 0 := by
  decide

end Primorial.TickLabels

#print axioms Primorial.TickLabels.at_121
#print axioms Primorial.TickLabels.launch
#print axioms Primorial.TickLabels.lifted_step
#print axioms Primorial.TickLabels.next_tick
#print axioms Primorial.TickLabels.run_485
