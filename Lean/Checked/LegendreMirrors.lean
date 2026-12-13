import Std

/-! Midpoint matchCount, parity energy and conductor projection. -/
namespace Primorial.LegendreMirrors

def matchCount (L d : Nat) := 2*((L+d)/(2*d))

theorem fixed_partner (x y L H : Nat) (hx : x < L) (hy : y < L)
    (hh : L ≤ H) (h : x % H = y % H) : x = y := by
  rwa [Nat.mod_eq_of_lt (by omega : x < H),
       Nat.mod_eq_of_lt (by omega : y < H)] at h

theorem tail (L d j : Nat) (hd : 0 < d) :
    2*j ≤ matchCount L d ↔ j*(2*d) ≤ L+d := by
  have h : j ≤ (L+d)/(2*d) ↔ j*(2*d) ≤ L+d := Nat.le_div_iff_mul_le (by omega)
  unfold matchCount
  omega

theorem threshold (L d : Nat) (hd : 0 < d) :
    matchCount L d = 0 ↔ L < d := by
  have h := tail L d 1 hd
  rw [Nat.one_mul] at h
  unfold matchCount at *
  omega

theorem rounding (L d : Nat) (hd : 0 < d) :
    d * matchCount L d ≤ L + d ∧ L ≤ d * matchCount L d + d := by
  have b := Nat.mod_add_div (L+d) (2*d)
  have a := Nat.mod_lt (L+d) (by omega : 0 < 2*d)
  unfold matchCount
  rw [← Nat.mul_assoc, Nat.mul_comm d 2]
  omega

def oddDivisors : List Nat :=
  [1,3,5,7,11,13,15,21,33,35,39,55,65,77,91,105,
   143,165,195,231,273,385,429,455,715,1001,1155,1365,2145,3003,5005,15015]

theorem census :
    (oddDivisors.filter (fun d => 0 < matchCount 156 d)).length = 17 ∧
    (oddDivisors.filter (fun d => 4 ≤ matchCount 156 d)).length = 11 ∧
    (oddDivisors.map (matchCount 156)).sum = 330 := by decide

theorem two_large (p q r x : Nat) (hq : p < q) (hr : p < r)
    (hx : x ≤ p*p) : x < q*r :=
  Nat.lt_of_le_of_lt hx (Nat.mul_lt_mul_of_lt_of_lt hq hr)

theorem tail_grid (u v j : Nat) (h : u ≤ v) :
    (2*j+1)*u ≤ (2*j+1)*v := Nat.mul_le_mul_left _ h

theorem walsh_pair (a b : Int) :
    (a+b)^2 + (a-b)^2 = 2*(a^2+b^2) := by grind

theorem local_sign (q : Int) :
    ((q+1) + (q-1) = 2*q) ∧ ((q+1) - (q-1) = 2) := by omega

theorem one_axis : 2 * 62 = 156 - matchCount 156 5 := by decide

theorem parity_condition (k b : Nat) (hb : b ≤ 1) (h : (k+b)%2 = 0) :
    b = k%2 := by omega

theorem invert_two (h00 h01 h10 h11 : Int) :
    (h00+h01+h10+h11) - (h10+h11) - (h01+h11) + h11 = h00 := by omega

theorem fibre_norm (a b : Int) :
    b * (a*a) = a*(b*a) := by grind

theorem three_choices (k : Nat) : 3^k + 2*3^k = 3^(k+1) := by
  rw [Nat.pow_succ]
  omega

end Primorial.LegendreMirrors
#print axioms Primorial.LegendreMirrors.fixed_partner
#print axioms Primorial.LegendreMirrors.tail
#print axioms Primorial.LegendreMirrors.threshold
#print axioms Primorial.LegendreMirrors.rounding
#print axioms Primorial.LegendreMirrors.census
#print axioms Primorial.LegendreMirrors.two_large
#print axioms Primorial.LegendreMirrors.tail_grid
#print axioms Primorial.LegendreMirrors.walsh_pair
#print axioms Primorial.LegendreMirrors.local_sign
#print axioms Primorial.LegendreMirrors.one_axis
#print axioms Primorial.LegendreMirrors.parity_condition
#print axioms Primorial.LegendreMirrors.invert_two
#print axioms Primorial.LegendreMirrors.fibre_norm
#print axioms Primorial.LegendreMirrors.three_choices
