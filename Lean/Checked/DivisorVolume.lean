import Std

/-! Divisor boxes. Saturation, lifts and the total variation obstruction. -/
namespace Primorial.DivisorVolume

theorem clip_exact (t e j : Nat) (hj : j < e) :
    min t e = j ↔ t = j := by omega

theorem clip_top (t e : Nat) : min t e = e ↔ e ≤ t := by omega

theorem saturated_length (e J : Nat) (h : e ≤ J) :
    (J+1)-e = J-e+1 := by omega

theorem cancel_scaled_residue (g a b m : Nat) (hg : 0 < g) :
    g*a % (g*m) = g*b % (g*m) ↔ a%m = b%m := by
  rw [Nat.mul_mod_mul_left, Nat.mul_mod_mul_left, Nat.mul_right_inj (Nat.ne_of_gt hg)]

theorem floor_sum (xs : List Nat) (k : Nat) (h : ∀ a ∈ xs, k ≤ a) :
    xs.length * k ≤ xs.sum := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have ha := h a (by simp)
    have hx := ih (fun b hb => h b (by simp [hb]))
    rw [List.sum_cons, List.length_cons, Nat.succ_mul]
    omega

theorem unit_floor (c f k : Nat) (hc : 1 ≤ c) (hf : 1 ≤ f) :
    k ≤ c*f*k := by
  have hp := Nat.mul_le_mul hc hf
  simpa using Nat.mul_le_mul_right k hp

theorem no_zero (t J e : Nat) (ht : t ≤ J) (hJ : J < e) : min t e < e := by
  omega

theorem vertex_floor (C M T F : Nat) (h : T ≤ C) (k : F ≤ M) :
    T*F ≤ C*M := Nat.mul_le_mul h k

def external : List Nat := [1, 2, 19, 38, 29, 58, 551, 1102]

theorem units15 : external.map (· % 15) = [1,2,4,8,14,13,11,7] := by decide

def residues : List Nat :=
  [1,3,5,15].flatMap (fun x => external.map (fun y => (x*y)%15))

theorem counts15 : (List.range 15).map (fun i => residues.count i) =
    [8,1,1,2,1,4,2,1,1,2,4,1,2,1,1] := by decide

theorem floor15 : 2*15*32*3 =
    10*(8*(32-15) + 4*(32-2*15) + 2*(4*15-32) + (8*15-32)) := by decide

theorem tail_comparison (e J k : Nat) (h : e ≤ J) :
    (e+1-k)*(J+1) ≤ (J+1-k)*(e+1) := by
  have hh := Nat.mul_le_mul_left k (show e+1 ≤ J+1 by omega)
  rw [Nat.sub_mul, Nat.sub_mul, Nat.mul_comm (e+1) (J+1)]
  omega

theorem interiors (p x : Nat) (hp : 2 ≤ p) : x ≤ p*x := by
  simpa using Nat.mul_le_mul_right x (show 1 ≤ p by omega)

theorem final_step (p : Nat) (hp : 2 ≤ p) : 1 ≤ p-1 := by omega

theorem last_prime (p : Nat) (hp : 2 ≤ p) (e : Nat) :
    (p-1)*(p^e) = 1 → p = 2 := by
  have ht : 1 ≤ p^e := Nat.pow_pos (by omega)
  have := Nat.mul_le_mul_left (p-1) ht
  rw [Nat.mul_one] at this
  omega

end Primorial.DivisorVolume
#print axioms Primorial.DivisorVolume.clip_exact
#print axioms Primorial.DivisorVolume.clip_top
#print axioms Primorial.DivisorVolume.saturated_length
#print axioms Primorial.DivisorVolume.cancel_scaled_residue
#print axioms Primorial.DivisorVolume.floor_sum
#print axioms Primorial.DivisorVolume.unit_floor
#print axioms Primorial.DivisorVolume.no_zero
#print axioms Primorial.DivisorVolume.vertex_floor
#print axioms Primorial.DivisorVolume.units15
#print axioms Primorial.DivisorVolume.counts15
#print axioms Primorial.DivisorVolume.floor15
#print axioms Primorial.DivisorVolume.tail_comparison
#print axioms Primorial.DivisorVolume.interiors
#print axioms Primorial.DivisorVolume.final_step
#print axioms Primorial.DivisorVolume.last_prime
