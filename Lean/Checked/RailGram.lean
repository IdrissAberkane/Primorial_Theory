import Std

/-! Signed sums, residual intersections, floor indicators and cyclic second differences. -/
namespace Primorial.RailGram

theorem cancel (p m : Nat) :
    (p-m)+(m-p)+2*min p m = p+m := by omega

theorem prefix_sum (u v w : Int) :
    (u-v)+(v-w)+w = u := by omega

theorem union_count (n a b : Nat) (h : b ≤ a) : n+a-b = n+(a-b) := by omega

theorem centre (q x y a b : Int) :
    (q*x-a)*(q*y-b) = q*(q*x*y-x*b-y*a)+a*b := by grind

theorem gram (s t a b c : Int) :
    s*(a*s+b*t)+t*(b*s+c*t) = a*s^2+2*b*s*t+c*t^2 := by grind

theorem seven : (7 : Int)*2-3*4 = 2 ∧ (7 : Int)*1-3*4 = -5 := by decide

theorem indicator (z : Nat) :
    1+z/7-(z+3)/7 = if z%7 < 4 then 1 else 0 := by split <;> omega

theorem column (s t : Nat) :
    7*s ≤ 3*t+2 ↔ (7*s+2-2)/3 ≤ t := by omega

theorem quotient (a b m t : Int) :
    (a+m)*t+b = a*t+b+m*t := by grind

theorem laplace (q t : Int) :
    2*t*(q-t)-(t-1)*(q-(t-1))-(t+1)*(q-(t+1)) = 2 := by grind

theorem seam (q : Int) :
    -(q-1)-(q-1) = 2-2*q := by omega

theorem prefix_squares (a b c : Int) :
    3*(a^2+b^2+c^2)-(a+b+c)^2 = (a-b)^2+(a-c)^2+(b-c)^2 := by grind

#print axioms cancel
#print axioms prefix_sum
#print axioms union_count
#print axioms centre
#print axioms gram
#print axioms seven
#print axioms indicator
#print axioms column
#print axioms quotient
#print axioms laplace
#print axioms seam
#print axioms prefix_squares

end Primorial.RailGram
