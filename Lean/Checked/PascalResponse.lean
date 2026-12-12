import Std

/-! Chapter 11. Arithmetic behind the vertical Gibbs law and the phase bound.
The analytic limits are in the manuscript. -/
namespace Primorial.PascalResponse

theorem slot_split (t R : Nat) :
    t % R + R * (t / R) = t := Nat.mod_add_div t R

theorem packet (a R j q n : Nat) :
    a + R*(j + q*n) = a + R*j + (R*q)*n := by grind

theorem geometric_moments (w m s : Rat) (h : m = w * (1+m))
    (h₂ : s = w * (1+2*m+s)) :
    (1-w)^2 * (s-m^2) = w := by grind

theorem scale_variance (m s R a : Rat) :
    a^2 + 2*a*R*m + R^2*s - (a+R*m)^2 = R^2*(s-m^2) := by grind

theorem mixture (p b : Rat) (q : Nat) :
    (q : Rat) * b + (p - (q : Rat)*b) = p := by grind

theorem exact_remainder (t q : Rat) (n : Nat) :
    (n : Rat) * (t-q) = (n : Rat)*t - (n : Rat)*q := by
  grind

theorem survival (p : Nat → Nat) (a : Nat) (xs : List Nat)
    (h : ∀ i ∈ xs, p i ≤ a*i) :
    (xs.map p).prod ≤ a^xs.length * xs.prod := by
  induction xs with
  | nil => simp
  | cons i xs ih =>
    simp only [List.map_cons, List.prod_cons, List.length_cons, Nat.pow_succ]
    have step := Nat.mul_le_mul (h i (by simp)) (ih (fun j hj => h j (by simp [hj])))
    rw [show (a*i) * (a^xs.length * xs.prod) =
      a^xs.length * a * (i*xs.prod) by grind] at step
    exact step

theorem triangle (n : Nat) :
    2 * (List.range n).sum = n * (n - 1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [List.range_succ, List.sum_append, List.sum_singleton, Nat.mul_add, ih]
    cases n with
    | zero => rfl
    | succ n => simp only [Nat.succ_sub_one]; grind

theorem clock_lift (a d : Nat) :
    (1+3^(d+1)*a)^3 =
    1+3^(d+2)*(a+3^(d+1)*a^2+3^(2*d+1)*a^3) := by
  rw [Nat.pow_succ 3 (2*d), Nat.two_mul d, Nat.pow_add 3 d d]
  rw [Nat.pow_succ 3 (d+1), Nat.pow_succ 3 d]
  generalize 3^d = x
  grind

theorem clock_unit (a d : Nat) :
    (a+3^(d+1)*a^2+3^(2*d+1)*a^3)%3 = a%3 := by
  rw [Nat.pow_succ 3 d, Nat.pow_succ 3 (2*d)]
  simp [Nat.add_mod, Nat.mul_mod]

theorem trit_norm (u v w : Rat) :
    (u-w)^2 - (u-w)*(v-w) + (v-w)^2 =
    ((u-v)^2+(u-w)^2+(v-w)^2)/2 := by grind

theorem slope_mod (h j : Int) :
    (4*h+j) % 3 = (h+j) % 3 := by omega

theorem cube_difference (a b : Nat) :
    (a+b)^3 - a^3 = 3*a^2*b + 3*a*b^2 + b^3 := by
  have eq : (a+b)^3 = a^3 + (3*a^2*b + 3*a*b^2 + b^3) := by grind
  rw [eq]
  omega

theorem half_launch (Z b : Nat) (hz : 4 ≤ Z) (hb : 2 ≤ b) :
    3*Z ≤ 2*(b*(Z-1)) := by
  have h := Nat.mul_le_mul_right (Z-1) hb
  omega

theorem prefix_increment (u v : Rat) : u*v-u = u*(v-1) := by grind

theorem remainder_order (b m i : Nat) (hi : i ≤ m) :
    b^(i+1) * b^(m-i) = b^(m+1) := by
  rw [← Nat.pow_add, show i+1+(m-i)=m+1 by omega]

theorem normalizing (d e s h : Rat) :
    (d+e) - (1+s)*h = (d-h)+(e-s*h) := by grind

end Primorial.PascalResponse
#print axioms Primorial.PascalResponse.slot_split
#print axioms Primorial.PascalResponse.packet
#print axioms Primorial.PascalResponse.geometric_moments
#print axioms Primorial.PascalResponse.scale_variance
#print axioms Primorial.PascalResponse.mixture
#print axioms Primorial.PascalResponse.exact_remainder
#print axioms Primorial.PascalResponse.survival
#print axioms Primorial.PascalResponse.triangle
#print axioms Primorial.PascalResponse.clock_lift
#print axioms Primorial.PascalResponse.clock_unit
#print axioms Primorial.PascalResponse.trit_norm
#print axioms Primorial.PascalResponse.slope_mod
#print axioms Primorial.PascalResponse.cube_difference
#print axioms Primorial.PascalResponse.half_launch
#print axioms Primorial.PascalResponse.prefix_increment
#print axioms Primorial.PascalResponse.remainder_order
#print axioms Primorial.PascalResponse.normalizing
