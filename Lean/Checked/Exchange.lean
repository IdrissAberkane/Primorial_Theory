import Std

/-! CH07. Affine clock coordinate and exchange around a whole branch.
    Integer equations are used before any division. -/
namespace Primorial.Exchange

def coord (B u : Int) := (B - 1)*u - 1
def offset (B M D d : Int) := M - D - (B-1)*d

theorem tick (B u : Int) : coord B (B*u-1) = B*coord B u := by
  unfold coord
  grind

theorem converted {B M D d u v : Int} (h : D*v = M*u-d) :
    D*coord B v = M*coord B u + offset B M D d := by
  unfold coord offset
  grind

theorem difference {M D d u v y z : Int}
    (hu : D*y = M*u-d) (hv : D*z = M*v-d) :
    D*(z-y) = M*(v-u) := by grind

theorem scaled {D M d a l j z : Int} (h : D*z = M*a-d) :
    D*(z+M*j)+d = M*(a+D*j) ∧
    D*(z+M*(j+l))+d = M*(a+D*(j+l)) := by grind

theorem lift {D M a z u v t : Int} (hu : u=a+D*t) (hv : v=z+M*t) :
    M*(u-a)=D*(v-z) := by grind

theorem swap {B D M c U Y Z P R S : Int}
    (hy : D*coord B Y = M*U + c*P)
    (hz : D*coord B Z = M*U + c*R)
    (hp : P = R*(1+(B-1)*S)) (hb : B ≠ 1) :
    D*(Z-Y) = -c*R*S := by
  have eq : (B-1)*(D*(Z-Y)+c*R*S) = 0 := by
    unfold coord at *
    grind
  have h : B-1 ≠ 0 := by omega
  have t := (Int.mul_eq_zero.mp eq).resolve_left h
  grind

theorem shifted {a c R S D i j t : Int}
    (h : D*a = -c*R*S) (hs : S=D*(j-i)*t) (hd : D ≠ 0) :
    a = -c*R*(j-i)*t := by
  apply Int.eq_of_mul_eq_mul_left hd
  rw [h, hs]
  grind

theorem composite (B M D d N E e : Int) :
    offset B (N*M) (D*E) (N*d+D*e) =
    N * offset B M D d + D * offset B N E e := by
  unfold offset
  grind

theorem step_unit (B M D d p : Int) (a b : Int)
    (hB : B=1+p*a) (hD : D=p*b) :
    offset B M D d = M-p*(b+a*d) := by
  unfold offset
  grind

theorem acv_offsets :
    offset 4 2 3 0 = -1 ∧ offset 4 4 3 1 = -2 ∧
    offset 4 4 1 1 = 0 ∧ offset 4 8 9 3 = -10 := by decide

theorem root_loop (u : Int) :
    3*u = 4*u-1 ↔ u=1 := by omega

theorem code_cases {y : Int} :
    (y%2=0 ∨ y%4=1 ∨ y%4=3) ∧
    (y%2=0 → y%4 ≠ 1 ∧ y%4 ≠ 3) := by omega

theorem recover_parent {u y : Int} (h : 3*y=2*u ∨ 3*y=4*u-1 ∨ y=4*u-1) :
    (y%2=0 → 2*u=3*y) ∧
    (y%4=1 → 4*u=3*y+1) ∧ (y%4=3 → 4*u=y+1) := by omega

theorem physical {M d D u y : Int} (h : D*y=M*u-d) :
    D*(6*y-2)=M*(6*u-2)+2*offset 4 M D d := by
  unfold offset
  grind

end Primorial.Exchange
#print axioms Primorial.Exchange.tick
#print axioms Primorial.Exchange.converted
#print axioms Primorial.Exchange.difference
#print axioms Primorial.Exchange.scaled
#print axioms Primorial.Exchange.lift
#print axioms Primorial.Exchange.swap
#print axioms Primorial.Exchange.shifted
#print axioms Primorial.Exchange.composite
#print axioms Primorial.Exchange.step_unit
#print axioms Primorial.Exchange.acv_offsets
#print axioms Primorial.Exchange.root_loop
#print axioms Primorial.Exchange.code_cases
#print axioms Primorial.Exchange.recover_parent
#print axioms Primorial.Exchange.physical
