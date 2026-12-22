import Std

/-! Algebra for the factor extension test. These checks cover arithmetic
    steps of the argument. They make no assumption on a limiting population. -/
namespace Primorial.Edition.FactorExtension

-- No good triple contains both letters, so the two multiplicities occur
-- only linearly. One may merge onto a single letter with no loss.
theorem transfer (a b u v c : Nat) :
    c + a*u + b*v ≤ c + (a+b)*u ∨ c + a*u + b*v ≤ c + (a+b)*v := by
  by_cases h : v ≤ u
  · have l := Nat.mul_le_mul_left b h
    left
    grind
  · have l := Nat.mul_le_mul_left a (show u ≤ v by omega)
    right
    grind

-- If every pair in the support appears, four or more positive letters
-- give two incompatible completions. All variables are on a log scale.
theorem extremes (a b c d s t h top : Rat)
    (low : top - h ≤ a+b+s) (high : t+c+d ≤ top)
    (least : a ≤ t) (greatest : s ≤ d) : c-b ≤ h := by grind

def balanced (n : Nat) := (n/3)*((n+1)/3)*((n+2)/3)

theorem balance (u x y z : Nat) (hx : x ≤ y) (hy : y ≤ z) (hu : z ≤ x+u) :
    x*y*z ≤ balanced (x+y+z) := by
  induction u generalizing x y z with
  | zero =>
    have e₁ : (x+y+z)/3=x := by omega
    have e₂ : (x+y+z+1)/3=y := by omega
    have e₃ : (x+y+z+2)/3=z := by omega
    simp [balanced,e₁,e₂,e₃]
  | succ u ih =>
    by_cases h : z ≤ x+1
    · have e₁ : (x+y+z)/3=x := by omega
      have e₂ : (x+y+z+1)/3=y := by omega
      have e₃ : (x+y+z+2)/3=z := by omega
      simp [balanced,e₁,e₂,e₃]
    · have t : x*z ≤ (x+1)*(z-1) := by
        have eq : z = z-1+1 := by omega
        calc
          x*z = x*(z-1+1) := congrArg (x*·) eq
          _ ≤ (x+1)*(z-1) := by
            rw [Nat.mul_add, Nat.add_mul, Nat.mul_one, Nat.one_mul]
            omega
      have bound := Nat.mul_le_mul_right y t
      by_cases h₁ : y=x
      · have step := ih y (x+1) (z-1) (by omega) (by omega) (by omega)
        rw [show y+(x+1)+(z-1)=x+y+z by omega] at step
        calc
          x*y*z = x*z*y := by grind
          _ ≤ (x+1)*(z-1)*y := bound
          _ = y*(x+1)*(z-1) := by grind
          _ ≤ _ := step
      · by_cases h₂ : y=z
        · have step := ih (x+1) (z-1) y (by omega) (by omega) (by omega)
          rw [show x+1+(z-1)+y=x+y+z by omega] at step
          calc
            x*y*z = x*z*y := by grind
            _ ≤ (x+1)*(z-1)*y := bound
            _ ≤ _ := step
        · have step := ih (x+1) y (z-1) (by omega) (by omega) (by omega)
          rw [show x+1+y+(z-1)=x+y+z by omega] at step
          calc
            x*y*z = x*z*y := by grind
            _ ≤ (x+1)*(z-1)*y := bound
            _ = (x+1)*y*(z-1) := by grind
            _ ≤ _ := step

-- Lower bounds on variation after restriction to the good event.
theorem event (p d g q : Rat) (hd : p = 1-d) (hq : q ≤ g) :
    1-g-d ≤ p-q := by grind

example : balanced 3 = 1 ∧ balanced 4 = 2 ∧ balanced 5 = 4 ∧
    balanced 6 = 8 ∧ balanced 7 = 12 := by decide +kernel

-- Sampling three of three different letters independently and uniformly.
example : (3:Rat)*2*1/3^3 = 2/9 ∧ 1-(2:Rat)/9 = 7/9 := by decide +kernel

end Primorial.Edition.FactorExtension
