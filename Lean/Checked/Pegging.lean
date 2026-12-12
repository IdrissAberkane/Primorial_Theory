import Std

/-!
CH05. Finite CRT expenditure for fixed, varying and near-grid targets.
Only pairwise coprimality is needed. Signed offsets use integer arithmetic.
-/

namespace Primorial.Pegging

theorem coprime_prod {d : Nat} {s : List Nat}
    (h : ∀ q ∈ s, d.Coprime q) : d.Coprime s.prod := by
  induction s with
  | nil => exact Nat.coprime_one_right d
  | cons q s ih =>
    rw [List.prod_cons]
    exact (h q (by simp)).mul_right (ih fun p hp => h p (by simp [hp]))

theorem factor_dvd {q : Nat} {s : List Nat} (h : q ∈ s) : q ∣ s.prod := by
  induction s with
  | nil => simp at h
  | cons p s ih =>
    rw [List.prod_cons]
    rcases List.mem_cons.mp h with rfl | hs
    · exact Nat.dvd_mul_right _ _
    · exact Nat.dvd_mul_left_of_dvd (ih hs) _

theorem crt_dvd {s : List Nat} {m : Nat} (hc : s.Pairwise Nat.Coprime)
    (h : ∀ q ∈ s, q ∣ m) : s.prod ∣ m := by
  induction s with
  | nil => exact Nat.one_dvd _
  | cons q s ih =>
    obtain ⟨hl, hr⟩ := List.pairwise_cons.mp hc
    exact (coprime_prod hl).mul_dvd_of_dvd_of_dvd (h q (by simp))
      (ih hr fun p hp => h p (by simp [hp]))

theorem crt_iff {s : List Nat} {m : Nat} (hc : s.Pairwise Nat.Coprime) :
    s.prod ∣ m ↔ ∀ q ∈ s, q ∣ m :=
  ⟨fun h _ hq => Nat.dvd_trans (factor_dvd hq) h, crt_dvd hc⟩

theorem residual {x : Int} {q : Nat} :
    (q : Int) ∣ x ↔ q ∣ x.natAbs :=
  Int.dvd_natAbs.symm.trans Int.natCast_dvd_natCast

theorem congruence {n a : Int} {q : Nat} :
    n % (q : Int) = a % (q : Int) ↔ q ∣ (n - a).natAbs := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, ← Int.dvd_iff_emod_eq_zero, residual]

theorem fixed_residue {s : List Nat} {n a : Int} (hc : s.Pairwise Nat.Coprime)
    (hne : n ≠ a) (h : ∀ q ∈ s, n % (q : Int) = a % (q : Int)) :
    s.prod ≤ (n - a).natAbs :=
  Nat.le_of_dvd (by omega) (crt_dvd hc (fun q hq => congruence.mp (h q hq)))

theorem minus_one_class {s : List Nat} {n : Nat} (hc : s.Pairwise Nat.Coprime) :
    (∀ q ∈ s, q ∣ n + 1) ↔ ∃ k : Nat, n + 1 = s.prod * k :=
  (crt_iff hc).symm

theorem first_minus_one {s : List Nat} (hp : 0 < s.prod) :
    (∀ q ∈ s, q ∣ (s.prod - 1) + 1) ∧
    ∀ n : Nat, s.prod ∣ n + 1 → s.prod - 1 ≤ n := by
  constructor
  · rw [Nat.sub_add_cancel hp]
    exact fun _ hq => factor_dvd hq
  · intro n hn
    have := Nat.le_of_dvd (by omega) hn
    omega

/-- Among sublists of k axes, the k smallest cost the least. -/
theorem cheapest {s t : List Nat} (hs : s.Sublist t) (ht : t.Pairwise (· ≤ ·)) :
    (t.take s.length).prod ≤ s.prod := by
  induction hs with
  | slnil => exact Nat.le_refl _
  | @cons s t p h ih =>
    obtain ⟨hpt, ht⟩ := List.pairwise_cons.mp ht
    apply Nat.le_trans _ (ih ht)
    cases s with
    | nil => simp
    | cons q s =>
      have hj : s.length < t.length := h.length_le
      rw [List.length_cons, List.take_succ_cons, List.prod_cons,
        List.take_succ_eq_append_getElem hj, List.prod_append, List.prod_cons,
        List.prod_nil, Nat.mul_one, Nat.mul_comm p]
      exact Nat.mul_le_mul_left _ (hpt _ (List.getElem_mem hj))
  | cons_cons p _ ih =>
    rw [List.length_cons, List.take_succ_cons, List.prod_cons, List.prod_cons]
    exact Nat.mul_le_mul_left _ (ih (List.pairwise_cons.mp ht).2)

