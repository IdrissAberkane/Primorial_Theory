import Std

/-! CH04.THM009. Pure launch pairing at the roots 1 and −1. -/

namespace Primorial.RootPair

def ray (x : Int) : Nat → Int
  | 0 => x
  | n+1 => 4 * ray x n + 1

theorem pairing (t : Nat) :
    2 * (ray (-1) t + 1) = -(ray 1 t - 1) ∧
    ray (-1) (t+1) - 1 = -2 * (ray 1 t + 1) := by
  induction t with
  | zero => decide
  | succ t ih =>
    simp only [ray]
    omega

theorem cancel (j : Nat) (x : Int) :
    (3 : Int)^j ∣ -2*x ↔ (3 : Int)^j ∣ x := by
  constructor
  · intro h
    have hu : Nat.Coprime (3^j) 2 := (show Nat.Coprime 3 2 by decide).pow_left j
    have hd := Int.natAbs_dvd_natAbs.mpr h
    rw [Int.natAbs_mul, Int.natAbs_pow] at hd
    apply Int.natAbs_dvd_natAbs.mp
    rw [Int.natAbs_pow]
    exact hu.dvd_of_dvd_mul_left hd
  · rintro ⟨k, hk⟩
    exact ⟨-2*k, by rw [hk]; grind⟩

theorem correspondence (j t : Nat) :
    ((3 : Int)^j ∣ ray 1 t - 1 ↔ (3 : Int)^j ∣ ray (-1) t + 1) ∧
    ((3 : Int)^j ∣ ray (-1) (t+1) - 1 ↔ (3 : Int)^j ∣ ray 1 t + 1) := by
  obtain ⟨h, g⟩ := pairing t
  have f : ray 1 t - 1 = -2 * (ray (-1) t + 1) := by omega
  rw [f, g, cancel, cancel]
  exact ⟨Iff.rfl, Iff.rfl⟩

def hits (root sign : Int) (j t : Nat) : Nat :=
  if (3 : Int)^j ∣ ray root t - sign then 1 else 0

def count (root sign : Int) (j : Nat) : Nat → Nat
  | 0 => 0
  | n+1 => count root sign j n + hits root sign j (n+1)

theorem boundary (j T : Nat) (hj : 0 < j) :
    count 1 1 j T = count (-1) (-1) j T ∧
    count 1 (-1) j T = count (-1) 1 j T + hits 1 (-1) j T := by
  have initial : hits 1 (-1) j 0 = 0 := by
    have h : ¬ (3 : Int)^j ∣ (2 : Int) := by
      intro hd
      have ha : (3 : Int) ∣ (3 : Int)^j := by
        cases j with
        | zero => omega
        | succ k => exact ⟨3^k, by rw [Int.pow_succ, Int.mul_comm]⟩
      have := Int.dvd_trans ha hd
      omega
    change (if (3 : Int)^j ∣ (2 : Int) then 1 else 0) = 0
    exact ite_eq_right h
  induction T with
  | zero => simp [count, initial]
  | succ T ih =>
    have same : hits 1 1 j (T+1) = hits (-1) (-1) j (T+1) := by
      simp only [hits, Int.sub_neg, (correspondence j (T+1)).1]
    have prev : hits (-1) 1 j (T+1) = hits 1 (-1) j T := by
      simp only [hits, Int.sub_neg, (correspondence j T).2]
    simp only [count, same, prev]
    omega

theorem costs (t j : Nat) :
    2*(t+1)+2*j = (2*t+j)+(2+j) ∧ 2*t+2*j = (2*t+j)+j := by
  omega

theorem starts :
    ray 1 1 = 5 ∧ (2 : Int)*5 = 3*3+1 ∧ ray (-1) 1 = -3 ∧
    ray (-1) 1 % 3 = 0 ∧ ray (-1) 2 = -11 ∧ (4 : Int)*(-11) = 3*(-15)+1 ∧
    (4 : Int)*(-5) = 3*(-7)+1 ∧ (2 : Int)*(-7) = 3*(-5)+1 := by
  decide

end Primorial.RootPair

#print axioms Primorial.RootPair.pairing
#print axioms Primorial.RootPair.cancel
#print axioms Primorial.RootPair.correspondence
#print axioms Primorial.RootPair.boundary
#print axioms Primorial.RootPair.costs
#print axioms Primorial.RootPair.starts
