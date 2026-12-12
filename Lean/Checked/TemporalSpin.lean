import Std

/-! Chapter 12. Exponents, angular symbols, affine boundary crossings,
    separated binary precisions and error transfer for temporal paths. -/
namespace Primorial.TemporalSpin

def delta : Rat := 7/82

theorem exponent_slack :
    1/2+9*delta/2 < 1-delta ∧ (1-3*delta)/4 > 2*delta := by decide +kernel

theorem derivative_gaps :
    (1-delta)-(1/2+9*delta/2) = 5/164 ∧
    (1-3*delta)/4 - 2*delta = 5/328 := by decide +kernel

theorem normalized (M W t : Rat) (ht : M*t^2 = W) (hn : M*t ≠ 0) :
    t+1/(M*t) = (W+1)/(M*t) := by
  have ha := Rat.div_mul_cancel (a := 1) hn
  have hb := Rat.div_mul_cancel (a := W+1) hn
  have h : (t+1/(M*t))*(M*t) = (W+1)/(M*t)*(M*t) := by grind
  grind

theorem scale (M W t : Rat) (ht : M*t^2 = W) :
    (M*t)^2 = W*M := by grind

theorem low_frequency (W M T : Rat) (hw : W*T^2 ≤ M)
    (ht : 0 < M) (h : M*T^2 ≤ W*M^2) :
    W/M*T^2 ≤ 1 ∧ T^2 ≤ W*M := by
  have hM : M ≠ 0 := by grind
  have ha := Rat.div_mul_cancel (a := W) hM
  have hb : (W/M*T^2)*M ≤ 1*M := by
    rw [show (W/M*T^2)*M = W*T^2 by grind, Rat.one_mul]
    exact hw
  have hc : T^2*M ≤ W*M*M := by
    rw [show T^2*M = M*T^2 by grind, show W*M*M = W*M^2 by grind]
    exact h
  exact ⟨Rat.le_of_mul_le_mul_right hb ht, Rat.le_of_mul_le_mul_right hc ht⟩

def bin (q d x : Nat) : Nat := d * (x % q) / q

theorem bin_floor (q d x : Nat) (hq : 0 < q) (hd : 0 < d) :
    bin q d x = (d*x/q)%d := by
  unfold bin
  have e : d*x = d*(x%q)+q*(d*(x/q)) := by
    have := congrArg (d * ·) (Nat.mod_add_div x q)
    grind
  have h : d*(x%q)/q < d :=
    (Nat.div_lt_iff_lt_mul hq).mpr (Nat.mul_lt_mul_of_pos_left (Nat.mod_lt x hq) hd)
  rw [e, Nat.add_mul_div_left _ _ hq, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt h]

theorem changed_quotient (x y q : Nat) (hq : 0 < q) (hy : x ≤ y)
    (hne : x/q ≠ y/q) : ∃ t, x < t ∧ t ≤ y ∧ q ∣ t := by
  have hh : x/q < y/q := Nat.lt_of_le_of_ne (Nat.div_le_div_right hy) hne
  exact ⟨y/q*q, (Nat.div_lt_iff_lt_mul hq).mp hh,
    Nat.div_mul_le_self y q, by rw [Nat.mul_comm]; exact Nat.dvd_mul_right _ _⟩

theorem bin_change (q d x a : Nat) (hq : 0 < q) (hd : 0 < d)
    (hc : bin q d x ≠ bin q d (x+a)) :
    ∃ h, 0 < h ∧ h ≤ d*a ∧ q ∣ d*x+h := by
  rw [bin_floor _ _ _ hq hd, bin_floor _ _ _ hq hd] at hc
  have hn : d*x/q ≠ d*(x+a)/q := fun he => hc (by rw [he])
  obtain ⟨t, hs, he, ht⟩ := changed_quotient _ _ _ hq
    (Nat.mul_le_mul_left d (Nat.le_add_right x a)) hn
  rw [Nat.mul_add] at he
  exact ⟨t-d*x, by omega, by omega, by rw [Nat.add_sub_of_le (by omega : d*x ≤ t)]; exact ht⟩

