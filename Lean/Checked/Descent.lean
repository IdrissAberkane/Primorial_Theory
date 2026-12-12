import Std

/-! CH07. Numerical coverage in fixed-width codes.
    Read each list of labels from the last branch back to the root.
    An edge witnessing B*x = D(j)*y + d(j) is an exact division. -/
namespace Primorial.Descent

def parent (B : Nat) (D : Nat → Nat) (y : Nat) : Nat :=
  (D (y % B) * y + (B-1)) / B

/-- Complement of the remainder of D(j)*j - 1. -/
def offset (B : Nat) (D : Nat → Nat) (j : Nat) : Nat :=
  B-1-((D j*j + (B-1)) % B)

structure Code (B : Nat) (D : Nat → Nat) : Prop where
  size : 2 ≤ B
  range : ∀ j, j < B → 0 < D j ∧ D j < B
  unit : ∀ j, j < B → B.Coprime (D j)

def Edge (B : Nat) (D : Nat → Nat) (j x y : Nat) : Prop :=
  j < B ∧ 0 < y ∧ B*x = D j*y + offset B D j

def Test (B : Nat) (D : Nat → Nat) : Prop :=
  ∀ j, 2 ≤ j → j < B → B ≤ (B-D j)*j

inductive Path (B : Nat) (D : Nat → Nat) (root : Nat) : Nat → List Nat → Prop
  | start : Path B D root root []
  | step {x y j l} : Path B D root x l → Edge B D j x y → x ≠ y →
                    Path B D root y (j::l)

variable {B : Nat} {D : Nat → Nat}

theorem offset_lt (hB : 0 < B) (D : Nat → Nat) (j : Nat) :
    offset B D j < B := by
  unfold offset
  omega

theorem offset_value (hB : 0 < B) (j y : Nat) (D : Nat → Nat) (h : j = y % B) :
    B * ((D j*y + (B-1))/B) = D j*y + offset B D j := by
  have he : (D j*j+(B-1))%B = (D j*y+(B-1))%B := by
    rw [Nat.add_mod, Nat.add_mod (D j*y)]
    have hj : D j*j%B = D j*y%B := by
      conv => lhs; arg 1; arg 2; rw [h]
      exact Nat.mul_mod_mod _ _ _
    rw [hj]
  unfold offset
  rw [he]
  have := Nat.mod_add_div (D j*y+(B-1)) B
  have := Nat.mod_lt (D j*y+(B-1)) hB
  omega

theorem offset_residue (hB : 0 < B) (D : Nat → Nat) (j : Nat) (hj : j < B) :
    (D j*j + offset B D j) % B = 0 := by
  rw [← offset_value hB j j D (Nat.mod_eq_of_lt hj).symm, Nat.mul_mod_right]

theorem cancel_label {a : Nat} (h : B.Coprime a) {x y : Nat}
    (hx : x < B) (hy : y < B) (he : a*x%B = a*y%B) : x = y := by
  have small (i j : Nat) (hi : i < B) (hh : a*i%B = a*j%B) : i ≤ j := by
    have hd := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq hh)
    rw [← Nat.mul_sub] at hd
    have hz := Nat.mod_eq_zero_of_dvd (h.dvd_of_dvd_mul_left hd)
    rwa [Nat.mod_eq_of_lt (show i-j < B by omega), Nat.sub_eq_zero_iff_le] at hz
  exact Nat.le_antisymm (small x y hx he) (small y x hy he.symm)

theorem edge_iff (h : Code B D) (j x y : Nat) :
    Edge B D j x y ↔ 0 < y ∧ j = y%B ∧ x = parent B D y := by
  have hb : 0 < B := by have := h.size; omega
  constructor
  · rintro ⟨hj, hy, hx⟩
    have recover (n z : Nat) (hz : B*z = D j*n + offset B D j) :
        D j*n+(B-1) = (B-1-offset B D j)+B*z := by
      have := offset_lt hb D j
      omega
    have modid (n z : Nat) (hz : B*z = D j*n + offset B D j) :
        D j*n%B = D j*j%B := by
      have hv := offset_value hb j j D (Nat.mod_eq_of_lt hj).symm
      have hn : D j*n + B*((D j*j + (B-1))/B) = D j*j + B*z := by omega
      exact (Nat.add_mul_mod_self_left (D j*n) B _).symm.trans
        ((congrArg (fun u => u%B) hn).trans (Nat.add_mul_mod_self_left _ _ _))
    have he : j = y % B := by
      apply cancel_label (h.unit j hj) hj (Nat.mod_lt y hb)
      rw [Nat.mul_mod_mod, modid y x hx]
    refine ⟨hy, he, ?_⟩
    unfold parent
    rw [← he, recover y x hx, Nat.add_mul_div_left _ _ hb,
        Nat.div_eq_of_lt (by omega), Nat.zero_add]
  · rintro ⟨hy, rfl, rfl⟩
    exact ⟨Nat.mod_lt _ hb, hy, offset_value hb _ _ D rfl⟩