theorem sharp_count {s t : List Nat} {n a : Int} (hs : s.Sublist t)
    (hsort : t.Pairwise (· ≤ ·)) (hc : s.Pairwise Nat.Coprime)
    (hne : n ≠ a) (h : ∀ q ∈ s, n % (q : Int) = a % (q : Int)) :
    (t.take s.length).prod ≤ (n - a).natAbs :=
  Nat.le_trans (cheapest hs hsort) (fixed_residue hc hne h)

/-- The integer G(n) can be the value of any polynomial. -/
theorem trap {s : List Nat} {G : Int → Int} {n : Int} (hc : s.Pairwise Nat.Coprime)
    (hne : G n ≠ 0) (h : ∀ q ∈ s, (q : Int) ∣ G n) :
    s.prod ≤ (G n).natAbs :=
  Nat.le_of_dvd (Int.natAbs_pos.mpr hne) (crt_dvd hc fun q hq => residual.mp (h q hq))

def cost (xs : List Int) := (xs.map Int.natAbs).prod

theorem cost_pos {xs : List Int} (hn : ∀ x ∈ xs, x ≠ 0) : 0 < cost xs := by
  induction xs with
  | nil => exact Nat.zero_lt_one
  | cons x xs ih =>
    exact Nat.mul_pos (Int.natAbs_pos.mpr (hn x (by simp)))
      (ih fun y hy => hn y (by simp [hy]))

theorem cost_bound {xs : List Int} {B : Nat} (h : ∀ x ∈ xs, x.natAbs ≤ B) :
    cost xs ≤ B ^ xs.length := by
  induction xs with
  | nil => simp [cost]
  | cons x xs ih =>
    rw [List.length_cons, Nat.pow_succ, Nat.mul_comm]
    exact Nat.mul_le_mul (h x (by simp)) (ih fun y hy => h y (by simp [hy]))

theorem choice_dvd {s : List Nat} {xs : List Int} (hc : s.Pairwise Nat.Coprime)
    (h : ∀ q ∈ s, ∃ x ∈ xs, (q : Int) ∣ x) : s.prod ∣ cost xs := by
  apply crt_dvd hc
  intro q hq
  obtain ⟨x, hx, hd⟩ := h q hq
  exact Nat.dvd_trans (residual.mp hd) (factor_dvd (List.mem_map.mpr ⟨x, hx, rfl⟩))

theorem choice_budget {s : List Nat} {xs : List Int} (hc : s.Pairwise Nat.Coprime)
    (hn : ∀ x ∈ xs, x ≠ 0) (h : ∀ q ∈ s, ∃ x ∈ xs, (q : Int) ∣ x) :
    s.prod ≤ cost xs :=
  Nat.le_of_dvd (cost_pos hn) (choice_dvd hc h)

theorem discount {s : List Nat} {xs : List Int} {d : Nat} (hc : s.Pairwise Nat.Coprime)
    (hn : ∀ x ∈ xs, x ≠ 0) (h : ∀ q ∈ s, ∃ x ∈ xs, (q : Int) ∣ x)
    (hd : d ∣ cost xs) (hu : d.Coprime s.prod) :
    d * s.prod ≤ cost xs :=
  Nat.le_of_dvd (cost_pos hn) (hu.mul_dvd_of_dvd_of_dvd hd (choice_dvd hc h))

def window (x : Int) (R : Nat) :=
  (List.range (R + R + 1)).map fun j : Nat => x + (R : Int) - (j : Int)

theorem window_mem {x y : Int} {R : Nat} :
    y ∈ window x R ↔ (x - y).natAbs ≤ R := by
  rw [window, List.mem_map]
  constructor
  · rintro ⟨j, hj, rfl⟩
    rw [List.mem_range] at hj
    omega
  · intro h
    exact ⟨(x + (R : Int) - y).toNat, List.mem_range.mpr (by omega), by omega⟩