theorem with_flags (q d x a : Nat) (hq : 0 < q) (hd : 0 < d)
    (hc : bin q d x ≠ bin q d (x+a) ∨ q ∣ x ∨ q ∣ x+a) :
    ∃ h, h ≤ d*a ∧ q ∣ d*x+h := by
  rcases hc with hc|hx|hy
  · obtain ⟨h, _, hl, hq'⟩ := bin_change q d x a hq hd hc
    exact ⟨h, hl, hq'⟩
  · exact ⟨0, Nat.zero_le _, by rw [Nat.add_zero]; exact Nat.dvd_mul_left_of_dvd hx d⟩
  · exact ⟨d*a, Nat.le_refl _, by rw [← Nat.mul_add]; exact Nat.dvd_mul_left_of_dvd hy d⟩

def coeff (e K k : Nat) : Nat := 2^(1+e) * 3^(K-k)

theorem odd_factor (t : Nat) : 3^t % 2 = 1 := by
  induction t with
  | zero => rfl
  | succ t ih => rw [Nat.pow_succ, Nat.mul_mod, ih]

theorem exact_shift (e K k : Nat) :
    coeff e K k / 2^(1+e) % 2 = 1 := by
  unfold coeff
  rw [Nat.mul_div_cancel_left _ (Nat.pow_pos (by decide)), odd_factor]

theorem distinct_bins (r t c i j : Nat) (h : i < j) (hj : j < 2^r) :
    (c+3^t*i) % (2^r) ≠ (c+3^t*j) % (2^r) := by
  intro he
  obtain ⟨a, b, he⟩ := Nat.mod_eq_mod_iff.mp he
  have hh : 3^t*j = 3^t*i+3^t*(j-i) := by
    rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt h)]
  have he' : 3^t*(j-i)+b*2^r = a*2^r := by omega
  have hm := congrArg (fun z => z % (2^r)) he'
  simp only [Nat.add_mul_mod_self_right, Nat.mul_mod_left] at hm
  have hc : Nat.Coprime (2^r) (3^t) := Nat.Coprime.pow _ _ (by decide)
  have := Nat.le_of_dvd (show 0 < j-i by omega)
    (hc.dvd_of_dvd_mul_left (Nat.dvd_of_mod_eq_zero hm))
  omega

theorem separate (e f g i j : Nat) (hef : e ≤ f) (hfg : f ≤ g)
    (hi : i < f-e) (hj : j ≤ g-f) :
    1+e+i < 1+f+j ∧ 1+f+j ≤ 1+g := by omega

theorem spend (xs : List Nat) (e : Nat) :
    (xs ++ [1]).sum + e = e + xs.sum + 1 := by
  rw [List.sum_append]; simp; omega

theorem cost_bound (xs : List Nat) (h : ∀ a ∈ xs, a ≤ 2) :
    xs.sum ≤ 2*xs.length := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    have h1 := h a (by simp)
    have h2 := ih (fun b hb => h b (by simp [hb]))
    rw [List.sum_cons, List.length_cons]
    omega

theorem coeff_bound (i l e K k : Nat) (hi : i ≤ l)
    (he : e ≤ 2*i) (hk : K-k ≤ l-i) :
    coeff e K k ≤ 2*4^l := by
  have h1 : 2^(1+e) ≤ 2*4^i := by
    rw [Nat.pow_add, Nat.pow_one, show 4^i = 2^(2*i) by rw [Nat.pow_mul]]
    exact Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide) he)
  have h2 : 3^(K-k) ≤ 4^(l-i) := Nat.le_trans (Nat.pow_le_pow_left (by decide) _)
    (Nat.pow_le_pow_right (by decide) hk)
  unfold coeff
  apply Nat.le_trans (Nat.mul_le_mul h1 h2)
  rw [Nat.mul_assoc, ← Nat.pow_add, Nat.add_sub_of_le hi]
  exact Nat.le_refl _

