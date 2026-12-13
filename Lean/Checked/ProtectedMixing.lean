import Std

/-! The local inequalities in (1)–(8), with integer masses or cleared factors. -/
namespace Primorial.ProtectedMixing

theorem floor_add (a b c d f : Nat) (x : f*a ≤ c) (y : f*b ≤ d) :
    f*(a+b) ≤ c+d := by rw [Nat.mul_add]; omega

theorem floor_transport (a b m n p q f : Nat)
    (x : f*a ≤ m) (y : f*b ≤ n) :
    f*(p*a+q*b) ≤ p*m+q*n := by
  have t := Nat.mul_le_mul_left p x
  have u := Nat.mul_le_mul_left q y
  rw [Nat.mul_add, Nat.mul_left_comm f p, Nat.mul_left_comm f q]
  omega

theorem column (x y p q a b : Int) :
    (x*p+y*q)*a + (x*q+y*p)*b = x*(a*p+b*q)+y*(a*q+b*p) := by grind

def select (l u v : Int) := if v < 0 then l*v else u*v

theorem support (l x u v : Int) (a : l ≤ x) (b : x ≤ u) :
    x*v ≤ select l u v := by
  unfold select; split
  · have z := Int.mul_le_mul_of_nonneg_right a (show 0 ≤ -v by omega)
    rw [Int.mul_neg, Int.mul_neg] at z
    omega
  · exact Int.mul_le_mul_of_nonneg_right b (by omega)

theorem attained (l u v : Int) (h : l ≤ u) :
    ∃ x, l ≤ x ∧ x ≤ u ∧ x*v = select l u v := by
  unfold select; split
  · exact ⟨l, Int.le_refl _, h, rfl⟩
  · exact ⟨u, h, Int.le_refl _, rfl⟩

theorem best_future (a b x y : Int) (h : 0 ≤ a) (g : 0 ≤ b) :
    a*x+b*y ≤ a*max x y + b*max y x := by
  have r := Int.mul_le_mul_of_nonneg_left (Int.le_max_left x y) h
  have s := Int.mul_le_mul_of_nonneg_left (Int.le_max_left y x) g
  omega

theorem excess (m t c d : Int) : m-t*(c+d) = m-t*c-t*d := by grind

theorem fill (x y a b : Int) (h : 0 ≤ x) (g : 0 ≤ b)
    (p : x ≤ a) (q : b ≤ y) : x*(a+b) ≤ a*(x+y) := by
  have t := Int.mul_le_mul_of_nonneg_right p g
  have u := Int.mul_le_mul_of_nonneg_left q (Int.le_trans h p)
  grind

theorem event_cap (x y u l : Int) (h : x ≤ u) (b : l ≤ y) :
    x ≤ min u (x+y-l) := by omega

theorem sharp_square (a t : Int) :
    (1-a)*(t+a^2*(1-t))-(1+a)*t*(1-t)*(1-a^2) =
      (1-a)*((1+a)*t-a)^2 := by grind

theorem ratio_switch (s x y : Int) :
    s*(x+y)-x = s*y-(1-s)*x := by grind

theorem residual (H p v n t : Int) :
    H*p-v*n - (p+t)*(H-n) = n*(p+t-v)-H*t := by grind

theorem packet (x m c : Int) (h : 0 ≤ x) (k : x ≤ m) :
    x*c ≤ m*max c 0 := by
  by_cases a : c < 0
  · rw [Int.max_eq_right (by omega : c ≤ 0)]
    have z := Int.mul_le_mul_of_nonneg_left (show c ≤ 0 by omega) h
    simpa using z
  · rw [Int.max_eq_left (by omega : 0 ≤ c)]
    exact Int.mul_le_mul_of_nonneg_right k (by omega)

theorem triple_cap (b n : Nat) (h : 40*b ≥ 39*n) :
    20*(3*n-2*b) ≤ 21*n := by omega

theorem cycle_sum (t : Int) : (1-t)*(1+t+t^2)=1-t^3 := by grind

end Primorial.ProtectedMixing

#print axioms Primorial.ProtectedMixing.floor_add
#print axioms Primorial.ProtectedMixing.floor_transport
#print axioms Primorial.ProtectedMixing.column
#print axioms Primorial.ProtectedMixing.support
#print axioms Primorial.ProtectedMixing.attained
#print axioms Primorial.ProtectedMixing.best_future
#print axioms Primorial.ProtectedMixing.excess
#print axioms Primorial.ProtectedMixing.fill
#print axioms Primorial.ProtectedMixing.event_cap
#print axioms Primorial.ProtectedMixing.sharp_square
#print axioms Primorial.ProtectedMixing.ratio_switch
#print axioms Primorial.ProtectedMixing.residual
#print axioms Primorial.ProtectedMixing.packet
#print axioms Primorial.ProtectedMixing.triple_cap
#print axioms Primorial.ProtectedMixing.cycle_sum
