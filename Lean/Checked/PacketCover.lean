import Std

/-! Capacity and price identities for the arithmetic packet calculation. -/
namespace Primorial.PacketCover

theorem conservation (w x y r : Int) (h : x+y+r = w) :
    w-(x+y) = r := by omega

theorem centered (q m n x y : Int) :
    q*(x+y)-(m+n) = (q*x-m) + (q*y-n) := by grind

theorem point_cost (q t : Int) :
    (q*t-t) + (q-1)*t = 2*(q-1)*t := by grind

theorem paid (b e f x y w : Int) :
    b*(w-x-y)+e*x+f*y = b*w-((b-e)*x+(b-f)*y) := by grind

theorem price_gap (x y w v a b c d h k u z : Int) :
    u*w+z*v-h*x-k*y =
      u*(w-a*x-b*y)+z*(v-c*x-d*y) +
      x*(u*a+z*c-h)+y*(u*b+z*d-k) := by grind

theorem weak_price (x cap benefit price : Int) (hx : 0 ≤ x)
    (hy : x ≤ cap) (hz : 0 ≤ price) (h : benefit ≤ price) :
    benefit*x ≤ price*cap :=
  Int.le_trans (Int.mul_le_mul_of_nonneg_right h hx)
    (Int.mul_le_mul_of_nonneg_left hy hz)

theorem equality (a b : Int) (ha : 0 ≤ a) (hb : 0 ≤ b) (h : a+b = 0) :
    a = 0 ∧ b = 0 := by omega

theorem two_edges (a b c d w : Int) (ab : a+b ≤ w) (cd : c+d ≤ w) :
    a+b+c+d ≤ 2*w := by omega

theorem halves (a b c d w : Int) (ab : a+b = w) (ac : a+c = w)
    (ad : a+d = w) (bc : b+c = w) :
    2*a = w ∧ 2*b = w ∧ 2*c = w ∧ 2*d = w := by omega

theorem whole (a b c d : Nat) (ab : a+b ≤ 1) (ac : a+c ≤ 1)
    (ad : a+d ≤ 1) (bc : b+c ≤ 1) (bd : b+d ≤ 1) (cd : c+d ≤ 1) :
    a+b+c+d ≤ 1 := by omega

theorem separate (a b c : Int) (e : -30 < a+c-2*b) (f : a+c-2*b < 30)
    (h : 30 ∣ a+c-2*b) : a+c = 2*b := by omega

theorem binary_digit (a b c : Nat) (ha : a ≤ 1) (hc : c ≤ 1)
    (h : a+c = 2*b) : a = b ∧ b = c := by omega

theorem pair_layers (a b c : Int) :
    (b-a)+(c-a)+(c-b) = 2*(b-a)+2*(c-b) := by omega

theorem active_pairs (q k h : Int) :
    (q-k)*(k*h) = k*(q-k)*h := by grind

theorem residual_gain (q a b c : Int) :
    q*(a-b) = (q*a-c)-(q*b-c) := by grind

theorem sharp (q : Int) : (q-2)+2+(q-2) = 2*(q-1) := by omega

#print axioms conservation
#print axioms centered
#print axioms point_cost
#print axioms paid
#print axioms price_gap
#print axioms weak_price
#print axioms equality
#print axioms two_edges
#print axioms halves
#print axioms whole
#print axioms separate
#print axioms binary_digit
#print axioms pair_layers
#print axioms active_pairs
#print axioms residual_gain
#print axioms sharp

end Primorial.PacketCover
