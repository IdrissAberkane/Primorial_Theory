import Std

/-! Chapter 13. Cleared arithmetic in the odd ACV coordinate. -/
namespace Primorial.ExchangeLaw

theorem affine_join {M D N E b c x y z : Int}
    (hu : D*y = M*x+b) (hv : E*z = N*y+c) :
    D*E*z = M*N*x + N*b + D*c := by grind

theorem phase_iff {M Q b x y : Int} (h : Q*y = M*x+b) :
    Q ∣ M*x+b := ⟨y,h.symm⟩

theorem suffix_scale {M Q b a x y : Int}
    (hw : Q * x = M * a + b) (t : Int)
    (hy : Q * y = M * a + t) : Q * (y - x) = t - b := by grind

theorem odd_split {a b : Int} (ha : a%2=0) (hb : b%2=1) :
    (a-b)%2=1 := by omega

theorem double_split {a b : Int} (ha : a%4=1) (hb : b%4=3) :
    (a-b)%4=2 := by omega

theorem mirror_A {x y : Int} (h : 3*y=2*x-1) :
    3*(2*y+1) = 2*(2*x+1)-1 := by omega

theorem mirror_C {x y : Int} (h : 3*y=4*x-1) :
    3*(2*y-1) = 4*(2*x-1)-1 := by omega

theorem pincer {x y : Int} (h : 3*y=4*x-1) :
    3*(2*y+1) = 2*(4*x+1)-1 := by omega

theorem pair_shift (M D b t : Int) :
    (8*b-5*D)*M + 9*D*t - ((8*b-7*D)*M + 9*D*t) = 2*M*D ∧
    (8*b+D)*M + 3*D*t - ((8*b-D)*M + 3*D*t) = 2*M*D := by grind

theorem common_translation {H J Q b x y t d D : Int}
    (h : Q*y = H*J*x+b) (hs : Q*d=J*(H*t+D)) :
    Q*(y+2*d)=H*J*(x+2*t)+(b+2*J*D) := by grind

theorem odd_after_division {a b c : Int} (h : a*b = c) (hc : c%2=1) :
    b%2=1 := by
  by_cases hb : b%2=1
  · exact hb
  obtain ⟨u,hu⟩ : ∃ u : Int, b=2*u := ⟨b/2, by omega⟩
  rw [hu] at h
  have he : c = 2*(a*u) := by grind
  omega

theorem first_digit {r t z : Int} (h : r*t + 1 = 3*z) :
    t%3 ≠ 0 := by
  intro ht
  obtain ⟨u,hu⟩ : ∃ u : Int, t=3*u := ⟨t/3, by omega⟩
  rw [hu] at h
  have he : 1 = 3*(z-r*u) := by grind
  omega

theorem gap_iff {M Q b x y : Int} (h : Q*y=M*x+b) (c j : Int) :
    Q*(y+2*j) = M*x+c ↔ c-b = 2*Q*j := by
  constructor <;> intro <;> grind

theorem lift_pair (n : Int) :
    64*(7+18*n)-7 = 9*(49+128*n) ∧
    64*(7+18*n)+11 = 9*(51+128*n) := by omega

theorem first_eleven (n i : Int) :
    524288*(2563+4374*n)+(-50783+4374*i) =
      2187*(614403+2*i+1048576*n) := by omega

theorem second_pair (n i : Int) :
    1048576*(3845+13122*n)+(-676637+13122*i) =
      6561*(614403+2*i+2097152*n) ∧
    1048576*(5485+13122*n)+(-414493+13122*i) =
      6561*(876547+2*i+2097152*n) := by omega

theorem same_block {L a b : Int} (ha : 0 ≤ a ∧ a<L) (hb : 0 ≤ b ∧ b<L)
    (hab : L ∣ a-b) : a=b := by
  obtain ⟨t,ht⟩ := hab
  by_cases hp : 0<t
  · have h := Int.mul_le_mul_of_nonneg_left (show 1 ≤ t by omega)
      (show 0 ≤ L by omega)
    omega
  by_cases hn : t<0
  · have h := Int.mul_le_mul_of_nonneg_left (show t ≤ -1 by omega)
      (show 0 ≤ L by omega)
    omega
  have : t=0 := by omega
  subst t
  omega

theorem order_blocks {a b A B L : Int} (h : A+2*L ≤ B)
    (ha : a<L) (hb : 0 ≤ b) : A+2*a < B+2*b := by omega

theorem suffix_gap {Q M b x y X Y : Int} (hx : Q*X = M*x+b)
    (hy : Q*Y = M*y+b) : Q*(Y-X) = M*(y-x) := by grind

theorem budget {Q L N i r : Nat} (hi : i<Q) (hr : r<N) :
    3*(i+Q*L*r) ≤ 3*(Q-1+Q*L*(N-1)) := by
  have h := Nat.mul_le_mul_left (Q*L) (show r ≤ N-1 by omega)
  omega

theorem example_grid :
    (3:Nat)*(27-1 + 27*3*(3-1))=564 ∧
    (3:Nat)*(23+27*3*2) ≤ 564 ∧ (2:Nat)*564+3+10=1141 := by decide

#print axioms affine_join
#print axioms phase_iff
#print axioms suffix_scale
#print axioms odd_split
#print axioms double_split
#print axioms mirror_A
#print axioms mirror_C
#print axioms pincer
#print axioms pair_shift
#print axioms common_translation
#print axioms odd_after_division
#print axioms first_digit
#print axioms gap_iff
#print axioms lift_pair
#print axioms first_eleven
#print axioms second_pair
#print axioms same_block
#print axioms order_blocks
#print axioms suffix_gap
#print axioms budget
#print axioms example_grid

end Primorial.ExchangeLaw