theorem grid_hit {x : Int} {q R : Nat} :
    (∃ k : Int, (x - (q : Int)*k).natAbs ≤ R) ↔
      ∃ y ∈ window x R, (q : Int) ∣ y := by
  constructor
  · rintro ⟨k, hk⟩
    exact ⟨q*k, window_mem.mpr hk, k, rfl⟩
  · rintro ⟨y, hy, k, rfl⟩
    exact ⟨k, window_mem.mp hy⟩

theorem grid_budget {s : List Nat} {x : Int} {R : Nat} (hc : s.Pairwise Nat.Coprime)
    (hn : R < x.natAbs) (h : ∀ q ∈ s, ∃ k : Int, (x - (q : Int)*k).natAbs ≤ R) :
    s.prod ≤ cost (window x R) ∧ cost (window x R) ≤ (x.natAbs + R) ^ (R + R + 1) := by
  constructor
  · apply choice_budget hc _ (fun q hq => grid_hit.mp (h q hq))
    intro y hy
    have := window_mem.mp hy
    omega
  · have hl : (window x R).length = R + R + 1 := by simp [window]
    rw [← hl]
    apply cost_bound
    intro y hy
    have := window_mem.mp hy
    omega

def fac : Nat → Nat
  | 0 => 1
  | n+1 => (n+1)*fac n

def falling (x : Int) (m : Nat) :=
  ((List.range m).map fun j : Nat => x - (j : Int)).prod

theorem falling_front (x : Int) (m : Nat) :
    falling x (m+1) = x * falling (x-1) m := by
  unfold falling
  rw [List.range_succ_eq_map, List.map_cons, List.prod_cons, List.map_map]
  simp only [Int.natCast_zero, Int.sub_zero]
  congr 2
  apply List.map_congr_left
  intro j _
  simp only [Function.comp_apply]
  omega

theorem falling_back (x : Int) (m : Nat) :
    falling x (m+1) = falling x m * (x - (m : Int)) := by
  unfold falling
  rw [List.range_succ, List.map_append, List.prod_append, List.map_cons,
    List.map_nil, List.prod_cons, List.prod_nil, Int.mul_one]

theorem falling_step (x : Int) (m : Nat) :
    falling (x+1) (m+1) - falling x (m+1) = ((m+1 : Nat) : Int) * falling x m := by
  rw [falling_front, Int.add_sub_cancel, falling_back x m, Int.mul_comm (falling x m),
    ← Int.sub_mul]
  congr 1
  omega

theorem fac_dvd_falling (x : Int) (m : Nat) : (fac m : Int) ∣ falling x m := by
  induction m generalizing x with
  | zero => simp [fac]
  | succ m ih =>
    let P (z : Int) := (fac (m+1) : Int) ∣ falling z (m+1)
    have h0 : P 0 := by simp [P, falling_front]
    have step (z : Int) : P z ↔ P (z+1) := by
      have hd : (fac (m+1) : Int) ∣ falling (z+1) (m+1) - falling z (m+1) := by
        rw [falling_step, fac, Int.natCast_mul]
        exact Int.mul_dvd_mul (Int.dvd_refl _) (ih z)
      constructor
      · intro hz
        have := Int.dvd_add hd hz
        rwa [Int.sub_add_cancel] at this
      · intro hz
        have := Int.dvd_sub hz hd
        rwa [Int.sub_sub_self] at this
    have dirs (j : Nat) : P (j : Int) ∧ P (-(j : Int)) := by
      induction j with
      | zero => simpa using And.intro h0 h0
      | succ j hs =>
        refine ⟨?_, (step _).mpr ?_⟩
        · rw [Int.natCast_succ]
          exact (step _).mp hs.1
        · rw [show -((j.succ : Nat) : Int) + 1 = -(j : Int) by omega]
          exact hs.2
    rcases Int.le_total 0 x with hx | hx
    · simpa only [Int.ofNat_toNat, Int.max_eq_left hx] using (dirs x.toNat).1
    · rw [show x = -(((-x).toNat : Nat) : Int) by omega]
      exact (dirs _).2

theorem cost_abs (xs : List Int) : cost xs = xs.prod.natAbs := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    unfold cost at *
    rw [List.map_cons, List.prod_cons, List.prod_cons, Int.natAbs_mul, ih]

