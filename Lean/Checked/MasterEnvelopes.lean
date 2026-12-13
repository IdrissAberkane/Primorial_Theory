import Std

/-! Arithmetic for common constraints, whole batches, and transport of differences. -/
namespace Primorial.MasterEnvelopes

theorem price (f a b x y : Int) :
    f = a*x + b*y + (f-a*x-b*y) := by omega

theorem signed_price (p m : Nat) : p-m ≤ p+m := by omega

theorem six_margins : 2+0+1=3 ∧ 1+0+2=3 ∧
    2+0=2 ∧ 1+1=2 ∧ 0+2=2 ∧ 2-1=1 := by decide

theorem dual_add (s t u v a b c : Int)
    (h : s ≤ c*u+a) (k : t ≤ c*v+b) (g : a+b ≤ 0) :
    s+t ≤ c*(u+v) := by rw [Int.mul_add]; omega

theorem budget (a b : Nat) (h : b ≤ a) :
    8*(3*b) ≤ 3*(2*a+6*b) := by omega

theorem pay_output (a b : Nat) (h : 6*b ≤ 2*a) :
    4*(3*b) ≤ 2*a+6*b := by omega

theorem tight (a b : Nat) (h : 8*(3*b) = 3*(2*a+6*b)) :
    a=b := by omega

theorem batch_add (a b x y r : Int) :
    (r*a-x)+(r*b-y) = r*(a+b)-(x+y) := by grind

theorem repeat_size (m d n : Nat) : m+d*n = m+n*d := by rw [Nat.mul_comm d]

theorem replace_yield (d n y z a : Nat) (h : d*y ≤ n*z) :
    a+d*y ≤ a+n*z := by omega

theorem compare_losses (a b x y u : Int) :
    a*(u+y)-b*(u+x) = (a-b)*u + (a*y-b*x) := by grind

theorem odd_gap (n : Int) :
    3*(8*n-4)-8*(3*(n-1))=12 := by grind

theorem product_loss (a b x y z : Nat) (h : y ≤ a*x) (g : z ≤ b*y) :
    z ≤ b*a*x := by
  rw [Nat.mul_assoc]
  exact Nat.le_trans g (Nat.mul_le_mul_left b h)

theorem six_cells (a b c d e f : Int) :
    (a+c+e)+(d+f+b) = a+b+c+d+e+f := by omega

theorem opposite_signs (a b : Nat) (h : b ≤ a) :
    a+b = (a-b)+2*b := by omega

end Primorial.MasterEnvelopes
#print axioms Primorial.MasterEnvelopes.price
#print axioms Primorial.MasterEnvelopes.signed_price
#print axioms Primorial.MasterEnvelopes.six_margins
#print axioms Primorial.MasterEnvelopes.dual_add
#print axioms Primorial.MasterEnvelopes.budget
#print axioms Primorial.MasterEnvelopes.pay_output
#print axioms Primorial.MasterEnvelopes.tight
#print axioms Primorial.MasterEnvelopes.batch_add
#print axioms Primorial.MasterEnvelopes.repeat_size
#print axioms Primorial.MasterEnvelopes.replace_yield
#print axioms Primorial.MasterEnvelopes.compare_losses
#print axioms Primorial.MasterEnvelopes.odd_gap
#print axioms Primorial.MasterEnvelopes.product_loss
#print axioms Primorial.MasterEnvelopes.six_cells
#print axioms Primorial.MasterEnvelopes.opposite_signs
