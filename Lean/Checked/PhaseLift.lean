import Std

/-! CH09. Exact costs of preserving and increasing a prepared precision.
Integer algebra for one fixed timing, sharp finite capacity bounds, a
greedy assignment with missing entries, and separation of histories. -/

namespace Primorial.PhaseLift

theorem slice_test {p M H a b x y c : Int} (hp : p ≠ 0)
    (hu : (p*H).natAbs.Coprime M.natAbs)
    (ha : p*x = M*a-c) (hb : p*y = M*b-c) :
    H ∣ x-y ↔ p*H ∣ a-b := by
  rw [← Int.mul_dvd_mul_iff_left hp, show p*(x-y)=M*(a-b) by grind]
  constructor
  · intro h
    have hh := Int.natAbs_dvd_natAbs.mpr h
    rw [Int.natAbs_mul M] at hh
    exact Int.natAbs_dvd_natAbs.mp (hu.dvd_of_dvd_mul_left hh)
  · rintro ⟨i,hi⟩
    exact ⟨M*i, by grind⟩

theorem hidden_shift {p M H a b x y c h : Int} (hp : p ≠ 0)
    (ha : p*x = M*a-c) (hb : p*y = M*b-c) (hd : a-b = p*H*h) :
    x-y = M*H*h := by
  apply Int.eq_of_mul_eq_mul_left hp
  grind

theorem packet_size (p r g : Nat) :
    p^r*p^(g+1) = p*p^(r+g) := by
  rw [Nat.pow_succ, Nat.pow_add]
  grind

theorem full_quota {p H q c : Nat} (hp : 0 < p) (hH : 0 < H)
    (h : H*(p*q) ≤ p*H*c) : q ≤ c := by
  apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos hp hH)
  rwa [show p*H*q=H*(p*q) by grind]

theorem uncovered {L : Nat} (used : List (Fin L)) (h : used.length < L) :
    ∃ a : Fin L, a ∉ used := by
  apply Decidable.byContradiction
  intro hn
  have hs : List.finRange L ⊆ used := by
    intro a _
    exact Decidable.byContradiction (fun he => hn ⟨a,he⟩)
  have he := (List.nodup_finRange L).length_le_of_subset hs
  simp at he
  omega

/-- Each slot covers at most one label. A label can also mean the hidden
    input lift that causes the chosen slot to hit a fixed target phase. -/
theorem reserve_bound {L t D T : Nat} (f : Nat → Fin L)
    (h : ∀ a : Fin L, ∃ i : Nat, t+D*i ≤ T ∧ f i = a) :
    t+D*(L-1) ≤ T := by
  apply Decidable.byContradiction
  intro hb
  have hL : 0 < L := Nat.zero_lt_of_lt (f 0).isLt
  obtain ⟨a,ha⟩ := uncovered ((List.range (L-1)).map f) (by simp; omega)
  obtain ⟨i,hi,he⟩ := h a
  apply ha
  apply List.mem_map.mpr
  refine ⟨i,List.mem_range.mpr ?_,he⟩
  apply Nat.lt_of_not_ge
  intro hg
  exact hb (Nat.le_trans (Nat.add_le_add_left (Nat.mul_le_mul_left D hg) t) hi)

theorem aligned_slot {t D i L : Nat} (h : i < L) :
    t+D*i ≤ t+D*(L-1) :=
  Nat.add_le_add_left (Nat.mul_le_mul_left D (by omega)) t

theorem short_slot {p D t i L : Nat} (hd : p ≤ D) (ht : t < p)
    (hi : i < L-1) : t+D*i ≤ D*(L-1) := by
  have hn := Nat.mul_le_mul_left D (show i+1 ≤ L-1 by omega)
  rw [Nat.mul_add, Nat.mul_one] at hn
  omega

theorem blind_support {L : Nat} (row rest : Fin L → Nat) (m : Nat)
    (h : ∀ a b, row a + rest b = m) (a : Fin L) :
    ∀ b, row b = row a := by
  intro b
  exact Nat.add_right_cancel ((h b a).trans (h a a).symm)

theorem blind_minimum {L : Nat} (row : List (Fin L)) (a : Fin L)
    (ha : a ∈ row) (h : ∀ b, row.count b = row.count a) : L ≤ row.length := by
  have hs : List.finRange L ⊆ row := by
    intro b _
    rw [← List.count_pos_iff, h, List.count_pos_iff]
    exact ha
  have he := (List.nodup_finRange L).length_le_of_subset hs
  simpa using he

def Assigned {L : Nat} (ok : Nat → Fin L → Prop) : List (Fin L) → Prop
  | [] => True
  | a :: xs => ok xs.length a ∧ Assigned ok xs

