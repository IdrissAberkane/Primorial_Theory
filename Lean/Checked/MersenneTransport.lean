import Std

/-! Chapter 23, Part N. Finite components of the Mersenne and overshoot laws. -/
namespace Primorial.MersenneTransport

-- CH23.THM024
theorem compose (a b : Nat) :
    (2:Int)^(a+b)-1 = (2^a-1)+(2^b-1)+(2^a-1)*(2^b-1) := by
  rw [Int.pow_add]
  grind

theorem jump (a d : Nat) :
    (2:Int)^(a+d)-1-(2^a-1) = 2^a*(2^d-1) := by
  rw [Int.pow_add]
  grind

theorem transported_mirror (x y : Int) :
    (1+x)*(1+y)-1=x+y+x*y := by grind

-- CH23.THM025
theorem v_step (u : Int) : 3*(4*u-1)-1=4*(3*u-1) := by grind

def orbit (u : Int) : Nat → Int
  | 0 => u
  | t+1 => 4*orbit u t - 1

theorem v_iterate (u : Int) (t : Nat) :
    3*(orbit u t)-1 = 4^t*(3*u-1) := by
  induction t with
  | zero => simp [orbit]
  | succ t ih =>
    rw [orbit, v_step, ih, Int.pow_succ]
    grind

theorem affine_lift (A D a b n x y : Int)
    (hx : D*x=A*a-b) (hy : D*y=A*(a+D*n)-b) :
    D*(y-x)=D*(A*n) := by
  rw [Int.mul_sub, hy, hx]
  grind

theorem overlap (q a b : Nat) (ha : b ≤ a) :
    (a+q)-b=(a-b)+q := by omega

-- CH23.PROP015
theorem projective_det (a b c d x y z w : Int) :
    (a*x+b*y)*(c*z+d*w) - (a*z+b*w)*(c*x+d*y)
    = (a*d-b*c)*(x*w-y*z) := by grind

theorem fib_counter : 7%5=2%5 ∧ 13%5≠1%5 ∧ 13%5=(3*1)%5 := by decide

-- CH23.THM026
theorem ap_product (h k l : Nat) :
    (1+h*k)*(1+h*l) = 1+h*(k+(1+h*k)*l) := by grind

theorem local_gap (h a b t k l : Nat) (ha : a=1+h*k) (hb : b=1+h*l)
    (ht : t < k + a*l) (hh : 0 < h) : 1+h*t < a*b := by
  have hm := Nat.mul_lt_mul_of_pos_left ht hh
  rw [hb]
  have e : a*(1+h*l)=1+h*(k+a*l) := by rw [ha]; grind
  omega

theorem one_turn (a c n w j : Nat) (he : a*c=n+j*w) (hw : 0<w) :
    a*c ≤ n ↔ j=0 := by
  constructor
  · intro h
    by_cases hz : j = 0
    · exact hz
    · have := Nat.mul_pos (Nat.pos_of_ne_zero hz) hw
      omega
  · intro h
    subst j
    simp_all

-- CH23.COR017
theorem eleven : 2^11-1=23*89 ∧ 23*4+1=93 ∧ 45%3=0 := by decide
theorem thirteen : 2^13-1=8191 ∧ 27%3=0 ∧
    53*17+2=315+28*21 ∧ 79*9+3=315+19*21 ∧
    (315-2)/53=5 ∧ (315-3)/79=3 := by decide

theorem no_small_factor : ∀ i : Fin 89, 8191 % (i.val+2) ≠ 0 := by decide

-- CH23.THM027
theorem cofactor_invariant (x y N : Int) :
    y*(x^2+N)-x*(y^2+N)=(y-x)*(N-x*y) := by grind

theorem mixed_root (a b y : Int) :
    (2*y-a-b)^2-(a-b)^2=4*((y-a)*(y-b)) := by grind

theorem image_root (x y : Int) :
    (y-x)*((x+1)*y+x)=(x+1)*y^2-x^2*y-x^2 := by grind

-- CH23.THM028
theorem tv_ceiling (r d : Int) :
    d^2-4*r*(d-r)=(d-2*r)^2 := by grind

theorem support_loss (d j : Nat) (h : j ≤ d) :
    d-j+j=d := Nat.sub_add_cancel h

-- CH23.THM029
theorem separated (x y : Nat) (h : 2*x ≤ y) : y ≤ 2*(y-x) := by omega

theorem reciprocal_gap (p h x y : Int) :
    2*p*h*y-2*p*h*x=2*p*h*(y-x) := by grind

-- CH23.PROP016
theorem one_visit (u v n : Nat) (h : 2*u < v) (hn : 1 ≤ n) :
    u+u < n*v := by
  have hm := Nat.mul_le_mul_right v hn
  rw [Nat.one_mul] at hm
  omega

-- CH23.THM030
theorem binary_product (x y z : Int) :
    (x-1)*(y-1)-(z-1) = (x*y+2)-(x+y+z) := by grind

theorem two_ticks : ∀ i j : Fin 4,
    let x := 2^(i.val+1)-1
    let y := 2^(j.val+1)-1
    (x*y)%31=15 ↔ (x=1 ∧ y=15) ∨ (x=15 ∧ y=1) := by decide

theorem subset_charge (a b k l h : Nat) (ha : a=1+h*k) (hb : b=1+h*l) :
    a*b = 1+h*(k+l)+h^2*(k*l) := by grind

end Primorial.MersenneTransport

#print axioms Primorial.MersenneTransport.compose
#print axioms Primorial.MersenneTransport.jump
#print axioms Primorial.MersenneTransport.transported_mirror
#print axioms Primorial.MersenneTransport.v_step
#print axioms Primorial.MersenneTransport.v_iterate
#print axioms Primorial.MersenneTransport.affine_lift
#print axioms Primorial.MersenneTransport.overlap
#print axioms Primorial.MersenneTransport.projective_det
#print axioms Primorial.MersenneTransport.fib_counter
#print axioms Primorial.MersenneTransport.ap_product
#print axioms Primorial.MersenneTransport.local_gap
#print axioms Primorial.MersenneTransport.one_turn
#print axioms Primorial.MersenneTransport.eleven
#print axioms Primorial.MersenneTransport.thirteen
#print axioms Primorial.MersenneTransport.no_small_factor
#print axioms Primorial.MersenneTransport.cofactor_invariant
#print axioms Primorial.MersenneTransport.mixed_root
#print axioms Primorial.MersenneTransport.image_root
#print axioms Primorial.MersenneTransport.tv_ceiling
#print axioms Primorial.MersenneTransport.support_loss
#print axioms Primorial.MersenneTransport.separated
#print axioms Primorial.MersenneTransport.reciprocal_gap
#print axioms Primorial.MersenneTransport.one_visit
#print axioms Primorial.MersenneTransport.binary_product
#print axioms Primorial.MersenneTransport.two_ticks
#print axioms Primorial.MersenneTransport.subset_charge
