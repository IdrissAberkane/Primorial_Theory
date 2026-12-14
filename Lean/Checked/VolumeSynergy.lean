import Std

/-! Chapter 23, Part O. Arithmetic steps in the audit of eight mechanisms. -/
namespace Primorial.VolumeSynergy

-- CH23.THM031
theorem split_loss (parent left right : Int) :
    parent-left-right+(left+right)=parent := by omega

def loss (f : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => loss f n + (f n - f (n+1))

theorem path_loss (f : Nat → Int) (n : Nat) :
    loss f n = f 0 - f n := by
  induction n with
  | zero => simp [loss]
  | succ n ih => rw [loss, ih]; omega

theorem split_energy (a b : Int) :
    2*(a^2+b^2)-(a+b)^2=(a-b)^2 := by grind

-- CH23.THM032
theorem level_scale (x y z : Nat) (hx : x ≤ y) :
    (y-x)*z + x*z = y*z := by rw [← Nat.add_mul, Nat.sub_add_cancel hx]

theorem half_turn (r t : Int) :
    4*t*(r-t)+(r-2*t)^2=r^2 := by grind

theorem hellinger_gap (n u v : Int) :
    (4*n^3-27*u^2*(n-u))*v=(3*u-2*n)^2*(3*u+n)*v := by grind

-- CH23.THM033
theorem slide (f : Nat → Int) (n : Nat) :
    f n - f 0 + (f (n+1)-f n)=f (n+1)-f 0 := by omega

theorem balanced_even (k : Nat) :
    2*(k*(k+1)) - 2*k = 2*(k*k) := by
  have h : 2*(k*(k+1))=2*(k*k)+2*k := by grind
  omega

theorem diagonal_cost (n d x y : Int) (h : x*(n+d)=y*n) :
    (y-x)*(n+d)=y*d := by grind

-- CH23.PROP017
theorem first_two (a b c : Int) :
    a*b + (1-b)*a*c + (1-a)*b*c =
    a*b*(1-c)+a*(1-b)*c+(1-a)*b*c+a*b*c := by grind

theorem mixed_edge (a b c d : Int) :
    (a-b)-(c-d)=(a-c)-(b-d) := by omega

theorem triangular_counts (n : Nat) :
    5*(n*(n+1)) + (n*n-n) = 2*n*(3*n+2) := by
  have h : 5*(n*(n+1))+n*n = 2*n*(3*n+2)+n := by grind
  have h' : n ≤ n*n := by
    cases n with
    | zero => simp
    | succ k => simpa using Nat.mul_le_mul_left (k+1) (Nat.succ_pos k)
  omega

-- CH23.THM034
theorem tile_bound (a b u : Int) :
    (b-a)*((1-u)*a^2+u*b^2) - (b+a)*u*(1-u)*(b^2-a^2)
      = (b-a)*(a-(a+b)*u)^2 := by grind

theorem clock_gap (b m d k r : Int) :
    (b-1)*(m*k-d)-r-m*((b-1)*k-1)=m-r-(b-1)*d := by grind

theorem joint_example :
    3*6+3*4+3*3=39 ∧ 3*(3*6-13)=15 ∧ 3*5=15 := by decide

-- CH23.THM035
theorem phase_graph (z t a b u x y i j : Int)
    (hx : i=u+a) (hy : j=x+b) (hz : z=y+(t-a-b)) :
    z+(i-x)+(j-y)=t+u := by omega

theorem fibre_shift (m d b y r t : Int) :
    (m*b-d)*(y-r)=(m*(b*y-t)-d*y)-(m*(b*r-t)-d*r) := by grind

theorem graph_support (n h : Nat) (hpos : 1 ≤ h) :
    n*(h-1)+n=n*h := by
  have he := Nat.mul_add n (h-1) 1
  rw [Nat.sub_add_cancel hpos, Nat.mul_one] at he
  exact he.symm

-- CH23.COR018
theorem angle_carry (x y : Nat) :
    2^(x+y)=2^x*2^y := Nat.pow_add 2 x y

theorem repeat_cost (p q x y : Int) :
    p*x-q*y=(p-q)*y+p*(x-y) := by grind

-- CH23.THM036
theorem tilt_balance (a b x y : Int) :
    a*x*(b*x+y)-b*x*(a*x+y)=(a-b)*x*y := by grind

theorem tilt_example :
    2*9+2*3=2*4*3 ∧ 2*1+(8-1)=9 := by decide

-- CH23.COR019
theorem orientation (n x y : Int) :
    y*(x^2+n)-x*(y^2+n)=(y-x)*(n-x*y) := by grind

theorem fixed_axis (a b : Int) : a*b-a^2=a*(b-a) := by grind

theorem early_gap (x y n : Nat) (h : x<y) (hy : y*y≤n) :
    0 < (y-x)*(n-x*y) := by
  have h' : 0<y := Nat.zero_lt_of_lt h
  have hxy := Nat.mul_lt_mul_of_pos_right h h'
  exact Nat.mul_pos (Nat.sub_pos_of_lt h) (Nat.sub_pos_of_lt (by omega))

end Primorial.VolumeSynergy

#print axioms Primorial.VolumeSynergy.split_loss
#print axioms Primorial.VolumeSynergy.path_loss
#print axioms Primorial.VolumeSynergy.split_energy
#print axioms Primorial.VolumeSynergy.level_scale
#print axioms Primorial.VolumeSynergy.half_turn
#print axioms Primorial.VolumeSynergy.hellinger_gap
#print axioms Primorial.VolumeSynergy.slide
#print axioms Primorial.VolumeSynergy.balanced_even
#print axioms Primorial.VolumeSynergy.diagonal_cost
#print axioms Primorial.VolumeSynergy.first_two
#print axioms Primorial.VolumeSynergy.mixed_edge
#print axioms Primorial.VolumeSynergy.triangular_counts
#print axioms Primorial.VolumeSynergy.tile_bound
#print axioms Primorial.VolumeSynergy.clock_gap
#print axioms Primorial.VolumeSynergy.joint_example
#print axioms Primorial.VolumeSynergy.phase_graph
#print axioms Primorial.VolumeSynergy.fibre_shift
#print axioms Primorial.VolumeSynergy.graph_support
#print axioms Primorial.VolumeSynergy.angle_carry
#print axioms Primorial.VolumeSynergy.repeat_cost
#print axioms Primorial.VolumeSynergy.tilt_balance
#print axioms Primorial.VolumeSynergy.tilt_example
#print axioms Primorial.VolumeSynergy.orientation
#print axioms Primorial.VolumeSynergy.fixed_axis
#print axioms Primorial.VolumeSynergy.early_gap