theorem parent_positive (h : Code B D) {y : Nat} (hy : 0 < y) : 0 < parent B D y := by
  have hb : 0 < B := by have := h.size; omega
  apply Nat.div_pos _ hb
  have := Nat.mul_pos (h.range _ (Nat.mod_lt y hb)).1 hy
  omega

theorem parent_bound (h : Code B D) (y : Nat) : parent B D y ≤ y := by
  have hb : 0 < B := by have := h.size; omega
  have := Nat.mul_le_mul_right y (Nat.le_of_lt (h.range _ (Nat.mod_lt y hb)).2)
  apply Nat.le_of_lt_succ
  rw [parent, Nat.div_lt_iff_lt_mul hb, Nat.succ_mul, Nat.mul_comm y B]
  omega

theorem strict_iff (h : Code B D) (y : Nat) :
    parent B D y < y ↔ B ≤ (B-D (y%B))*y := by
  have hb : 0 < B := by have := h.size; omega
  rw [parent, Nat.div_lt_iff_lt_mul hb, Nat.mul_comm y B, Nat.sub_mul]
  omega

theorem fixed_iff (h : Code B D) (y : Nat) :
    parent B D y = y ↔ y < B ∧ (B-D y)*y < B := by
  have hb : 0 < B := by have := h.size; omega
  have hl := (h.range _ (Nat.mod_lt y hb)).2
  have ha := Nat.mul_le_mul_right y (show 1 ≤ B-D (y%B) by omega)
  rw [Nat.one_mul] at ha
  have hp := parent_bound h y
  have hi := strict_iff h y
  by_cases hlt : y < B
  · rw [Nat.mod_eq_of_lt hlt] at hi
    omega
  · omega

theorem one_fixed (h : Code B D) : parent B D 1 = 1 := by
  have h1 : 1 < B := h.size
  have := (h.range _ h1).1
  rw [fixed_iff h 1, Nat.mul_one]
  omega

theorem descent_test (h : Code B D) :
    Test B D ↔ ∀ y, 2 ≤ y → parent B D y < y := by
  constructor
  · intro test y hy
    have hbound := parent_bound h y
    by_cases hfix : parent B D y = y
    · obtain ⟨hlt, hs⟩ := (fixed_iff h y).mp hfix
      have := test y hy hlt
      omega
    · omega
  · intro hall j hj hlt
    have := (strict_iff h j).mp (hall j hj)
    rwa [Nat.mod_eq_of_lt hlt] at this

theorem half_test (bound : ∀ j, j < B → 2*D j ≤ B) :
    Test B D := by
  intro j hj hlt
  have hh := bound j hlt
  have := Nat.mul_le_mul_left (B-D j) hj
  omega

theorem component (h : Code B D) (y : Nat) (hy : 0 < y) :
    ∃ r l, 0 < r ∧ parent B D r = r ∧ Path B D r y l := by
  induction y using Nat.strongRecOn with
  | ind y ih =>
    have hb := parent_bound h y
    by_cases hfix : parent B D y = y
    · exact ⟨y, [], hy, hfix, .start⟩
    obtain ⟨r,l,hr,hf,hp⟩ :=
      ih (parent B D y) (by omega) (parent_positive h hy)
    exact ⟨r,(y%B)::l,hr,hf,.step hp ((edge_iff h _ _ _).mpr ⟨hy,rfl,rfl⟩) hfix⟩

theorem path_fixed (h : Code B D) {r y : Nat} {l : List Nat}
    (p : Path B D r y l) (hf : parent B D y = y) : r = y ∧ l = [] := by
  cases p with
  | start => exact ⟨rfl,rfl⟩
  | step _ edge ne =>
    obtain ⟨_,_,he⟩ := (edge_iff h _ _ _).mp edge
    exact False.elim (ne (he.trans hf))

