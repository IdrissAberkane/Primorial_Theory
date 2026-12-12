import Std

/-!
CH03. Exact return times for the two power clocks and the pure A suffix.
Use natural numbers throughout. In the coordinate u = (x+1)/2 the root is 1.
-/

namespace Primorial.Clocks

theorem four_lift (j : Nat) :
    ∃ a : Nat, 4^(3^j) = 1 + 3^(j+1) * (1 + 3*a) := by
  induction j with
  | zero => exact ⟨0, rfl⟩
  | succ j ih =>
    obtain ⟨a, ha⟩ := ih
    refine ⟨a + 3^j * (1+3*a)^2 + (3^j)^2 * (1+3*a)^3, ?_⟩
    rw [Nat.pow_succ 3 j, Nat.pow_mul, ha, Nat.pow_succ 3 (j+1), Nat.pow_succ 3 j]
    generalize (3 : Nat)^j = b
    grind

theorem nine_lift (j : Nat) :
    ∃ a : Nat, 9^(2^j) = 1 + 2^(j+3) * (1 + 2*a) := by
  induction j with
  | zero => exact ⟨0, rfl⟩
  | succ j ih =>
    obtain ⟨a, ha⟩ := ih
    refine ⟨a + 2^(j+1) * (1+2*a)^2, ?_⟩
    rw [Nat.pow_succ 2 j, Nat.pow_mul, ha, Nat.pow_succ 2 (j+3),
      Nat.pow_succ 2 (j+2), Nat.pow_succ 2 (j+1), Nat.pow_succ 2 j]
    generalize (2 : Nat)^j = b
    grind

/-- At the next digit, multiplying the exponent by m multiplies the first unit by m. -/
theorem first_digit (p g a m : Nat) :
    ∃ b : Nat, (1 + g*p*(1+p*a))^m = 1 + g*p*(m+p*b) := by
  induction m with
  | zero => exact ⟨0, by simp⟩
  | succ m ih =>
    obtain ⟨b,hb⟩ := ih
    refine ⟨b + a + g*(m+p*b)*(1+p*a), ?_⟩
    rw [Nat.pow_succ, hb]
    grind

theorem multiple (x p s n m : Nat)
    (h : ∃ a : Nat, x^(p^n) = 1 + p^(n+s+1)*(1+p*a)) :
    ∃ b : Nat, x^(p^n*m) = 1 + p^(n+s+1)*(m+p*b) := by
  obtain ⟨a, ha⟩ := h
  rw [Nat.pow_mul, ha, Nat.pow_succ p (n+s)]
  exact first_digit p (p^(n+s)) a m

/-- The order criterion follows by forcing one more factor p in the exponent. -/
theorem return_iff (x p s : Nat) (hp : 0 < p)
    (h : ∀ n : Nat, ∃ a : Nat, x^(p^n) = 1 + p^(n+s+1)*(1+p*a)) (n m : Nat) :
    (∃ k : Nat, x^m = 1 + p^(n+s+1)*k) ↔ p^n ∣ m := by
  constructor
  · induction n generalizing m with
    | zero => intro _; simp
    | succ n ih =>
      rintro ⟨k, hk⟩
      rw [show n.succ+s+1=(n+s+1)+1 by omega, Nat.pow_succ p (n+s+1),
        Nat.mul_assoc] at hk
      obtain ⟨c, rfl⟩ := ih m ⟨p*k, hk⟩
      obtain ⟨b,hb⟩ := multiple x p s n c (h n)
      have hd : p*k = c + p*b :=
        Nat.mul_left_cancel (Nat.pow_pos hp) (Nat.add_left_cancel (hk.symm.trans hb))
      have hc : p ∣ c := (Nat.dvd_add_iff_left (Nat.dvd_mul_right p b)).mpr
        ⟨k, hd.symm⟩
      rw [Nat.pow_succ]
      exact Nat.mul_dvd_mul (Nat.dvd_refl _) hc
  · rintro ⟨c, rfl⟩
    obtain ⟨b,hb⟩ := multiple x p s n c (h n)
    exact ⟨c+p*b,hb⟩

theorem four_order (h m : Nat) :
    (∃ k : Nat, 4^m = 1 + 3^(h+1)*k) ↔ 3^h ∣ m :=
  return_iff 4 3 0 (by decide) four_lift h m

theorem nine_order (h m : Nat) :
    (∃ k : Nat, 9^m = 1 + 2^(h+3)*k) ↔ 2^h ∣ m :=
  return_iff 9 2 2 (by decide) nine_lift h m

def aRun : Nat → Nat → Nat → Prop
  | 0, u, y => u = y
  | r+1, u, y => ∃ v, 3*v = 2*u ∧ aRun r v y

