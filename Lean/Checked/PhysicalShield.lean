import Std

/-! Arithmetic fragments of the first-hit and seed protection proof. -/
namespace Primorial.PhysicalShield

def step (x : Nat) := if x % 2 = 0 then x / 2 else (3*x+1)/2

theorem even_shift (x h : Nat) (he : x%2=0) :
    step (x+2*h) = step x + h := by unfold step; repeat' first | split | omega

theorem odd_shift (x h : Nat) (he : x%2=1) :
    step (x+2*h) = step x + 3*h := by unfold step; repeat' first | split | omega

theorem v_excluded (n : Nat) : (4*(2*n+1)+1)%8 = 5 := by omega

def firstThree (x : Nat) := (x%2, step x%2, step (step x)%2)

theorem seeds : [1,3,7,5].map firstThree =
    [(1,0,1),(1,1,0),(1,1,1),(1,0,0)] := by decide

theorem large_power : (3:Nat)^19 > 2^30 := by decide

theorem peak_budget (h : Nat) (hp : 3^h ≤ 2^30) : h ≤ 18 := by
  by_cases ht : h ≤ 18
  · exact ht
  have b : 19 ≤ h := by omega
  have t := Nat.pow_le_pow_right (n := 3) (by decide : 0 < 3) b
  have m := large_power
  omega

theorem first_hit (h d : Nat) (a : h ≤ 18) (b : d ≤ 378) :
    h + d - 1 ≤ 395 := by omega

theorem guard : (3:Nat)^15*(2^54/2^15)+2^25 < 2^64 := by decide

theorem prefilter (a z t b m : Nat) (h : z ≤ t) (u : a*t+b < m) :
    a*z+b < m := by
  have g := Nat.mul_le_mul_left a h
  omega

theorem budget (paid need cap : Nat) (h : paid + need ≤ cap)
    (b : Nat) (k : b ≤ need) : paid + b ≤ cap := by omega

theorem residue_step (x : Nat) : (4*x+1)%3 = (x+1)%3 := by omega

theorem drop (n : Nat) (h : 30 ≤ n) :
    31 * n - 30 + (n-30)*(n-1) = n*n := by
  have a : n-30+30=n := by omega
  have b : n-1+1=n := by omega
  have t : (n-30)*(n-1)+30*(n-1)+(n-30)+30 = n*n := by
    calc
      _ = (n-30+30)*(n-1+1) := by grind
      _ = _ := by rw [a,b]
  omega

theorem geometric (p q : Int) :
    (q-p)*(q*q+p*q+p*p) = q^3-p^3 := by grind

theorem threshold : (10645:Nat)*100 < 12516*86 := by decide

theorem total_missing : (3:Nat)*1269*1000 < 39*12516*7897/1000 := by decide

end Primorial.PhysicalShield

#print axioms Primorial.PhysicalShield.even_shift
#print axioms Primorial.PhysicalShield.odd_shift
#print axioms Primorial.PhysicalShield.v_excluded
#print axioms Primorial.PhysicalShield.seeds
#print axioms Primorial.PhysicalShield.large_power
#print axioms Primorial.PhysicalShield.peak_budget
#print axioms Primorial.PhysicalShield.first_hit
#print axioms Primorial.PhysicalShield.guard
#print axioms Primorial.PhysicalShield.prefilter
#print axioms Primorial.PhysicalShield.budget
#print axioms Primorial.PhysicalShield.residue_step
#print axioms Primorial.PhysicalShield.drop
#print axioms Primorial.PhysicalShield.geometric
#print axioms Primorial.PhysicalShield.threshold
#print axioms Primorial.PhysicalShield.total_missing
