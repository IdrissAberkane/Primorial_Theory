import Std

/-! Rotating rail packets. Integral orbit identities and the induction on good prefixes. -/
namespace Primorial.SpiralBoundary

theorem step (u c a d t : Int) :
    c + u * ((a + d*t) - c) = (c + u*(a-c)) + (u*d)*t := by grind

theorem orbit_square (m w v : Int) :
    (m*w)^2 = (m*w-v)^2 + 2*v*(m*w-v) + v^2 := by grind

theorem residual (q m p : Int) :
    (q*p-m)^2 = q^2*p^2 + m^2 - 2*q*m*p := by grind

theorem cycle : (List.range 6).map (fun i => 3^i%7) = [1,3,2,6,4,5] := by decide

def pulse : List Int := [2,1,-1,-2,-1,1]
def triple (v : List Int) : List Int :=
  (List.range 6).map fun i => v[i]! + v[(i+5)%6]! + v[(i+4)%6]!
def squares (v : List Int) : Int := (v.map fun x => x*x).sum

theorem extremal :
    triple pulse = [2,4,2,-2,-4,-2] ∧
    squares (triple pulse) = 4 * squares pulse := by decide

theorem complement (x m : Nat) (hx : x ≤ m) :
    x*(m-x) = (m-x)*(m-(m-x)) := by
  rw [Nat.sub_sub_self hx, Nat.mul_comm]

theorem half (k m : Nat) (h : 2*k ≤ m) : k ≤ m-k := by omega

theorem partial_lap (p t : Nat) (h : 1 ≤ t) :
    t*(p-t) ≤ t*(p-1) := Nat.mul_le_mul_left _ (by omega)

theorem prime_power (p m r : Nat) (hm : m ≤ r) :
    r*(p-r) ≤ r*(p-m) := Nat.mul_le_mul_left _ (by omega)

theorem small_tail (p m r : Nat) (hp : r ≤ p) (hm : r ≤ m) :
    r*(p-r) + r*m = r*(m-r) + r*p := by
  rw [← Nat.mul_add, ← Nat.mul_add]
  congr 1
  omega

theorem distinct (i j t m : Nat) (hi : i < t) (hj : j < t) (ht : t ≤ m)
    (h : i%m = j%m) : i = j := by
  rwa [Nat.mod_eq_of_lt (by omega : i < m), Nat.mod_eq_of_lt (by omega : j < m)] at h

theorem prefix_loss (a f g lost prev earlier : Nat) (hf : 0 < f)
    (h₁ : g*earlier ≤ f*prev) (h₂ : (a*f)*lost ≤ g*earlier) :
    a*lost ≤ prev := by
  apply Nat.le_of_mul_le_mul_left _ hf
  rw [← Nat.mul_assoc, Nat.mul_comm f a]
  exact Nat.le_trans h₂ h₁

theorem good (a lost prev next : Nat) (ha : 1 < a) (hp : 0 < prev)
    (h₁ : a*lost ≤ prev) (h₂ : prev ≤ next + lost) : 0 < next := by
  have h := Nat.mul_le_mul_right lost (show 2 ≤ a from ha)
  omega

def hits (m b : Nat) : List Nat :=
  (List.range 3).flatMap fun t => [(b*t)%m,(b*t+1)%m]
def counts (m b : Nat) : List Nat := (List.range m).map fun n => (hits m b).count n

theorem two_levels :
    counts 5 1 = [1,2,2,1,0] ∧ counts 5 2 = [2,1,1,1,1] ∧
    (hits 25 2).eraseDups.length = 6 := by decide

#print axioms step
#print axioms orbit_square
#print axioms residual
#print axioms cycle
#print axioms extremal
#print axioms complement
#print axioms half
#print axioms partial_lap
#print axioms prime_power
#print axioms small_tail
#print axioms distinct
#print axioms prefix_loss
#print axioms good
#print axioms two_levels

end Primorial.SpiralBoundary