theorem select {L n : Nat} (ok : Nat → Fin L → Prop)
    (h : ∀ i, i < n → ∃ banned : List (Fin L), banned.length+i < L ∧
      ∀ a, a ∉ banned → ok i a) :
    ∃ xs : List (Fin L), xs.length = n ∧ xs.Nodup ∧ Assigned ok xs := by
  induction n with
  | zero => exact ⟨[],rfl,by simp,trivial⟩
  | succ n ih =>
    obtain ⟨xs,he,hn,hs⟩ := ih (fun i hi => h i (by omega))
    obtain ⟨b,hb,hc⟩ := h n (by omega)
    obtain ⟨a,ha⟩ := uncovered (b ++ xs) (by rw [List.length_append,he]; exact hb)
    simp only [List.mem_append,not_or] at ha
    exact ⟨a :: xs,by simp [he], List.nodup_cons.mpr ⟨ha.2,hn⟩,
      (by rw [he]; exact hc a ha.1 : ok xs.length a),hs⟩

/-- The first L-q requests each miss at most one symbol.
    The last q requests can take any symbol. -/
theorem assign_all {L q : Nat} (hq : 0 < q) (ok : Nat → Fin L → Prop)
    (hr : ∀ i, i < L-q → ∃ b, ∀ a, a ≠ b → ok i a)
    (hf : ∀ i, L-q ≤ i → ∀ a, ok i a) :
    ∃ xs : List (Fin L), xs.length = L ∧ xs.Nodup ∧ Assigned ok xs := by
  apply select
  intro i hi
  by_cases h : i < L-q
  · obtain ⟨b,hb⟩ := hr i h
    exact ⟨[b],by simp; omega,fun a ha => hb a (by simpa using ha)⟩
  · exact ⟨[],by simp; omega,fun a _ => hf i (by omega) a⟩

theorem budget_gap {p D L : Nat} (hp : 0 < p) (hd : p ≤ D) (hl : 0 < L) :
    p-1 + D*(L-1) + (D-p) = D*L - 1 := by
  have hm := Nat.mul_le_mul_left D hl
  rw [Nat.mul_one] at hm
  rw [Nat.mul_sub,Nat.mul_one]
  omega

theorem example_costs :
    9*(3-1) = 18 ∧ 2+9*(3-1) = 20 ∧ 9*3-1 = 26 ∧
    9*(9-1) = 72 ∧ 2+9*(9-1) = 74 ∧ 9*9-1 = 80 := by decide

/- Reverse lists keep the last choice at the head. -/
variable {α : Type}

def reach (r g : Nat) (next : Nat → Int → α → Int) (x : Int) : List α → Int
  | [] => x
  | a :: xs => next (r+xs.length*g) (reach r g next x xs) a

/-- At input precision s one letter consumes a digit, leaves all
    lower congruences exact, and separates the chosen lifts. -/
structure Law (p : Int) (g : Nat) (next : Nat → Int → α → Int) : Prop where
  lower : ∀ s h x y i j, h < s → p^(h+1) ∣ x-y →
    p^h ∣ next s x i - next s y j
  recover : ∀ s x y i j, 0 < s → p ∣ x-y →
    p^(s+g) ∣ next s x i - next s y j → p^s ∣ x-y
  separate : ∀ s x i j, 0 < s → p^(s+g) ∣ next s x i - next s x j → i=j

theorem preserved {p : Int} {r g : Nat} {next : Nat → Int → α → Int}
    (law : Law p g next) (x : Int) (u v : List α)
    (hlen : u.length = v.length) (hlim : u.length ≤ r) :
    p^(r-u.length) ∣ reach r g next x u - reach r g next x v := by
  induction u generalizing v with
  | nil =>
    have hv : v = [] := List.eq_nil_of_length_eq_zero hlen.symm
    rw [hv,Int.sub_self]
    exact Int.dvd_zero _
  | cons i u ih =>
    cases v with
    | nil => simp at hlen
    | cons j v =>
      simp only [List.length_cons,Nat.succ.injEq] at hlim hlen
      rw [reach, reach,← hlen,List.length_cons]
      apply law.lower _ _ _ _ _ _ (by omega)
      rw [show r-(u.length+1)+1=r-u.length by omega]
      exact ih v hlen (by omega)

/-- Up through the starting precision, the final residue decodes
    the whole sequence of lift choices for a fixed actual start. -/
