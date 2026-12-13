import Std

/-! Cubes of translated packets. Fourier amplitudes are represented by real
and imaginary numerators. The optimization checks clear positive denominators. -/
namespace Primorial.CubeBoundary

theorem phase_product (a b c d : Int) :
    (a*c-b*d)^2+(a*d+b*c)^2 = (a^2+b^2)*(c^2+d^2) := by grind

theorem half_turn (x y r : Int) (h : x^2+y^2 = r^2) :
    (r+x)^2+y^2 = 2*r*(r+x) := by grind

theorem disjoint (x y u v s : Int) (hx : x ≤ v) (hy : u ≤ y) (hs : v-u < s) :
    x < y+s := by omega

def move (q : Nat) (xs : List Nat) (h : Nat) :=
  xs ++ xs.map (fun x => (x+h)%q)

def bins (q : Nat) (xs : List Nat) := (List.range q).map (fun i => xs.count i)

theorem first_pair : bins 7 (move 7 (move 7 [0,1] 1) 2) = [1,2,2,2,1,0,0] := by decide

theorem average_charge (a b c x y z : Int) :
    a*(x+y)+b*(y+z)+c*(z+x) = x*(a+c)+y*(a+b)+z*(b+c) := by grind

theorem witness (xs : List Int) (n : Int) (hne : xs ≠ [])
    (h : xs.sum ≤ (xs.length : Int)*n) : ∃ x ∈ xs, x ≤ n := by
  induction xs with
  | nil => contradiction
  | cons x ys ih =>
      by_cases hx : x ≤ n
      · exact ⟨x, by simp, hx⟩
      simp only [List.sum_cons, List.length_cons, Int.natCast_add, Int.natCast_one,
        Int.add_mul, Int.one_mul] at h
      have hy : ys ≠ [] := by
        intro he
        subst ys
        simp at h
        omega
      obtain ⟨y, hm, le⟩ := ih hy (by omega)
      exact ⟨y, List.mem_cons_of_mem _ hm, le⟩

theorem separator (a b t : Int) (ha : a ≤ t) (hb : t < b) :
    (b-t)*(a-t) ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) (by omega)

theorem dyadic (j m : Nat) (h : j < 2*m) :
    j%m < m ∧ j/m ≤ 1 ∧ j%m+m*(j/m) = j := by
  refine ⟨Nat.mod_lt _ (by omega), ?_, Nat.mod_add_div _ _⟩
  have : j/m < 2 := (Nat.div_lt_iff_lt_mul (by omega)).2 (by omega)
  omega

theorem flatten (x y : Int) (h : y+2 ≤ x) :
    (x-1)^2+(y+1)^2 < x^2+y^2 := by grind

theorem best_column (p q r : Int) :
    p*((p-r)*q^2+r*(q+1)^2)-(p*q+r)^2 = r*(p-r) := by grind

theorem second_pair : bins 7 (move 7 (move 7 [0,1] 2) 4) = [2,1,1,1,1,1,1] := by decide

theorem third_pair : bins 7 (move 7 (move 7 [0,1] 3) 6) = [2,1,1,2,1,0,1] := by decide

theorem three_costs : (34:Nat)+6+20 = 3*20 := by decide

theorem sixth_root (a b : Nat) (ha : 1 ≤ a) : 3 ≤ 3^a * 4^b := by
  have p : 0 < 4^b := Nat.pow_pos (by decide)
  have w : 3^1 ≤ 3^a := Nat.pow_le_pow_right (by decide) ha
  have m := Nat.mul_le_mul_left (3^a) (show 1 ≤ 4^b from p)
  rw [Nat.mul_one] at m
  omega

theorem mix_six (t a b c : Int) :
    2*(t-1)*(b+3*c)+(t-1)*(4*b)+6*(t*a+b+c) = 6*t*(a+b+c) := by grind

theorem force_six (t : Int) :
    t+3*t = 4*t ∧ t*2+t+t = 4*t := by omega

theorem strict_gap (t : Int) (h : 4 < t) : 8*(t+1) < 10*t := by omega

theorem hard_mass (m : Int) :
    6*((3*m)^2+3*(m-2)^2)-(6*(m-1))^2 = 36*(1+m^2) := by grind

def hard : List Nat := [0,0,0,0,0,0,1,3,5]

theorem hard_pair : bins 6 (move 6 (move 6 hard 2) 2) = [6,4,12,4,6,4] := by decide

#print axioms phase_product
#print axioms half_turn
#print axioms disjoint
#print axioms first_pair
#print axioms average_charge
#print axioms witness
#print axioms separator
#print axioms dyadic
#print axioms flatten
#print axioms best_column
#print axioms second_pair
#print axioms third_pair
#print axioms three_costs
#print axioms sixth_root
#print axioms mix_six
#print axioms force_six
#print axioms strict_gap
#print axioms hard_mass
#print axioms hard_pair

end Primorial.CubeBoundary
