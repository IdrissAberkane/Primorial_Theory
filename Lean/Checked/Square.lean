import Std

/-!
CH01. Arithmetic of the interval boundary B(D) and a two-direction refinement.
The inequalities use arbitrary multipliers r,s ≥ 2. Interpreting the difference
as an interaction between two independent digit labels requires coprimality.
-/

namespace Primorial.Square

/-- For a unit-step interval of length L, this is L² times its nonconstant
    Fourier energy at D. The definition uses only the integer remainder. -/
def B (D L : Nat) : Nat := (L % D) * (D - L % D)

/-- Exact remainder split with nonnegative terms. -/
theorem split_identity (w z m n : Nat) :
    (w + m*(w+z)) * (z + n*(w+z)) =
      (m+n+1) * (w*z) + m*z*z + n*w*w + (m*n)*(w+z)*(w+z) := by
  grind

/-- If the finer resolution has an incomplete block, its scaled energy
    strictly exceeds the old scaled energy multiplied by the radix. -/
theorem strict_growth (D r L : Nat) (hD : 0 < D) (hr : 2 ≤ r)
    (hL : ¬ D*r ∣ L) : r * B D L < B (D*r) L := by
  let j := L % (D*r)
  let w := j % D
  let z := D - w
  let m := j / D
  let n := r - (m+1)
  have hj : 0 < j := Nat.pos_of_ne_zero (fun e => hL (Nat.dvd_of_mod_eq_zero e))
  have hlt : j < D*r := Nat.mod_lt L (Nat.mul_pos hD (by omega))
  have hm : m < r := Nat.div_lt_of_lt_mul hlt
  have hw : w < D := Nat.mod_lt j hD
  have hz : 0 < z := by unfold z; omega
  have hwz : w+z=D := by unfold z; omega
  have hmn : m+n+1=r := by unfold n; omega
  have hj₁ : w+m*D=j := by
    rw [Nat.mul_comm m D]
    exact Nat.mod_add_div j D
  have hj₂ : z+n*D=D*r-j := by
    have H : D*r = D*m + D*n + D := by
      conv => lhs; rhs; rw [← hmn]
      rw [Nat.mul_add, Nat.mul_add, Nat.mul_one]
    rw [Nat.mul_comm D m, Nat.mul_comm D n] at H
    omega
  have hsplit := split_identity w z m n
  rw [hwz, hj₁, hj₂, hmn] at hsplit
  have hmod : L % D = w := (Nat.mod_mod_of_dvd L (Nat.dvd_mul_right D r)).symm
  change r * (L % D * (D-L%D)) < j * (D*r-j)
  rw [hmod, hsplit]
  change r * (w*z) < _
  by_cases hm0 : m = 0
  · have hw0 : 0 < w := by rw [hm0, Nat.zero_mul, Nat.add_zero] at hj₁; omega
    have hpos : 0 < n*w*w := Nat.mul_pos (Nat.mul_pos (by omega) hw0) hw0
    omega
  · have hpos : 0 < m*z*z := Nat.mul_pos (Nat.mul_pos (Nat.pos_of_ne_zero hm0) hz) hz
    omega

/-- Signed mixed difference avoids truncating a negative answer to zero. -/
def mixed (Q r s L : Nat) : Int :=
  (B (Q*r*s) L : Int) + B Q L - B (Q*r) L - B (Q*s) L

theorem zero_on_blocks (D L : Nat) (h : D ∣ L) : B D L = 0 := by
  simp [B, Nat.mod_eq_zero_of_dvd h]