theorem bin_bound (d b l : Nat) (hd : d ≤ 4) (hb : b ≤ 2*4^l) :
    d*b ≤ 32*4^l := by
  apply Nat.le_trans (Nat.mul_le_mul hd hb)
  rw [← Nat.mul_assoc]
  exact Nat.mul_le_mul_right _ (by decide)

def signCopies (xs : List Nat) : Nat := (xs.map (fun x => 2^(x-1))).prod

theorem sign_partition (xs : List Nat) (h : ∀ a ∈ xs, 0 < a) :
    signCopies xs * 2^xs.length = 2^xs.sum := by
  induction xs with
  | nil => simp [signCopies]
  | cons a xs ih =>
    have hh := h a (by simp)
    have ht := ih (fun b hb => h b (by simp [hb]))
    have ha : 2^(a-1)*2 = 2^a := by rw [← Nat.pow_succ, show (a-1).succ = a by omega]
    rw [List.sum_cons, Nat.pow_add, List.length_cons, Nat.pow_succ,
        show signCopies (a::xs) = 2^(a-1)*signCopies xs by simp [signCopies]]
    grind

theorem relative_scale (l : Nat) :
    4^l*2^(2*l+1) = 2*16^l := by
  rw [Nat.pow_add, Nat.pow_one, Nat.pow_mul]
  change 4^l * (4^l * 2) = 2 * 16^l
  rw [← Nat.mul_assoc, ← Nat.mul_pow, Nat.mul_comm]

theorem relative_bound (A E : Rat) (c : Nat) (h : A ≤ 4^c*E) :
    A*(2^(2*c+1)) ≤ 2*16^c*E := by
  have hp : (0:Rat) ≤ 2^(2*c+1) := by
    exact Rat.pow_nonneg (by decide)
  apply Rat.le_trans (Rat.mul_le_mul_of_nonneg_right h hp)
  have he : (4:Rat)^c * 2^(2*c+1) = 2*16^c := by
    have hx := congrArg (fun n : Nat => (n:Rat)) (relative_scale c)
    simpa only [Rat.natCast_mul, Rat.natCast_pow, Rat.natCast_ofNat] using hx
  rw [show (4:Rat)^c*E * 2^(2*c+1) = 4^c*2^(2*c+1)*E by grind, he]
  exact Rat.le_refl

theorem critical : (4:Rat) * (7/656) = delta/2 := by decide +kernel

theorem subcritical (k : Rat) (h : k < 7/656) : 4*k < delta/2 := by
  rw [← critical]
  exact Rat.mul_lt_mul_of_pos_left h (by decide)

end Primorial.TemporalSpin
#print axioms Primorial.TemporalSpin.exponent_slack
#print axioms Primorial.TemporalSpin.derivative_gaps
#print axioms Primorial.TemporalSpin.normalized
#print axioms Primorial.TemporalSpin.scale
#print axioms Primorial.TemporalSpin.low_frequency
#print axioms Primorial.TemporalSpin.bin_floor
#print axioms Primorial.TemporalSpin.changed_quotient
#print axioms Primorial.TemporalSpin.bin_change
#print axioms Primorial.TemporalSpin.with_flags
#print axioms Primorial.TemporalSpin.odd_factor
#print axioms Primorial.TemporalSpin.exact_shift
#print axioms Primorial.TemporalSpin.distinct_bins
#print axioms Primorial.TemporalSpin.separate
#print axioms Primorial.TemporalSpin.spend
#print axioms Primorial.TemporalSpin.cost_bound
#print axioms Primorial.TemporalSpin.coeff_bound
#print axioms Primorial.TemporalSpin.bin_bound
#print axioms Primorial.TemporalSpin.sign_partition
#print axioms Primorial.TemporalSpin.relative_scale
#print axioms Primorial.TemporalSpin.relative_bound
#print axioms Primorial.TemporalSpin.critical
#print axioms Primorial.TemporalSpin.subcritical
