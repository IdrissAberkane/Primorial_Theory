import Std

/-! CH11.PROP009. Period descent in inverse coordinates.
Choose a and c to represent the inverses of two and four at the starting modulus.
The algebra of the descent works for any pair of integer coefficients. -/
namespace Primorial.RankOne

def Period (f : Int → Int) (r : Nat) : Prop :=
  ∀ x y, (3:Int)^r ∣ x-y → f x = f y

def step (a c : Int) (f : Int → Int) (x : Int) :=
  f (a*(3*x+1)) + f (c*(3*x+1))

def power (a c : Int) : Nat → (Int → Int) → Int → Int
  | 0, f => f
  | n+1, f => power a c n (step a c f)

theorem lift {r : Nat} {x y : Int} (h : (3:Int)^r ∣ x-y) (a : Int) :
    (3:Int)^(r+1) ∣ a*(3*x+1)-a*(3*y+1) := by
  rw [← Int.mul_sub, Int.add_sub_add_right, ← Int.mul_sub, Int.pow_succ,
      Int.mul_comm ((3:Int)^r) 3]
  exact Int.dvd_mul_of_dvd_right (Int.mul_dvd_mul_left 3 h)

theorem descend (a c : Int) {r : Nat} {f : Int → Int} (h : Period f (r+1)) :
    Period (step a c f) r := by
  intro x y hxy
  unfold step
  rw [h _ _ (lift hxy a), h _ _ (lift hxy c)]

theorem collapse (a c : Int) (r : Nat) {f : Int → Int} (h : Period f r) (x y : Int) :
    power a c r f x = power a c r f y := by
  induction r generalizing f with
  | zero => exact h x y (by simp)
  | succ r ih => exact ih (descend a c h)

theorem double (a c b x : Int) :
    step a c (fun _ => b) x = 2*b := by
  unfold step
  change b+b = 2*b
  omega

theorem copies (a c b x : Int) (n : Nat) :
    power a c n (fun _ => b) x = 2^n*b := by
  induction n generalizing b with
  | zero => simp [power]
  | succ n ih =>
    have H : step a c (fun _ => b) = (fun _ => 2*b) := funext (double a c b)
    rw [power, H, ih, Int.pow_succ, Int.mul_assoc]

end Primorial.RankOne

#print axioms Primorial.RankOne.lift
#print axioms Primorial.RankOne.descend
#print axioms Primorial.RankOne.collapse
#print axioms Primorial.RankOne.double
#print axioms Primorial.RankOne.copies
