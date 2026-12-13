import Std

/-! CH04.PROP007 and CH04.COR005. The digit cost of a labelled hierarchy
and the adjacent pair of embedded ACV topes. -/

namespace Primorial.TopeLabels

def rep (q : Nat) (m : Nat) := (m-1) % q + 1

theorem project {m q Q : Nat} (hq : q ∣ Q) :
    rep q (rep Q m) = rep q m := by
  simp only [rep, Nat.add_sub_cancel, Nat.mod_mod_of_dvd _ hq]

def D : Nat → Nat
  | 0 => 0
  | n+1 => 4 * D n + 1

theorem colour (m : Nat) : D m % 3 = m % 3 := by
  induction m with
  | zero => rfl
  | succ m ih => rw [D]; omega

theorem loss {x y u v : Int} {e : Nat} (k : Nat)
    (h : 3 * (u-v) = 2^e * (x-y)) :
    (3 : Int)^k ∣ u-v ↔ (3 : Int)^(k+1) ∣ x-y := by
  rw [← Int.mul_dvd_mul_iff_left (by decide : (3 : Int) ≠ 0), h,
      Int.mul_comm 3, ← Int.pow_succ]
  constructor
  · intro hm
    have hu := Int.natAbs_dvd_natAbs.mpr hm
    rw [Int.natAbs_mul, Int.natAbs_pow, Int.natAbs_pow] at hu
    apply Int.natAbs_dvd_natAbs.mp
    rw [Int.natAbs_pow]
    exact (((show Nat.Coprime 3 2 by decide).pow_left (k+1)).pow_right e).dvd_of_dvd_mul_left hu
  · rintro ⟨z,hz⟩
    exact ⟨2^e*z, by grind⟩

inductive Along : Nat → Int → Int → Int → Int → Prop where
  | nil (x y : Int) : Along 0 x y x y
  | step {n e : Nat} {x y u v a b : Int}
      (h : 3 * (u-v) = 2^e * (x-y)) (rest : Along n u v a b) :
      Along (n+1) x y a b

theorem depth {r : Nat} {x y a b : Int} (k : Nat) (path : Along r x y a b) :
    (3 : Int)^k ∣ a-b ↔ (3 : Int)^(k+r) ∣ x-y := by
  induction path with
  | nil => rfl
  | step h _ ih => rw [ih, loss _ h, Nat.add_assoc]

theorem pair {x z b : Int} (hc : 3*z = 4*x-1) (ha : 3*b = 2*(4*x+1)-1) :
    b = 2*z+1 ∧ b+1 = 2*(z+1) := by
  omega

def label9 (x : Nat) := ((List.range 9).find? fun i => D (i+1) % 9 == x % 9).getD 9 + 1

def launches (j : Nat) : Nat × Nat :=
  (label9 ((4*D (3*j+1)-1)/3), label9 ((2*D (3*j+2)-1)/3))

theorem pairs9 : (List.range 9).map launches =
    [(1,3), (2,8), (9,1), (4,9), (5,5), (3,7), (7,6), (8,2), (6,4)] := by
  decide

end Primorial.TopeLabels

#print axioms Primorial.TopeLabels.project
#print axioms Primorial.TopeLabels.colour
#print axioms Primorial.TopeLabels.loss
#print axioms Primorial.TopeLabels.depth
#print axioms Primorial.TopeLabels.pair
#print axioms Primorial.TopeLabels.pairs9
