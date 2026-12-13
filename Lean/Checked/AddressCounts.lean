import Std

/-! Arithmetic of counts, collisions and quotients. -/
namespace Primorial.AddressCounts

theorem extra (S m M : Nat) (h : S ≤ M) :
    S*m-M ≤ S*(m-1) := by
  rw [Nat.mul_sub, Nat.mul_one]
  omega

theorem packed (S e : Nat) :
    S*(e+1) - (S+e) = (S-1)*e := by
  rw [Nat.mul_add, Nat.mul_one, Nat.sub_mul, Nat.one_mul]
  omega

theorem width (L u v x : Nat) (h : u ≤ x) :
    x-u < L-v ↔ x < u+(L-v) := by omega

theorem offset_count (L u v : Nat) :
    L-u-v = L-(u+v) := by omega

theorem pair_inverse (ones twos : Nat) :
    (ones+2*twos) - twos = ones+twos := by omega

theorem box_hist :
    let a := (List.range 3).flatMap fun t => (List.range 3).map fun u => t+2*u
    (List.range 7).map (fun r => a.count r) = [1,1,2,1,2,1,1] ∧
    (List.range 5).map (fun r => (a.map (·%5)).count r) = [2,2,2,1,2] := by
  decide

theorem split (x b m r : Nat) (h : x = b*m+r) (hr : r < m) :
    x%m = r := by
  rw [h, Nat.mul_comm b m, Nat.mul_add_mod, Nat.mod_eq_of_lt hr]

theorem six_period (i j : Nat) :
    (4*i)%6 = (4*j)%6 ↔ i%3 = j%3 := by omega

theorem union_hist :
    let a := List.range 4 ++ (List.range 4).map (·+9)
    (List.range 5).map (fun r => (a.map (·%5)).count r) = [2,2,2,1,1] := by
  decide

theorem joint_progression (x : Nat) :
    x%4 = 1 ∧ x%6 = 3 ↔ x%12 = 9 := by omega

theorem clipped (x : Nat) (h : x ≤ 25) :
    x%4 = 1 ∧ x%6 = 3 ↔ x = 9 ∨ x = 21 := by omega

theorem inclusion (p q both : Nat) (h : both ≤ p) :
    p + q - both + both = p + q := by omega

#print axioms extra
#print axioms packed
#print axioms width
#print axioms offset_count
#print axioms pair_inverse
#print axioms box_hist
#print axioms split
#print axioms six_period
#print axioms union_hist
#print axioms joint_progression
#print axioms clipped
#print axioms inclusion

end Primorial.AddressCounts