theorem unique_component (h : Code B D) {r s y : Nat} {l m : List Nat}
    (fr : parent B D r = r) (fs : parent B D s = s)
    (p : Path B D r y l) (q : Path B D s y m) : r = s ∧ l = m := by
  induction p generalizing m with
  | start =>
    obtain ⟨hs,hm⟩ := path_fixed h q fr
    exact ⟨hs.symm,hm.symm⟩
  | step p edge ne ih =>
    obtain ⟨_,hj,hx⟩ := (edge_iff h _ _ _).mp edge
    cases q with
    | start => exact False.elim (ne (hx.trans fs))
    | step q e _ =>
      obtain ⟨_,hj',hx'⟩ := (edge_iff h _ _ _).mp e
      rw [hx'.trans hx.symm] at q
      obtain ⟨eq,eq'⟩ := ih q
      rw [eq,eq',hj,hj']
      exact ⟨rfl,rfl⟩

theorem coverage_iff (h : Code B D) :
    (∀ y, 0 < y → ∃ l, Path B D 1 y l) ↔ Test B D := by
  constructor
  · intro cover j hj hlt
    obtain ⟨l,p⟩ := cover j (by omega)
    apply Classical.byContradiction
    intro hf
    have := (path_fixed h p ((fixed_iff h j).mpr ⟨hlt,by omega⟩)).1
    omega
  · intro test y hy
    obtain ⟨r,l,hr,hf,p⟩ := component h y hy
    have hr1 : r = 1 := by
      by_cases h2 : 2 ≤ r
      · have := (descent_test h).mp test r h2
        omega
      · omega
    rw [hr1] at p
    exact ⟨l,p⟩

/-- B = 16. The optional special denominator is used at just one residue.
    Setting k = 16 retains the original table. -/
def table (k j : Nat) := if j = k then 9 else if j < 8 then 3 else if j < 15 then 5 else 1

theorem table_code (k : Nat) : Code 16 (table k) := by
  constructor
  · decide
  · intro j _
    unfold table
    split <;> first | decide | split <;> first | decide | split <;> decide
  · intro j _
    unfold table
    split <;> first | decide | split <;> first | decide | split <;> decide

theorem table_good (k : Nat) (hk : k = 16 ∨ k = 3) : Test 16 (table k) := by
  intro j hj hlt
  unfold table
  split <;> first | omega | split <;> first | omega | split <;> omega

theorem ordinary_coverage (y : Nat) (hy : 0 < y) : ∃ l, Path 16 (table 16) 1 y l :=
  (coverage_iff (table_code 16)).mpr (table_good 16 (Or.inl rfl)) y hy

theorem improved_coverage (y : Nat) (hy : 0 < y) : ∃ l, Path 16 (table 3) 1 y l :=
  (coverage_iff (table_code 3)).mpr (table_good 3 (Or.inr rfl)) y hy

theorem two_trapped : parent 16 (table 2) 2 = 2 := by decide

theorem two_excluded (l : List Nat) : ¬ Path 16 (table 2) 1 2 l := by
  intro p
  have := (path_fixed (table_code 2) p two_trapped).1
  omega

theorem trap_roots (y : Nat) (hy : 0 < y) :
    parent 16 (table 2) y = y ↔ y = 1 ∨ y = 2 := by
  rw [fixed_iff (table_code 2)]
  unfold table
  split <;> first | omega | split <;> first | omega | split <;> omega

theorem vertical (k x : Nat) (hk : k ≠ 15) (hx : 0 < x) :
    Edge 16 (table k) 15 x (16*x-1) := by
  have ha : table k 15 = 1 := by simp [table, Ne.symm hk]
  have hb : offset 16 (table k) 15 = 1 := by
    unfold offset
    rw [ha]
  unfold Edge
  rw [ha,hb]
  omega

theorem witness :
    Path 16 (table 2) 1 242 [2,9,11,14,5] ∧
    242 % 16 = 2 ∧ 242 % 3 = 2 ∧ 242 % 5 = 2 := by
  constructor
  · have e₁ : Edge 16 (table 2) 5 1 5 := by unfold Edge; decide
    have e₂ : Edge 16 (table 2) 14 5 14 := by unfold Edge; decide
    have e₃ : Edge 16 (table 2) 11 14 43 := by unfold Edge; decide
    have e₄ : Edge 16 (table 2) 9 43 137 := by unfold Edge; decide
    have e₅ : Edge 16 (table 2) 2 137 242 := by unfold Edge; decide
    exact .step (.step (.step (.step (.step .start e₁ (by decide)) e₂ (by decide))
      e₃ (by decide)) e₄ (by decide)) e₅ (by decide)
  · decide

theorem sibling : Path 16 (table 3) 1 3 [3,2] := by
  have e₁ : Edge 16 (table 3) 2 1 2 := by unfold Edge; decide
  have e₂ : Edge 16 (table 3) 3 2 3 := by unfold Edge; decide
  exact .step (.step .start e₁ (by decide)) e₂ (by decide)

end Primorial.Descent

#print axioms Primorial.Descent.offset_lt
#print axioms Primorial.Descent.offset_value
#print axioms Primorial.Descent.offset_residue
#print axioms Primorial.Descent.cancel_label
#print axioms Primorial.Descent.edge_iff
#print axioms Primorial.Descent.parent_positive
#print axioms Primorial.Descent.parent_bound
#print axioms Primorial.Descent.strict_iff
#print axioms Primorial.Descent.fixed_iff
#print axioms Primorial.Descent.one_fixed
#print axioms Primorial.Descent.descent_test
#print axioms Primorial.Descent.half_test
#print axioms Primorial.Descent.component
#print axioms Primorial.Descent.path_fixed
#print axioms Primorial.Descent.unique_component
#print axioms Primorial.Descent.coverage_iff
#print axioms Primorial.Descent.table_code
#print axioms Primorial.Descent.table_good
#print axioms Primorial.Descent.ordinary_coverage
#print axioms Primorial.Descent.improved_coverage
#print axioms Primorial.Descent.two_trapped
#print axioms Primorial.Descent.two_excluded
#print axioms Primorial.Descent.trap_roots
#print axioms Primorial.Descent.vertical
#print axioms Primorial.Descent.witness
#print axioms Primorial.Descent.sibling
