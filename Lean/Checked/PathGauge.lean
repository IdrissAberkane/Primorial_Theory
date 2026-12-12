import Std

/-! Chapter 12. Telescoping and bridge cancellation, comparison of circuits,
    affine parent decoding, and integer checks for the uniform ACV bound. -/
namespace Primorial.PathGauge

variable {α : Type}

def action (a : α → α → Int) (x : α) : List α → Int
  | [] => 0
  | y :: ys => a x y + action a y ys

def last (x : α) : List α → α
  | [] => x
  | y :: ys => last y ys

def shift (a : α → α → Int) (f : α → Int) (x y : α) :=
  a x y + f y - f x

theorem boundary (a : α → α → Int) (f : α → Int) (x : α) (ys : List α) :
    action (shift a f) x ys = action a x ys + f (last x ys) - f x := by
  induction ys generalizing x with
  | nil => simp [action, last]
  | cons y ys ih => rw [action, action, last, ih]; unfold shift; omega

theorem circulation (a : α → α → Int) (f : α → Int) (x : α) (ys : List α)
    (h : last x ys = x) : action (shift a f) x ys = action a x ys := by
  rw [boundary, h]; omega

theorem common_factor (a b c d : Rat) (h : a*d=b*c) (x y : Rat) :
    (x*a)*(y*d)=(x*b)*(y*c) := by grind

theorem sum_factor (p : Rat) (xs : List Rat) :
    (xs.map (fun x => p*x)).sum = p*xs.sum := by
  induction xs with
  | nil => simp
  | cons x xs ih => simp only [List.map, List.sum_cons, ih]; grind

theorem doob (a b h k p q : Rat) (ha : b*q = p*a) (hb : k = q*h) :
    b*k = p*(a*h) := by grind

theorem two_paths (u v t : Int) (h₁ : u+t=0) (h₂ : v+t=0) : u=v := by omega

theorem potential (u d v t : Int) (h₁ : u+d+t=0) (h₂ : v+t=0) :
    d=v-u := by omega

theorem repeat_cost (a : Int) (m n : Nat) :
    a*((m+1 : Nat):Int)*n - a*(m:Int)*n = a*n := by
  simp only [Int.natCast_add, Int.cast_ofNat_Int]; grind

theorem periods (a b m n : Int) (hm : 0 < m) (hn : 0 < n)
    (h : a*n=b*m) : (a=0 ↔ b=0) := by
  constructor
  · intro k
    subst a
    rw [Int.zero_mul] at h
    exact (Int.mul_eq_zero.mp h.symm).resolve_right (by omega)
  · intro k
    subst b
    rw [Int.zero_mul] at h
    exact (Int.mul_eq_zero.mp h).resolve_right (by omega)

theorem common_rate (a b m n r : Rat) (h : a*n=b*m)
    (hm : 0<m) (ha : a=r*m) : b=r*n := by
  have he : b*m=(r*n)*m := by grind
  grind

theorem square_obstruction (a b c d : Int) :
    ¬ (a-c=1 ∧ a-d=0 ∧ b-c=0 ∧ b-d=0) := by omega

theorem inverse_steps (i : Nat) :
    2*(3*i)=3*(2*i) ∧ 4*(3*i+1)=3*(4*i+1)+1 ∧ 4*(i+1)=4*i+3+1 := by omega

theorem shift_bound (w z a d : Nat) (hw : 3*w ≤ 4^d-1) (hz : z ≤ 4^d)
    (ha : 1 ≤ a) : 3*(a*w+z) ≤ a*(4^(d+1)-1) := by
  have hb : 3*w+1 ≤ 4^d := by
    have hu : 0 < 4^d := Nat.pow_pos (by decide)
    omega
  have hc := Nat.mul_le_mul_left a hb
  have hd := Nat.mul_le_mul_right (4^d) ha
  have he : 4^(d+1)-1+1=4^d*4 := by
    rw [Nat.pow_succ]
    have hu : 0 < 4^d := Nat.pow_pos (by decide)
    omega
  have hf := congrArg (fun t => a*t) he
  grind

theorem block_limit (x w g n : Nat) (hx : x < 2*n) (hw : 3*w ≤ g*n) :
    3*(g*x+w) ≤ 7*g*n := by
  have hi := Nat.mul_le_mul_left g (Nat.le_of_lt hx)
  grind

theorem moment_bounds :
    2*12248^2 > 3*10000^2 ∧ 4*8661^2 > 3*10000^2 ∧
    2*12248+8661+5000 < 4*9540 ∧
    954^2*10000^3 < 9692^3*1000^2 ∧ 21*4^3 < 4*7^3 := by decide

theorem tail_ratios :
    100 * 9692^50 < 21 * 10000^50 ∧ 6*17*100-3*17 ≥ 100*100 ∧
    3*50 < 2^50 ∧ 300 < 2^50 := by decide

theorem exp_bound :
    24*1000^4 + 24*694*1000^3 + 12*694^2*1000^2 +
      4*694^3*1000 + 694^4 > 48*1000^4 := by decide

theorem uniform_loss :
    (102:Rat)*694/9000 + 17/100*(1/100+7/2*(21/100)/(1-9692/10000)) < 12 := by
  decide +kernel

theorem three_edges (u : Nat) :
    6*(4*u+3)-2 = 4*(6*(u+1)-2) ∧
    3*(6*(2*(u+1))-2)=2*(6*(3*(u+1))-3) ∧
    3*(6*(4*u+1)-2)=4*(6*(3*u+1)-3) := by omega

theorem c_loop (f : Int) : f-f ≠ -1 := by omega

theorem ratio_product (a b c x y z : Nat)
    (h : a*y=b*x) (k : b*z=c*y) :
    a*y*z=c*y*x := by grind

theorem standard_power : (9:Rat)/8*12 = 27/2 := by decide +kernel

#print axioms boundary
#print axioms circulation
#print axioms common_factor
#print axioms sum_factor
#print axioms doob
#print axioms two_paths
#print axioms potential
#print axioms repeat_cost
#print axioms periods
#print axioms common_rate
#print axioms square_obstruction
#print axioms inverse_steps
#print axioms shift_bound
#print axioms block_limit
#print axioms moment_bounds
#print axioms tail_ratios
#print axioms exp_bound
#print axioms uniform_loss
#print axioms three_edges
#print axioms c_loop
#print axioms ratio_product
#print axioms standard_power

end Primorial.PathGauge