theorem a_run_iff (r u y : Nat) :
    aRun r u y ↔ ∃ k : Nat, u = 3^r*k ∧ y = 2^r*k := by
  induction r generalizing u with
  | zero => simp [aRun, eq_comm]
  | succ r ih =>
    rw [aRun]
    constructor
    · rintro ⟨v,hv,hy⟩
      obtain ⟨c,hc,he⟩ := (ih v).mp hy
      rw [hc, ← Nat.mul_assoc, Nat.mul_comm 3, ← Nat.pow_succ] at hv
      have cp : Nat.Coprime 2 (3^(r+1)) :=
        Nat.Coprime.pow_right _ (by decide : Nat.Coprime 2 3)
      obtain ⟨k,rfl⟩ := cp.dvd_of_dvd_mul_left (show 2 ∣ 3^(r+1)*c from ⟨u,hv⟩)
      refine ⟨k, ?_, ?_⟩
      · apply Nat.mul_left_cancel (by decide : 0 < 2)
        rw [← hv]
        grind
      · rw [he, Nat.pow_succ, Nat.mul_assoc]
    · rintro ⟨k,rfl,rfl⟩
      refine ⟨3^r*(2*k), ?_, (ih _).mpr ⟨2*k,rfl,?_⟩⟩
      · rw [Nat.pow_succ]
        grind
      · rw [Nat.pow_succ, Nat.mul_assoc]

theorem a_legal (r u : Nat) : (∃ y, aRun r u y) ↔ 3^r ∣ u := by
  constructor
  · rintro ⟨y,hy⟩
    obtain ⟨k,hk,_⟩ := (a_run_iff r u y).mp hy
    exact ⟨k,hk⟩
  · rintro ⟨k,rfl⟩
    exact ⟨2^r*k, (a_run_iff _ _ _).mpr ⟨k,rfl,rfl⟩⟩

theorem mersenne_suffix (r : Nat) :
    aRun r (3^r) (2^r) ∧ ¬ ∃ y, aRun (r+1) (3^r) y := by
  constructor
  · exact (a_run_iff _ _ _).mpr ⟨1,by simp,by simp⟩
  · rw [a_legal, Nat.pow_succ]
    intro h
    have := Nat.le_of_dvd (Nat.pow_pos (by decide : 0 < 3)) h
    have : 0 < 3^r := Nat.pow_pos (by decide)
    omega

def orbit : Nat → Nat
  | 0 => 1
  | t+1 => 4*orbit t - 1

theorem orbit_formula (t : Nat) : 3*orbit t = 2*4^t + 1 := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [orbit, Nat.pow_succ]
    omega

/-- Squaring 2·4^t connects the order of 4 with the A cylinder. -/
theorem square_factor (t : Nat) :
    4^(2*t+1) = 1 + 3*(orbit t * (3*orbit t - 2)) := by
  have h := orbit_formula t
  have h' : (3*orbit t - 2) + 2 = 3*orbit t := by omega
  rw [Nat.pow_succ, Nat.mul_comm 2 t, Nat.pow_mul]
  generalize orbit t = u at *
  generalize 4^t = z at *
  generalize 3*u-2 = k at *
  grind

theorem launch_times (r t : Nat) : (∃ y, aRun r (orbit t) y) ↔ 3^r ∣ 2*t+1 := by
  rw [a_legal, ← four_order r (2*t+1), square_factor]
  constructor
  · rintro ⟨k,hk⟩
    refine ⟨k * (3*orbit t - 2), ?_⟩
    rw [Nat.pow_succ]
    generalize (3*orbit t - 2) = z
    rw [hk]
    grind
  · rintro ⟨k,hk⟩
    have hu := orbit_formula t
    have hcp : Nat.Coprime 3 (3*orbit t - 2) := by
      unfold Nat.Coprime
      rw [Nat.gcd_rec, show (3*orbit t - 2) % 3 = 1 by omega]
      decide
    apply (hcp.pow_left r).dvd_of_dvd_mul_right
    refine ⟨k, ?_⟩
    rw [Nat.pow_succ, Nat.mul_comm (3^r), Nat.mul_assoc] at hk
    exact Nat.mul_left_cancel (by decide : 0 < 3) (Nat.add_left_cancel hk)

theorem half_power (r : Nat) : 2*((3^r-1)/2)+1 = 3^r := by
  have h : 3^r % 2 = 1 := by
    rw [Nat.pow_mod, show 3%2 = 1 by decide, Nat.one_pow]
  have hp : 0 < 3^r := Nat.pow_pos (by decide)
  omega

theorem first_launch (r : Nat) :
    (∃ y, aRun r (orbit ((3^r-1)/2)) y) ∧
    (¬ ∃ y, aRun (r+1) (orbit ((3^r-1)/2)) y) ∧
    ∀ t, (∃ y, aRun r (orbit t) y) → (3^r-1)/2 ≤ t := by
  rw [launch_times, launch_times, half_power]
  refine ⟨Nat.dvd_refl _, ?_, ?_⟩
  · rw [← a_legal]
    exact (mersenne_suffix r).2
  · intro t h
    have := Nat.le_of_dvd (by omega : 0 < 2*t+1) ((launch_times _ _).mp h)
    omega

end Primorial.Clocks

#print axioms Primorial.Clocks.four_lift
#print axioms Primorial.Clocks.nine_lift
#print axioms Primorial.Clocks.first_digit
#print axioms Primorial.Clocks.multiple
#print axioms Primorial.Clocks.return_iff
#print axioms Primorial.Clocks.four_order
#print axioms Primorial.Clocks.nine_order
#print axioms Primorial.Clocks.a_run_iff
#print axioms Primorial.Clocks.a_legal
#print axioms Primorial.Clocks.mersenne_suffix
#print axioms Primorial.Clocks.orbit_formula
#print axioms Primorial.Clocks.square_factor
#print axioms Primorial.Clocks.launch_times
#print axioms Primorial.Clocks.half_power
#print axioms Primorial.Clocks.first_launch