/-- The complete sign and equality classification for the interval polynomial. -/
theorem mixed_sign (Q r s L : Nat) (hq : 0 < Q) (hr : 2 ≤ r) (hs : 2 ≤ s) :
    0 ≤ mixed Q r s L ∧ (mixed Q r s L = 0 ↔ Q*r*s ∣ L) := by
  have hswitch : Q*s*r = Q*r*s := Nat.mul_right_comm Q s r
  by_cases h : Q*r*s ∣ L
  · have h₁ := Nat.dvd_trans (Nat.dvd_mul_right (Q*r) s) h
    have h₂ : Q*s ∣ L := Nat.dvd_trans (Nat.dvd_mul_right (Q*s) r) (hswitch.symm ▸ h)
    have h₀ := Nat.dvd_trans (Nat.dvd_mul_right Q r) h₁
    simp [mixed, zero_on_blocks _ _ h, zero_on_blocks _ _ h₁,
      zero_on_blocks _ _ h₂, zero_on_blocks _ _ h₀, h]
  · have h₁ := strict_growth (Q*r) s L (Nat.mul_pos hq (by omega)) hs h
    have h₂ := strict_growth (Q*s) r L (Nat.mul_pos hq (by omega)) hr (by rw [hswitch]; exact h)
    rw [hswitch] at h₂
    have := Nat.mul_le_mul_right (B (Q*r) L) hs
    have := Nat.mul_le_mul_right (B (Q*s) L) hr
    unfold mixed
    omega

theorem mixed_3_2_3_7 :
    (B 3 7, B 6 7, B 9 7, B 18 7, mixed 3 2 3 7) = (2,5,14,77,60) := by
  decide

/-- The pullback frequencies 2k and the two restriction classes k+2t.
    At this repeated prime, the second class contains no old frequency. -/
theorem binary_branches :
    (List.range 2).map (fun k => 2*k) = [0,2] ∧
    (List.range 2).map (fun t => 0 + 2*t) = [0,2] ∧
    (List.range 2).map (fun t => 1 + 2*t) = [1,3] := by
  decide

/-- Values attained by a balanced count vector with N observations in k cells. -/
def occurs (N k a : Nat) : Prop :=
  a = N/k ∨ (¬ k ∣ N ∧ a = N/k + 1)

/-- Integer test for an independent table with balanced margins.
    Each putative joint count a·b/N must be integral when N > 0. -/
def passes (N r s : Nat) : Prop :=
  ∀ a b, occurs N r a → occurs N s b → N ∣ a*b

theorem interior_count (N k : Nat) (hN : 2 ≤ N) (hk : 2 ≤ k) :
    ∃ c, occurs N k c ∧ 0 < c ∧ c < N := by
  by_cases h : k ≤ N
  · exact ⟨N/k, Or.inl rfl, Nat.div_pos h (by omega), Nat.div_lt_self (by omega) hk⟩
  · have hsmall : N < k := by omega
    exact ⟨1, Or.inr ⟨Nat.not_dvd_of_pos_of_lt (by omega) hsmall,
      by rw [Nat.div_eq_of_lt hsmall]⟩, by omega, by omega⟩

theorem uniform_margin (N r s : Nat) (hN : 2 ≤ N) (hs : 2 ≤ s)
    (test : passes N r s) : r ∣ N := by
  apply Classical.byContradiction
  intro h
  obtain ⟨c, hc, hpos, hlt⟩ := interior_count N s hN hs
  have ha := test (N/r) c (Or.inl rfl) hc
  have hb := test (N/r+1) c (Or.inr ⟨h, rfl⟩) hc
  have hd := Nat.dvd_sub hb ha
  rw [Nat.succ_mul, Nat.add_sub_cancel_left] at hd
  exact Nat.not_dvd_of_pos_of_lt hpos hlt hd

theorem pass_iff (N r s : Nat) (hr : 2 ≤ r) (hs : 2 ≤ s) (hcop : r.Coprime s) :
    passes N r s ↔ N ≤ 1 ∨ r*s ∣ N := by
  constructor
  · intro test
    by_cases h : N ≤ 1
    · exact Or.inl h
    · have hN : 2 ≤ N := by omega
      have flip : passes N s r := by
        intro a b ha hb
        rw [Nat.mul_comm]
        exact test _ _ hb ha
      exact Or.inr (hcop.mul_dvd_of_dvd_of_dvd
        (uniform_margin N r s hN hs test) (uniform_margin N s r hN hr flip))
  · intro h a b ha hb
    rcases h with h | h
    · by_cases h0 : N=0
      · subst N
        simp [occurs] at ha
        simp [ha]
      · have : N=1 := by omega
        simp [this]
    · have hd₁ := Nat.dvd_trans (Nat.dvd_mul_right r s) h
      have hd₂ := Nat.dvd_trans (Nat.dvd_mul_left s r) h
      have ha' := ha.resolve_right (fun k => k.1 hd₁)
      have hb' := hb.resolve_right (fun k => k.1 hd₂)
      obtain ⟨t, rfl⟩ := h
      rw [ha', hb']
      have h₁ : r*s*t/r=s*t := by
        rw [Nat.mul_assoc, Nat.mul_div_cancel_left _ (by omega : 0 < r)]
      have h₂ : r*s*t/s=r*t := by
        rw [Nat.mul_comm r s, Nat.mul_assoc, Nat.mul_div_cancel_left _ (by omega : 0 < s)]
      rw [h₁,h₂]
      exact ⟨t, by grind⟩

