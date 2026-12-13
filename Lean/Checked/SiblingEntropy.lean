import Std

/-! Chapter 19 G. Integer parts of the conditional trit argument. -/
namespace Primorial.SiblingEntropy

theorem affine_step (y P B t : Int) :
    3*(P*y+B)+t = 3*P*y+(3*B+t) := by grind

theorem append_block (a b c d e f g : Int) :
    a*(b*c+d)+e*(f+g) = a*b*c + (a*d+e*f) + e*g := by grind

theorem first_gap (u v t : Int) :
    (2*u+1)*t + 2*v*t = (2*(u+v)+1)*t := by grind

theorem parity_decode (p z : Int) : (3*p+2*z)%2 = p%2 := by omega

theorem next_observation (x y b t : Int) :
    3*(x+y)+t-(3*x+b) = 3*y+t-b := by omega

theorem fibre_reflect (M a h r t : Int) :
    M*a-(r+M*h) = M*(a-h)-r ∧
    M*a-(r+M*(h+t)) = (M*a-(r+M*h))-M*t := by grind

theorem entropy_cancel (joint history low block : Int)
    (hj : joint = history + low + block) :
    joint - (history + low) = block := by omega

theorem prefix_shift (A B h t s : Int) :
    (A+B*(h+s*t)) - (A+B*h) = s*(B*t) := by grind

theorem binary_strip (x y u w : Int) (hx : u ≤ x) (hy : y < u+w) :
    y-x < w := by omega

theorem deficit_bound (s e h u b t : Int)
    (h1 : e-h ≤ s+u+b) (h2 : b ≤ e-t) : t-s ≤ h+u := by omega

theorem base_comparison :
    3^13 * 1000^24 < (1828 : Nat)^24 ∧ 2828^2 < 8 * 1000^2 := by decide

theorem growth_margin : (1733 : Nat)^2 > 3*1000^2 ∧ 1733 < 1828 := by decide

theorem telescope (s x y z : Int) :
    (s+x-y)+(s+y-z) = 2*s+x-z := by omega

theorem lower_sum (xs : List Int) (d : Int) (h : ∀ a ∈ xs, d ≤ a) :
    (xs.length : Int)*d ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have u := h a (by simp)
    have v := ih (fun b hb => h b (by simp [hb]))
    rw [List.sum_cons, List.length_cons, Int.natCast_succ, Int.add_mul, Int.one_mul]
    omega

theorem blocks (b r : Nat) (hr : 0 < r) :
    b/r*r ≤ b ∧ b < (b/r+1)*r := by
  constructor
  · exact Nat.div_mul_le_self b r
  · have u := Nat.mod_lt b hr
    have v := Nat.mod_add_div b r
    rw [Nat.add_mul, Nat.one_mul, Nat.mul_comm (b/r)]
    omega

theorem capacity (q total least : Int) :
    total - (total-q*least) = q*least := by omega

theorem local_gap (x q : Int) :
    (q-1) - x*(q-x) = (1-x)*(q-1-x) := by grind

theorem variance_pair (u v : Int) :
    2*(u*u+v*v) - (u+v)^2 = (u-v)^2 := by grind

theorem example_offsets :
    ([1,7,13,19].map fun i : Nat => (3+2^i)%27) = [5,23,14,5] := by decide

end Primorial.SiblingEntropy
#print axioms Primorial.SiblingEntropy.affine_step
#print axioms Primorial.SiblingEntropy.append_block
#print axioms Primorial.SiblingEntropy.first_gap
#print axioms Primorial.SiblingEntropy.parity_decode
#print axioms Primorial.SiblingEntropy.next_observation
#print axioms Primorial.SiblingEntropy.fibre_reflect
#print axioms Primorial.SiblingEntropy.entropy_cancel
#print axioms Primorial.SiblingEntropy.prefix_shift
#print axioms Primorial.SiblingEntropy.binary_strip
#print axioms Primorial.SiblingEntropy.deficit_bound
#print axioms Primorial.SiblingEntropy.base_comparison
#print axioms Primorial.SiblingEntropy.growth_margin
#print axioms Primorial.SiblingEntropy.telescope
#print axioms Primorial.SiblingEntropy.lower_sum
#print axioms Primorial.SiblingEntropy.blocks
#print axioms Primorial.SiblingEntropy.capacity
#print axioms Primorial.SiblingEntropy.local_gap
#print axioms Primorial.SiblingEntropy.variance_pair
#print axioms Primorial.SiblingEntropy.example_offsets