theorem grid_discount {s : List Nat} {x : Int} {R : Nat} (hc : s.Pairwise Nat.Coprime)
    (hn : R < x.natAbs) (h : ∀ q ∈ s, ∃ k : Int, (x - (q : Int)*k).natAbs ≤ R)
    (hu : (fac (R+R+1)).Coprime s.prod) :
    fac (R+R+1) * s.prod ≤ cost (window x R) := by
  apply discount hc _ (fun q hq => grid_hit.mp (h q hq)) _ hu
  · intro y hy
    have := window_mem.mp hy
    omega
  · rw [cost_abs, ← residual]
    exact fac_dvd_falling (x+R) (R+R+1)

theorem layers_iff {q e z : Nat} :
    (∀ i ≤ e, q ^ i ∣ z) ↔ q ^ e ∣ z :=
  ⟨fun h => h e (Nat.le_refl e), fun h _ hi => Nat.dvd_trans (Nat.pow_dvd_pow q hi) h⟩

theorem powers_coprime {s : List Nat} (hc : s.Pairwise Nat.Coprime) (e : Nat → Nat) :
    (s.map fun q => q ^ e q).Pairwise Nat.Coprime := by
  apply List.pairwise_map.mpr
  exact hc.imp (fun {p q} hpq => (hpq.pow_left (e p)).pow_right (e q))

theorem power_dvd {s : List Nat} {e : Nat → Nat} {z : Nat} (hc : s.Pairwise Nat.Coprime)
    (h : ∀ q ∈ s, q ^ e q ∣ z) : (s.map fun q => q ^ e q).prod ∣ z := by
  apply crt_dvd (powers_coprime hc e)
  intro r hr
  obtain ⟨q, hq, rfl⟩ := List.mem_map.mp hr
  exact h q hq

theorem layer_cost {s : List Nat} {e : Nat → Nat} {A : Nat} (h : ∀ q ∈ s, A ≤ q) :
    A ^ (s.map e).sum ≤ (s.map fun q => q ^ e q).prod := by
  induction s with
  | nil => simp
  | cons q s ih =>
    rw [List.map_cons, List.map_cons, List.sum_cons, Nat.pow_add, List.prod_cons]
    exact Nat.mul_le_mul (Nat.pow_le_pow_left (h q (by simp)) _)
      (ih fun p hp => h p (by simp [hp]))

theorem power_budget {s : List Nat} {e : Nat → Nat} {A z : Nat}
    (hc : s.Pairwise Nat.Coprime) (ha : ∀ q ∈ s, A ≤ q) (hz : 0 < z)
    (h : ∀ q ∈ s, q ^ e q ∣ z) :
    A ^ (s.map e).sum ≤ (s.map fun q => q ^ e q).prod ∧
    (s.map fun q => q ^ e q).prod ≤ z :=
  ⟨layer_cost ha, Nat.le_of_dvd hz (power_dvd hc h)⟩

theorem four_pegs :
    [2,3,5,7].prod = (209 : Nat) + 1 ∧
    ([2,3,5,7,11,13].take 5).prod > (209 : Nat) + 1 ∧
    (209 : Nat) % 11 = 0 ∧ (209 : Nat) % 13 = 1 ∧
    (13 : Nat)^2 < 209 ∧ 209 < (17 : Nat)^2 := by decide

theorem repeated_axis :
    (2 : Nat) ∣ 8 ∧ (2 : Nat)^2 ∣ 8 ∧ (2 : Nat)^3 ∣ 8 ∧
    ¬ ((2 : Nat) * 2^2 * 2^3 ∣ 8) := by decide

#print axioms coprime_prod
#print axioms factor_dvd
#print axioms crt_dvd
#print axioms crt_iff
#print axioms residual
#print axioms congruence
#print axioms fixed_residue
#print axioms minus_one_class
#print axioms first_minus_one
#print axioms cheapest
#print axioms sharp_count
#print axioms trap
#print axioms cost_pos
#print axioms cost_bound
#print axioms choice_dvd
#print axioms choice_budget
#print axioms discount
#print axioms window_mem
#print axioms grid_hit
#print axioms grid_budget
#print axioms falling_front
#print axioms falling_back
#print axioms falling_step
#print axioms fac_dvd_falling
#print axioms cost_abs
#print axioms grid_discount
#print axioms layers_iff
#print axioms powers_coprime
#print axioms power_dvd
#print axioms layer_cost
#print axioms power_budget
#print axioms four_pegs
#print axioms repeated_axis

end Primorial.Pegging
