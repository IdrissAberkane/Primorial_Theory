import Std

/-! Chapter 12. Active-axis multiplicities, bridge algebra, field composition
    and cleared inequalities for the parity of the central mode. -/
namespace Primorial.SpinMultiplicity

def fibre : List Nat → Nat
  | [] => 1
  | a::xs => a * fibre xs

def active : List Nat → Nat
  | [] => 1
  | a::xs => (2*a) * active xs

theorem neutral_or_sign (a : Nat) : 1 + a + a = 2*a+1 := by omega

theorem active_volume (xs : List Nat) :
    active xs = 2^xs.length * fibre xs := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    rw [active, ih, fibre, List.length_cons, Nat.pow_succ]
    grind

def paths : Nat → Nat → Nat
  | 0, 0 => 1
  | 0, _ + 1 => 0
  | _ + 1, 0 => 1
  | n + 1, j + 1 => paths n j + paths n (j+1)

theorem pascal_step (n j : Nat) :
    paths (n+1) (j+1) = paths n j + paths n (j+1) := by
  rw [paths]

theorem outside (m j : Nat) (h : m < j) : paths m j = 0 := by
  induction m generalizing j with
  | zero => cases j <;> first | omega | rfl
  | succ m ih =>
    cases j with
    | zero => omega
    | succ j => rw [pascal_step, ih j (by omega), ih (j+1) (by omega)]

theorem central_six : paths 6 3 = 20 ∧ paths 6 0 = 1 := by decide

theorem bridge_split (j m d : Int) (h : d = 2*j-m) :
    2*j = m+d ∧ 2*(m-j) = m-d := by omega

theorem bridge_balance (a b m d : Rat) (h : a+(m-1)*b = 0) :
    d*a + (m*d-d)*b = 0 := by
  have e := congrArg (fun x : Rat => d*x) h
  grind

theorem prefix_cov (u v m a b : Rat) (h : a+(m-1)*b = 0) :
    (m-1)*(u*a+(u*v-u)*b) = u*(m-v)*a := by
  have e := congrArg (fun x : Rat => (u*v-u)*x) h
  grind

theorem bridge_six :
    paths 3 2 * paths 3 1 = 9 ∧ paths 6 3 = 20 := by decide

def field (a x y : Int) := 1+a*(x+y)

theorem mirror (a x y : Int) : field a x y = field a y x := by
  unfold field
  rw [Int.add_comm x]

theorem split_field (a x y z : Int) :
    field a x y * z = z + a*x*z + a*y*z := by
  unfold field
  grind

theorem parity_field (a : Int) : field a (-1) (-1) = -(2*a-1) := by
  unfold field
  omega

theorem three_axis_gap (u v w : Nat) :
    let a := 1+u
    let b := 2+v
    let c := 3+w
    3*a*b*c+a+b+c =
      (1+2*(a*b+a*c+b*c)) + 1 + 9*u + 2*v + w
      + 7*u*v + 4*u*w + v*w + 3*u*v*w := by
  dsimp
  grind

theorem ratio_step (q i : Nat) (h : 2*i+1 ≤ q+2) :
    (q+2)*(2*i+1) ≤ q*(2*i+1)+2*(q+2) := by
  rw [Nat.add_mul]
  exact Nat.add_le_add_left (Nat.mul_le_mul_left 2 h) _

theorem alternating_step (i : Nat) : 2*i+1 < 2*(i+1) := by omega

theorem chord_margin :
    (315+105+63+45+35)*25 < 9*5*315 ∧
    (1155+693+495+385+315)*5 < 5*3465 ∧
    5^3*5^2 < 7^2*4^3 ∧
    63*39*50+80*50+9*80*39 < 80*39*50 := by decide

end Primorial.SpinMultiplicity

open Primorial.SpinMultiplicity
#print axioms Primorial.SpinMultiplicity.neutral_or_sign
#print axioms Primorial.SpinMultiplicity.active_volume
#print axioms Primorial.SpinMultiplicity.pascal_step
#print axioms Primorial.SpinMultiplicity.outside
#print axioms Primorial.SpinMultiplicity.central_six
#print axioms Primorial.SpinMultiplicity.bridge_split
#print axioms Primorial.SpinMultiplicity.bridge_balance
#print axioms Primorial.SpinMultiplicity.prefix_cov
#print axioms Primorial.SpinMultiplicity.bridge_six
#print axioms Primorial.SpinMultiplicity.mirror
#print axioms Primorial.SpinMultiplicity.split_field
#print axioms Primorial.SpinMultiplicity.parity_field
#print axioms Primorial.SpinMultiplicity.three_axis_gap
#print axioms Primorial.SpinMultiplicity.ratio_step
#print axioms Primorial.SpinMultiplicity.alternating_step
#print axioms Primorial.SpinMultiplicity.chord_margin
