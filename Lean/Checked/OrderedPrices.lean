import Std

namespace Primorial.OrderedPrices

theorem block_price (s t : Int) :
    max (t - s) (s - t) = (t - s).natAbs := by omega

theorem mistakes (right wrong : Int) :
    right - wrong = right + wrong - 2*wrong := by omega

theorem two_sectors (a b k H : Int)
    (ha : -2*H ≤ 2*a-k ∧ 2*a-k ≤ 2*H)
    (hb : -2*H ≤ 2*b-k ∧ 2*b-k ≤ 2*H) :
    -2*H ≤ a-b ∧ a-b ≤ 2*H := by omega

theorem add_block (x y b H : Int)
    (hx : x ≤ b*H) (hy : y ≤ H) :
    x + y ≤ (b+1)*H := by grind

theorem reflected (q r h : Int) (hq : q = 2*h+1)
    (hr : 1 ≤ r ∧ r ≤ h) :
    h < q-r ∧ q-r < q := by omega

theorem run_cap (a b h : Int)
    (ha : 0 ≤ a ∧ a ≤ h) (hb : 0 ≤ b ∧ b ≤ h) :
    -h ≤ b-a ∧ b-a ≤ h := by omega

theorem clipped_runs (m b h g : Int) (hh : 0 ≤ h)
    (hg : g = m ∨ (b-2)*h ≤ g) :
    min m (b*h) - 2*h ≤ g := by
  have he : (b-2)*h = b*h - 2*h := by grind
  omega

theorem neutral_loss (L m b h : Int) (hm : m ≤ L) :
    min L (b*h) - (L-m) ≤ min m (b*h) := by omega

end Primorial.OrderedPrices
#print axioms Primorial.OrderedPrices.block_price
#print axioms Primorial.OrderedPrices.mistakes
#print axioms Primorial.OrderedPrices.two_sectors
#print axioms Primorial.OrderedPrices.add_block
#print axioms Primorial.OrderedPrices.reflected
#print axioms Primorial.OrderedPrices.run_cap
#print axioms Primorial.OrderedPrices.clipped_runs
#print axioms Primorial.OrderedPrices.neutral_loss