/-- For four integer masses a,b,c,d, the second harmonic is inherited.
    The two odd conjugate modes have matching squared absolute values. -/
theorem binary_parseval (a b c d : Int) :
    (a+b+c+d)^2 + (a-b+c-d)^2 + 2*((a-c)^2+(b-d)^2) =
      4*(a^2+b^2+c^2+d^2) := by
  grind

/-- Every parent passes the independence test exactly in the short-window
    and complete-block cases. This is the integer part of the entropy proof. -/
theorem square_test (Q r s L : Nat) (hq : 0 < Q) (hr : 2 ≤ r) (hs : 2 ≤ s)
    (hcop : r.Coprime s) :
    (∀ N, occurs L Q N → passes N r s) ↔ L ≤ Q ∨ Q*r*s ∣ L := by
  simp only [pass_iff _ r s hr hs hcop, Nat.mul_assoc Q r s]
  constructor
  · intro H
    by_cases hsmall : L ≤ Q
    · exact Or.inl hsmall
    · right
      have hpos := Nat.div_pos (show Q ≤ L by omega) hq
      have hs3 : 3 ≤ r*s := by
        have := Nat.mul_le_mul_left r hs
        omega
      have hlow := H (L/Q) (Or.inl rfl)
      by_cases hqL : Q ∣ L
      · have hbig : 1 < L/Q := by
          apply Classical.byContradiction
          intro hle
          have H1 : L/Q=1 := by omega
          have H2 := Nat.mul_div_cancel' hqL
          rw [H1,Nat.mul_one] at H2
          omega
        have hprod := Nat.mul_dvd_mul_left Q (hlow.resolve_left (by omega))
        rw [Nat.mul_div_cancel' hqL] at hprod
        exact hprod
      · have hhigh := (H (L/Q+1) (Or.inr ⟨hqL, rfl⟩)).resolve_left (by omega)
        rcases hlow with h1 | h1
        · exact False.elim (Nat.not_dvd_of_pos_of_lt (by omega) (by omega) hhigh)
        · have hdiff := Nat.dvd_sub hhigh h1
          rw [Nat.add_sub_cancel_left] at hdiff
          exact False.elim (Nat.not_dvd_of_pos_of_lt (by omega) (by omega) hdiff)
  · intro h N hn
    rcases h with small | full
    · left
      rcases Nat.eq_or_lt_of_le small with heq | hlt
      · subst L
        exact Nat.le_of_eq ((hn.resolve_right (fun t => t.1 (Nat.dvd_refl Q))).trans (Nat.div_self hq))
      · unfold occurs at hn
        rw [Nat.div_eq_of_lt hlt] at hn
        omega
    · right
      have hqL := Nat.dvd_trans (Nat.dvd_mul_right Q (r*s)) full
      rw [hn.resolve_right (fun t => t.1 hqL)]
      obtain ⟨t, rfl⟩ := full
      rw [Nat.mul_assoc, Nat.mul_div_cancel_left _ hq]
      exact Nat.dvd_mul_right _ _

end Primorial.Square

#print axioms Primorial.Square.split_identity
#print axioms Primorial.Square.strict_growth
#print axioms Primorial.Square.zero_on_blocks
#print axioms Primorial.Square.mixed_sign
#print axioms Primorial.Square.mixed_3_2_3_7
#print axioms Primorial.Square.binary_branches
#print axioms Primorial.Square.interior_count
#print axioms Primorial.Square.uniform_margin
#print axioms Primorial.Square.pass_iff
#print axioms Primorial.Square.binary_parseval
#print axioms Primorial.Square.square_test
