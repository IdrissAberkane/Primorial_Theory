import Std

/-! Integer identities used in the sieve comparisons and product stopping rule. -/
namespace Primorial.TabooExtremes

theorem pair_difference (a b c d : Int) :
    8*a - 2*(8*a+4*b+2*c+d) + 8*(a+b+c+d) = 4*c+6*d := by grind

theorem first_crossing (a q L p : Nat) (h : a ≤ L) (g : q ≤ p) :
    a*q ≤ L*p := Nat.mul_le_mul h g

theorem mixture (a b r s : Int) :
    r*(a-b)+s*(a-b) = (r+s)*(a-b) := by grind

theorem two_completions (p q a b : Int) :
    (p+q)*(a-b) = (p*a+q*a)-(p*b+q*b) := by grind

theorem missing_tail (a b c n : Nat) (h : a+b+c = n) :
    n-(a+b) = c := by omega

theorem unavailable (a d L n : Nat) (h : L < d) (hd : 0 < a) (hn : n = a*d) :
    L < n := by
  have H := Nat.mul_le_mul_right d (show 1 ≤ a by omega)
  omega

theorem remove_weights (s r k w : Nat) (h : r ≤ k*w) (g : 2*k*w ≤ s) :
    s ≤ 2*(s-r) := by
  rw [Nat.mul_assoc] at g
  omega

theorem split_record (r s u v : Int) :
    r*u-s*v = (r-s)*u+s*(u-v) := by grind

theorem stopped_visits (a b L d : Nat) (h : a*d ≤ L+d) (g : d ≤ L)
    (e : b = 2*L) : a*d ≤ b := by omega

theorem stopped_mass (a b r : Nat) (h : a ≤ 2*r) (g : b ≤ r) :
    a+b ≤ 3*r := by omega

theorem leaf (x y z : Int) :
    (1+x)*(1+y)*(1+z) = 1+x+y+z+x*y+x*z+y*z*(1+x) := by grind

theorem complete_turns (k a b total : Int) :
    k*a + b - (k*a+total) = b-total := by omega

theorem opposite (n L P full pred : Int) (h : full = P*pred) :
    (full-n)-(P-L)*pred = -(n-L*pred) := by grind

theorem band_example :
    64/7+64/11+64/13 = 18 ∧ 64 < 7*11 ∧ 64 < 7*13 ∧ 64 < 11*13 := by decide

theorem worst :
    16*1001-64*192 = 233*16 ∧ 64*192 = 768*16 ∧ 64*192-9*1001 < 233*16 := by decide

end Primorial.TabooExtremes
#print axioms Primorial.TabooExtremes.pair_difference
#print axioms Primorial.TabooExtremes.first_crossing
#print axioms Primorial.TabooExtremes.mixture
#print axioms Primorial.TabooExtremes.two_completions
#print axioms Primorial.TabooExtremes.missing_tail
#print axioms Primorial.TabooExtremes.unavailable
#print axioms Primorial.TabooExtremes.remove_weights
#print axioms Primorial.TabooExtremes.split_record
#print axioms Primorial.TabooExtremes.stopped_visits
#print axioms Primorial.TabooExtremes.stopped_mass
#print axioms Primorial.TabooExtremes.leaf
#print axioms Primorial.TabooExtremes.complete_turns
#print axioms Primorial.TabooExtremes.opposite
#print axioms Primorial.TabooExtremes.band_example
#print axioms Primorial.TabooExtremes.worst
