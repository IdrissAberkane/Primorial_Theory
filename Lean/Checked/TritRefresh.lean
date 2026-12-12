import Std

/-! CH11.PROP009. Turn by three successive whole laps before dividing.
The power expansion uses the cubing argument of Primorial.Clocks.four_lift. -/

namespace Primorial.TritRefresh

def ray (x : Int) : Nat → Int
  | 0 => x
  | t+1 => 4 * ray x t + 1

theorem coordinate (x : Int) (t : Nat) :
    3 * ray x t + 1 = 4^t * (3*x + 1) := by
  induction t with
  | zero => simp [ray]
  | succ t ih =>
    rw [ray, Int.pow_succ]
    grind

theorem power_lap (r : Nat) :
    ∃ a : Int, 4^(3^r) = 1 + 3 * 3^r * (1+3*a) := by
  induction r with
  | zero => exact ⟨0, rfl⟩
  | succ r ih =>
    obtain ⟨a, ha⟩ := ih
    refine ⟨a + 3^r * (1+3*a)^2 + (3^r)^2 * (1+3*a)^3, ?_⟩
    rw [Nat.pow_succ 3 r, Int.pow_mul, ha, Int.pow_succ 3 r]
    generalize (3 : Int)^r = b
    grind

theorem lap (x : Int) (r : Nat) :
    ∃ a : Int, ray x (3^r) = x + 3^r * (1 + 3*a) := by
  obtain ⟨b,hb⟩ := power_lap r
  have he := coordinate x (3^r)
  rw [hb] at he
  refine ⟨x + b + 3*x*b, ?_⟩
  grind

theorem concatenate (x : Int) (u v : Nat) :
    ray x (u+v) = ray (ray x u) v := by
  induction v with
  | zero => simp [ray]
  | succ v ih => rw [← Nat.add_assoc, ray, ih, ray]

theorem laps (x : Int) (r j : Nat) :
    ∃ a : Int, ray x (j * 3^r) = x + 3^r * (j + 3*a) := by
  induction j with
  | zero => exact ⟨0, by simp [ray]⟩
  | succ j ih =>
    obtain ⟨b,hb⟩ := ih
    obtain ⟨c,hc⟩ := lap (ray x (j*3^r)) r
    refine ⟨b+c, ?_⟩
    rw [Nat.succ_mul, concatenate, hc, hb, Int.natCast_succ]
    grind

def horiz (b x : Int) := (b*x-1)/3

theorem shift (b x y : Int) (r j : Nat) (h : 3*y+1 = b*x) :
    ∃ c : Int, 3 * horiz b (ray x (j * 3^(r+1))) + 1 = b * ray x (j * 3^(r+1)) ∧
      horiz b (ray x (j * 3^(r+1))) = y + 3^r * (b*j) + 3^(r+1)*c := by
  obtain ⟨a,ha⟩ := laps x (r+1) j
  refine ⟨b*a, ?_⟩
  have he : b * ray x (j * 3^(r+1)) = 3 * (y + 3^r * (b*j) + 3^(r+1)*(b*a)) + 1 := by
    rw [ha, Int.pow_succ]
    grind
  unfold horiz
  omega

theorem reduced_shift (b x y : Int) (r j : Nat) (h : 3*y+1 = b*x) :
    horiz b (ray x (j * 3^(r+1))) % (3^(r+1)) =
      (y + 3^r * ((b*j)%3)) % (3^(r+1)) := by
  obtain ⟨a,_,ha⟩ := shift b x y r j h
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero]
  refine ⟨a + b*j/3, ?_⟩
  rw [ha, Int.pow_succ, Int.emod_def]
  grind

theorem orientations :
    (([0,1,2] : List Int).map (fun j => (2*j)%3) = [0,2,1]) ∧
    (([0,1,2] : List Int).map (fun j => (4*j)%3) = [0,1,2]) := by decide

theorem distinct_lifts (y : Int) (r : Nat) (i j : Int)
    (hi : 0 ≤ i ∧ i < 3) (hj : 0 ≤ j ∧ j < 3) :
    (y + 3^r*i) % (3^(r+1)) = (y + 3^r*j) % (3^(r+1)) ↔ i = j := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero,
      Int.add_sub_add_left, ← Int.mul_sub, Int.pow_succ]
  constructor
  · intro h
    have hc : (3 : Int)^r ≠ 0 := by
      exact Int.ne_of_gt (Int.pow_pos (by decide))
    have hd := Int.dvd_of_mul_dvd_mul_left hc h
    omega
  · rintro rfl
    simp

theorem totals (m t : Nat) :
    m*t*3 = m*(3*t) ∧ m*t*3 + m*t*3 = 2*(m*(3*t)) := by grind

end Primorial.TritRefresh

#print axioms Primorial.TritRefresh.coordinate
#print axioms Primorial.TritRefresh.power_lap
#print axioms Primorial.TritRefresh.lap
#print axioms Primorial.TritRefresh.concatenate
#print axioms Primorial.TritRefresh.laps
#print axioms Primorial.TritRefresh.shift
#print axioms Primorial.TritRefresh.reduced_shift
#print axioms Primorial.TritRefresh.orientations
#print axioms Primorial.TritRefresh.distinct_lifts
#print axioms Primorial.TritRefresh.totals
