import Std

/-! Arithmetic components of the independent side replacement and expenditure laws. -/
namespace Primorial.MasterBoxes

theorem residual_count (r erased : Nat) (h : erased < r) : 0 < r-erased := by omega

theorem flat_factor (a b k : Int) (h : a = 0) :
    ((1-k)*a+k*b) = k*b := by rw [h]; grind

theorem flat_triangle :
    [(0,1,1),(1,0,1),(1,1,0)].all
      (fun p : Nat × Nat × Nat => decide (p.1+p.2.1+p.2.2 = 2)) = true := by decide

theorem centred_mix (a b u k n : Int) :
    (n-k)*a+k*b-n*u = (n-k)*(a-u)+k*(b-u) := by grind

theorem fixed_leading (a b c d t : Int) :
    (1-t)*t^2*a + (1-t)*t^2*b + (1-t)*t^2*c + t^3*d =
    t^2*(a+b+c) + t^3*(d-a-b-c) := by grind

theorem shared_switch (u p t : Int) :
    (1-t)*u+t*p-u = t*(p-u) := by grind

theorem union_three (s t u : Int) :
    s*t*(1-u)+s*u*(1-t)+t*u*(1-s)+s*t*u =
    s*t+s*u+t*u-2*s*t*u := by grind

theorem triangle_energy (a b c f : Int) :
    (a-1)+(b-1)+(c-1)+(f-a-b-c+2) = f-1 := by omega

theorem surplus (n t : Int) (ht : 0 ≤ t) (h : 3*t ≤ 2*n) :
    0 ≤ 2*n - 3*t ∧ 0 ≤ 4*n - 5*t ∧ 0 ≤ 5*n - 6*t := by omega

theorem triangle_total (n t : Int) :
    (7*n+22*t)+6*(2*n-3*t)+2*(4*n-5*t)+(5*n-6*t) = 32*n-12*t := by omega

theorem triangle_middle : 2^2*3^2*5^2 = 15*10*6 ∧
    60*(2*32-12) = 13*(30*2^3) := by decide

theorem layer_count (j v l : Nat) :
    (v < j ∧ j-v ≤ l) ↔ (v+1 ≤ j ∧ j ≤ v+l) := by omega

theorem first_visible (before small r : Nat) (h : small ≤ before) (g : before < r) :
    small < r := by omega

theorem tower_product (q a r : Nat) : q^(a*r) = (q^a)^r := Nat.pow_mul _ _ _

theorem assigned_lengths :
    2*15 = 30 ∧ 3*10 = 30 ∧ 5*6 = 30 ∧
    15*10*6 = 30^2 ∧ 12*6*2 = 12^2 := by decide

end Primorial.MasterBoxes
#print axioms Primorial.MasterBoxes.residual_count
#print axioms Primorial.MasterBoxes.flat_factor
#print axioms Primorial.MasterBoxes.flat_triangle
#print axioms Primorial.MasterBoxes.centred_mix
#print axioms Primorial.MasterBoxes.fixed_leading
#print axioms Primorial.MasterBoxes.shared_switch
#print axioms Primorial.MasterBoxes.union_three
#print axioms Primorial.MasterBoxes.triangle_energy
#print axioms Primorial.MasterBoxes.surplus
#print axioms Primorial.MasterBoxes.triangle_total
#print axioms Primorial.MasterBoxes.triangle_middle
#print axioms Primorial.MasterBoxes.layer_count
#print axioms Primorial.MasterBoxes.first_visible
#print axioms Primorial.MasterBoxes.tower_product
#print axioms Primorial.MasterBoxes.assigned_lengths