theorem decode {p : Int} {r g : Nat} {next : Nat → Int → α → Int}
    (law : Law p g next) (x : Int) (u v : List α)
    (hlen : u.length = v.length) (hlim : u.length ≤ r)
    (he : p^(r+u.length*g) ∣ reach r g next x u - reach r g next x v) :
    u = v := by
  induction u generalizing v with
  | nil => exact (List.eq_nil_of_length_eq_zero hlen.symm).symm
  | cons i u ih =>
    cases v with
    | nil => simp at hlen
    | cons j v =>
      simp only [List.length_cons,Nat.succ.injEq] at hlim hlen
      have hl := preserved law x u v hlen (show u.length ≤ r by omega)
      have hd : p ∣ p^(r-u.length) := by
        rw [show r-u.length = r-u.length-1+1 by omega,Nat.add_comm,Int.pow_add,Int.pow_one]
        exact ⟨_,rfl⟩
      rw [reach,reach,← hlen,List.length_cons,Nat.add_mul,Nat.one_mul,← Nat.add_assoc] at he
      have hv := ih v hlen (by omega) (law.recover _ _ _ _ _ (by omega) (Int.dvd_trans hd hl) he)
      subst v
      rw [law.separate _ _ i j (by omega) he]

theorem lag_size {r g l p : Nat} (hl : l ≤ r) :
    p^(r-l) * (p^(g+1))^l = p^(r+l*g) := by
  rw [← Nat.pow_mul,← Nat.pow_add]
  congr 1
  rw [Nat.add_mul,Nat.one_mul,Nat.mul_comm g l]
  omega

/-- For inputs in one wait slice, changing the setting leaves
    the cleared equation unchanged modulo p^s. -/
theorem law_of_exchange {p : Int} {g : Nat} {next : Nat → Int → α → Int}
    (hp : p ≠ 0)
    (hd : ∀ s h x y i j, h < s → p ∣ x-y → ∃ M : Int,
      (p*p^h).natAbs.Coprime M.natAbs ∧
      p*p^h ∣ p*(next s x i-next s y j)-M*(x-y))
    (hs : ∀ s x i j, 0 < s → p^(s+g) ∣ next s x i - next s x j → i=j) :
    Law p g next := by
  have he (s h : Nat) (x y : Int) (i j : α) (hi : h < s) (hy : p ∣ x-y) :
      p^h ∣ next s x i-next s y j ↔ p^(h+1) ∣ x-y := by
    obtain ⟨M,hu,t,ht⟩ := hd s h x y i j hi hy
    rw [← Int.mul_dvd_mul_iff_left hp,Nat.add_comm,Int.pow_add,Int.pow_one]
    constructor
    · rintro ⟨z,hz⟩
      have hh : p*p^h ∣ M*(x-y) := ⟨z-t, by grind⟩
      have hw := Int.natAbs_dvd_natAbs.mpr hh
      rw [Int.natAbs_mul M] at hw
      exact Int.natAbs_dvd_natAbs.mp (hu.dvd_of_dvd_mul_left hw)
    · rintro ⟨z,hz⟩
      exact ⟨M*z+t, by grind⟩
  refine ⟨?_,?_,hs⟩
  · intro s h x y i j hi hz
    have hh : p ∣ p^(h+1) := by
      rw [Nat.add_comm,Int.pow_add,Int.pow_one]
      exact ⟨_,rfl⟩
    exact (he s h x y i j hi (Int.dvd_trans hh hz)).mpr hz
  · intro s x y i j hpos hy hz
    have hh : p^(s-1) ∣ p^(s+g) := by
      rw [show s+g = s-1+(1+g) by omega,Int.pow_add]
      exact ⟨_,rfl⟩
    have h := (he s (s-1) x y i j (by omega) hy).mp (Int.dvd_trans hh hz)
    rwa [Nat.sub_add_cancel hpos] at h

end Primorial.PhaseLift
#print axioms Primorial.PhaseLift.slice_test
#print axioms Primorial.PhaseLift.hidden_shift
#print axioms Primorial.PhaseLift.packet_size
#print axioms Primorial.PhaseLift.full_quota
#print axioms Primorial.PhaseLift.uncovered
#print axioms Primorial.PhaseLift.reserve_bound
#print axioms Primorial.PhaseLift.aligned_slot
#print axioms Primorial.PhaseLift.short_slot
#print axioms Primorial.PhaseLift.blind_support
#print axioms Primorial.PhaseLift.blind_minimum
#print axioms Primorial.PhaseLift.select
#print axioms Primorial.PhaseLift.assign_all
#print axioms Primorial.PhaseLift.budget_gap
#print axioms Primorial.PhaseLift.example_costs
#print axioms Primorial.PhaseLift.preserved
#print axioms Primorial.PhaseLift.decode
#print axioms Primorial.PhaseLift.lag_size
#print axioms Primorial.PhaseLift.law_of_exchange
