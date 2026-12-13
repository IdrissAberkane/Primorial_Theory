import Std

/-! Legal timing coordinates and losses under clipping. -/
namespace Primorial.ExchangeShells

theorem shift (a b p : Nat) (h : p ≤ b) :
    a + p + (b-p) = a + b := by omega

theorem offset (c h i j : Nat) :
    c * (h + i) - c * (h + j) = c * i - c * j := by
  simp only [Nat.mul_add]
  omega

theorem separate (a b u v : Nat) (h : b + v < a) :
    b + v < a + u := by omega

theorem seats (a p : Nat) (h : a < 3*p) : a / 3 < p := by omega

theorem reserve (s r k v : Nat) (hr : r ≤ 2*k) (hs : 3*s+2*k ≤ v) :
    3*s + r + (v - (3*s+r)) = v := by omega

theorem rectangles (m : Nat) (h : 0 < m) :
    m + 1 + m = 2*(m+1)-1 := by omega

theorem corner (n q : Nat) (h : 0 < q) :
    n % q ≤ q-1 ∧ n % q + q*(n/q) = n :=
  ⟨Nat.le_sub_one_of_lt (Nat.mod_lt n h), Nat.mod_add_div n q⟩

theorem clipped : 2 + 2 * 5 + 2 = 2 * 3 + (2 + 2 * 2 + 2) := by decide

theorem count : 5629 = 1791 * 3 + 256 ∧ 246 ≤ 9 * (31 + 1) := by decide

theorem lower_shell (Y z loss : Nat) (h : 2*Y ≤ z) (h' : 2*loss ≤ z) :
    Y ≤ z-loss := by omega

theorem next_shell (Y z : Nat) (hz : z < 2*Y) : 4*z < 8*Y := by omega

theorem layer (a b x y : Int) :
    (a-b)*x + b*(x+y) = a*x + b*y := by grind

end Primorial.ExchangeShells
#print axioms Primorial.ExchangeShells.shift
#print axioms Primorial.ExchangeShells.offset
#print axioms Primorial.ExchangeShells.separate
#print axioms Primorial.ExchangeShells.seats
#print axioms Primorial.ExchangeShells.reserve
#print axioms Primorial.ExchangeShells.rectangles
#print axioms Primorial.ExchangeShells.corner
#print axioms Primorial.ExchangeShells.clipped
#print axioms Primorial.ExchangeShells.count
#print axioms Primorial.ExchangeShells.lower_shell
#print axioms Primorial.ExchangeShells.next_shell
#print axioms Primorial.ExchangeShells.layer
