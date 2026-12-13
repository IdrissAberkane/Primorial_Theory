import Std

/-! Disintegration into cycles and examples of exact mixed-radix coverage. -/
namespace Primorial.RadixTiling

theorem period (i j : Nat) : (8*i)%12 = (8*j)%12 ↔ i%3 = j%3 := by omega

theorem quotient (j k : Nat) : (8*j+k)%4 = k%4 := by omega

theorem peel (a q t : Nat) : a*(q*t) = (a*q)*t := (Nat.mul_assoc _ _ _).symm

theorem unique_lift (a b c d : Nat) (ha : a < 3) (hc : c < 3)
    (hb : b < 4) (hd : d < 4) :
    (8*a+3*b)%12 = (8*c+3*d)%12 ↔ a=c ∧ b=d := by omega

theorem telescoping (a b c m n : Nat) (h : a=m*b) (k : b=n*c) :
    a = m*n*c := by rw [h,k,Nat.mul_assoc]

theorem tile (m n a b : Nat) : m*a*(n*b) = (m*n)*(a*b) := by ac_rfl

theorem minimal (m k : Nat) (h : 0 < k) : m ≤ m*k := by
  simpa using Nat.mul_le_mul_left m (show 1 ≤ k from h)

theorem final_clock (a b : Nat) :
    (4*a+6*b)%12%2 = 0 := by omega

theorem common_period (a : Nat) :
    (6 ∣ a ∧ 4 ∣ a) ↔ 12 ∣ a := by omega

theorem repeated :
    let a := (List.range 3).flatMap fun i => (List.range 2).map fun j => (8*i+3*j)%12
    (List.range 12).map (fun r => a.count r) = [1,0,0,1,1,0,0,1,1,0,0,1] := by decide

theorem costs (a b : Nat) (h : a ≤ b) : 2*a+3*b ≤ 5*b := by omega

theorem seven_cover (r : Nat) (h : r < 7) :
    ∃ i j : Nat, i < 3 ∧ j < 3 ∧ i+3*j = r := by
  exact ⟨r%3, r/3, by omega, by omega, by omega⟩

theorem seven_uniform (i j : Nat) (hi : 1 ≤ i) (hj : 1 ≤ j)
    (h : 7 ∣ i ∨ 7 ∣ j) : 6 ≤ i-1+(j-1) := by omega

#print axioms period
#print axioms quotient
#print axioms peel
#print axioms unique_lift
#print axioms telescoping
#print axioms tile
#print axioms minimal
#print axioms final_clock
#print axioms common_period
#print axioms repeated
#print axioms costs
#print axioms seven_cover
#print axioms seven_uniform

end Primorial.RadixTiling
