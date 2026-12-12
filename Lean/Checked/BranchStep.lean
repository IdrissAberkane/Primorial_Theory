import Std

/-! CH11.THM009. The two legal horizontal cylinders, V and scale-one weights. -/

namespace Primorial.BranchStep

theorem branches (j : Int) :
    (2*(3*j+2)-1)/3 = 2*j+1 ∧ (4*(3*j+1)-1)/3 = 4*j+1 ∧
    4*(3*j+2)+1 = 12*j+9 ∧ 4*(3*j+1)+1 = 12*j+5 ∧
    4*(3*j)+1 = 12*j+1 := by omega

theorem cancel_two {q d : Int} (hq : q % 2 = 1) :
    q ∣ 2*d ↔ q ∣ d := by
  constructor
  · rintro ⟨m, hm⟩
    have he : m % 2 = 0 := by
      have hh := congrArg (fun z : Int => z % 2) hm
      change 2*d % 2 = q*m % 2 at hh
      rw [Int.mul_emod q m 2, hq, Int.one_mul, Int.emod_emod] at hh
      omega
    obtain ⟨k, rfl⟩ := Int.dvd_of_emod_eq_zero he
    rw [Int.mul_left_comm q 2] at hm
    exact ⟨k, Int.eq_of_mul_eq_mul_left (by decide : (2:Int) ≠ 0) hm⟩
  · exact fun h => Int.dvd_mul_of_dvd_right h

theorem permutations (q i j : Int) (hq : q % 2 = 1) :
    ((2*i+1) % q = (2*j+1) % q ↔ i % q = j % q) ∧
    ((4*i+1) % q = (4*j+1) % q ↔ i % q = j % q) := by
  have hd : 4*(i-j) = 2*(2*(i-j)) := by omega
  simp only [Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero,
    Int.add_sub_add_right, ← Int.mul_sub, hd, cancel_two hq, iff_self, and_self]

theorem cylinder (q i j r : Int) :
    (3*i+r) % (3*q) = (3*j+r) % (3*q) ↔ i % q = j % q := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, Int.emod_eq_emod_iff_emod_sub_eq_zero,
    ← Int.dvd_iff_emod_eq_zero, ← Int.dvd_iff_emod_eq_zero, Int.add_sub_add_right,
    ← Int.mul_sub]
  exact ⟨Int.dvd_of_mul_dvd_mul_left (by decide : (3:Int) ≠ 0), Int.mul_dvd_mul_left 3⟩

theorem offspring (q : Nat) :
    3*q + q + q = 5*q ∧ 3*(5*q) = 5*(3*q) := by omega

theorem scale_one :
    (1/4 : Rat) + (1/3)*(3/2) + (1/3)*(3/4) = 1 ∧
    (1/3 : Rat)*(3/2) = 1/2 ∧ (1/3 : Rat)*(3/4) = 1/4 := by decide +kernel

def row : List Nat := (List.range 27).map (fun i => 5+2*i)

def children (x : Nat) : List Nat :=
  [4*x+1] ++ (if x % 3 = 2 then [(2*x-1)/3]
    else if x % 3 = 1 then [(4*x-1)/3] else [])

def countMod (xs : List Nat) (q b : Nat) :=
  (xs.filter (fun x => x % q == b)).length

theorem example_input :
    row.length = 27 ∧ (List.range 27).all (fun b => countMod row 27 b == 1) = true := by
  decide

theorem example_output :
    (row.flatMap children).length = 45 ∧ ¬ 27 ∣ (row.flatMap children).length ∧
    (List.range 9).all (fun b => countMod (row.flatMap children) 9 b == 5) = true := by
  decide

end Primorial.BranchStep

#print axioms Primorial.BranchStep.branches
#print axioms Primorial.BranchStep.cancel_two
#print axioms Primorial.BranchStep.permutations
#print axioms Primorial.BranchStep.cylinder
#print axioms Primorial.BranchStep.offspring
#print axioms Primorial.BranchStep.scale_one
#print axioms Primorial.BranchStep.example_input
#print axioms Primorial.BranchStep.example_output
