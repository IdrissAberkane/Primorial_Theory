import Std

/-! CH07. Recording the remainder even on rejected branches gives a total
triangular code. The only clock input is preservation and reflection of
congruences at the current finite precision for every starting state. -/

namespace Primorial.PhaseGrid

structure Row where
  D : Nat
  R : Nat
  M : Int
  d : Int
  launch : Int → Nat → Int

def period (w : Row) : Nat := w.D * w.R

def Iso (P : Nat) (f : Nat → Int) : Prop :=
  ∀ i j, (P : Int) ∣ f i - f j ↔ (P : Int) ∣ (i : Int) - j

def Ready (w : Row) : Prop :=
  0 < w.D ∧ 0 < w.R ∧ (period w).Coprime w.M.natAbs ∧
  ∀ x, Iso (period w) (w.launch x)

def num (w : Row) (x : Int) (t : Nat) := w.M * w.launch x t - w.d

def out (w : Row) (x : Int) (t : Nat) := num w x t / (w.D : Int)

def mark (w : Row) (x : Int) (t : Nat) : Int × Int :=
  (num w x t % (w.D : Int), out w x t % (w.R : Int))

def Target (w : Row) (p : Int × Int) : Prop :=
  0 ≤ p.1 ∧ p.1 < w.D ∧ 0 ≤ p.2 ∧ p.2 < w.R

theorem unit_dvd {P : Nat} {B z : Int} (h : P.Coprime B.natAbs) :
    (P : Int) ∣ B*z ↔ (P : Int) ∣ z := by
  constructor
  · intro hm
    have hu := Int.natAbs_dvd_natAbs.mpr hm
    rw [Int.natAbs_mul, Int.natAbs_natCast] at hu
    apply Int.natAbs_dvd_natAbs.mp
    rw [Int.natAbs_natCast]
    exact h.dvd_of_dvd_mul_left hu
  · rintro ⟨k,hk⟩
    exact ⟨B*k, by grind⟩

theorem numerator_iso {w : Row} (h : Ready w) (x : Int) :
    Iso (period w) (num w x) := by
  intro i j
  rw [show num w x i-num w x j = w.M*(w.launch x i-w.launch x j)
    by unfold num; grind, unit_dvd h.2.2.1, h.2.2.2 x i j]

theorem same {P a b : Int} : a % P = b % P ↔ P ∣ a-b := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, Int.dvd_iff_emod_eq_zero]

theorem cycle {P : Nat} {f : Nat → Int} (hp : 0 < P) (h : Iso P f) (z : Int) :
    ∃ t : Nat, t < P ∧ (P : Int) ∣ f t - z := by
  have hp' := Int.natCast_pos.mpr hp
  let g (i : Fin P) : Fin P := ⟨(f i.val % P).toNat,
    (Int.toNat_lt (Int.emod_nonneg _ (by omega))).mpr (Int.emod_lt_of_pos _ hp')⟩
  let r : Fin P := ⟨(z % P).toNat,
    (Int.toNat_lt (Int.emod_nonneg _ (by omega))).mpr (Int.emod_lt_of_pos _ hp')⟩
  have hv (i : Fin P) : ((g i).val : Int) = f i.val % P :=
    Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))
  have hr : (r.val : Int) = z % P := Int.toNat_of_nonneg (Int.emod_nonneg _ (by omega))
  have he (i : Fin P) : (i.val : Int) % P = i.val :=
    Int.emod_eq_of_lt (by omega) (by omega)
  have hinj : Function.Injective g := by
    intro i j hij
    have h' := congrArg (fun t : Fin P => (t.val : Int)) hij
    rw [hv,hv,same,h,← same,he,he] at h'
    exact Fin.ext (Int.ofNat_inj.mp h')
  have nd : ((List.finRange P).map g).Nodup :=
    List.pairwise_map.mpr ((List.nodup_finRange P).imp (fun ne eq => ne (hinj eq)))
  have mem : r ∈ (List.finRange P).map g := by
    apply Decidable.byContradiction
    intro ha
    have sub : r :: (List.finRange P).map g ⊆ List.finRange P := fun i _ => List.mem_finRange i
    have bad := (List.nodup_cons.mpr (And.intro ha nd)).length_le_of_subset sub
    simp at bad
    omega
  obtain ⟨i,_,hi⟩ := List.mem_map.mp mem
  exact ⟨i.val,i.isLt,same.mp (by rw [← hv,hi,hr])⟩

theorem split_test {D R z r a : Int} (hd : 0 < D)
    (hr : 0 ≤ r) (hr' : r < D) (ha : 0 ≤ a) (ha' : a < R) :
    (z % D = r ∧ z / D % R = a) ↔ D*R ∣ z-(r+D*a) := by
  constructor
  · rintro ⟨e,g⟩
    have ht := Int.emod_add_mul_ediv z D
    have hf := Int.emod_add_mul_ediv (z/D) R
    rw [e] at ht
    rw [g] at hf
    exact ⟨z/D/R, by grind⟩
  · rintro ⟨k,hk⟩
    have eq : z = r + D*(a+R*k) := by grind
    rw [eq,Int.add_mul_emod_self_left,Int.emod_eq_of_lt hr hr',
      Int.add_mul_ediv_left _ _ (by omega),Int.ediv_eq_zero_of_lt hr hr',
      Int.zero_add,Int.add_mul_emod_self_left,Int.emod_eq_of_lt ha ha']
    exact ⟨rfl,rfl⟩

theorem mark_test {w : Row} (h : Ready w) {p : Int × Int}
    (hp : Target w p) (x : Int) (t : Nat) :
    mark w x t = p ↔ (period w : Int) ∣ num w x t - (p.1+w.D*p.2) := by
  rw [Prod.ext_iff, period, Int.natCast_mul]
  exact split_test (Int.natCast_pos.mpr h.1) hp.1 hp.2.1 hp.2.2.1 hp.2.2.2

theorem mark_range {w : Row} (h : Ready w) (x : Int) (t : Nat) :
    Target w (mark w x t) := by
  have hd := Int.natCast_pos.mpr h.1
  have hr := Int.natCast_pos.mpr h.2.1
  exact ⟨Int.emod_nonneg _ (by omega),Int.emod_lt_of_pos _ hd,
    Int.emod_nonneg _ (by omega),Int.emod_lt_of_pos _ hr⟩

theorem minimal_period {w : Row} (h : Ready w) (x : Int) (i j : Nat) :
    mark w x i = mark w x j ↔ (period w : Int) ∣ (i : Int) - j := by
  have hm := mark_test h (mark_range h x j) x
  have ht := (hm j).mp rfl
  rw [hm,← numerator_iso h x i j,← same,← same.mpr ht,same]

theorem launch_unique {w : Row} (h : Ready w) (x : Int)
    {p : Int × Int} (hp : Target w p) :
    ∃ t, t < period w ∧ mark w x t = p ∧
      ∀ j, j < period w → mark w x j = p → j = t := by
  obtain ⟨t,ht,ht'⟩ := cycle (Nat.mul_pos h.1 h.2.1) (numerator_iso h x) (p.1+w.D*p.2)
  change t < period w at ht
  have he := (mark_test h hp x t).mpr ht'
  refine ⟨t,ht,he,?_⟩
  intro j hj hj'
  have hv := (minimal_period h x j t).mp (hj'.trans he.symm)
  have hz := same.mpr hv
  rw [Int.emod_eq_of_lt (Int.natCast_nonneg j) (Int.ofNat_lt.mpr hj),
    Int.emod_eq_of_lt (Int.natCast_nonneg t) (Int.ofNat_lt.mpr ht)] at hz
  omega

/-- Waits are offsets from the chosen first allowed wait, included in launch. -/
def InGrid : List Row → List Nat → Prop
  | [], [] => True
  | w :: ws, t :: ts => t < period w ∧ InGrid ws ts
  | _, _ => False

def Marks : List Row → List (Int × Int) → Prop
  | [], [] => True
  | w :: ws, p :: ps => Target w p ∧ Marks ws ps
  | _, _ => False

def record : List Row → Int → List Nat → List (Int × Int)
  | w :: ws, x, t :: ts => mark w x t :: record ws (out w x t) ts
  | _, _, _ => []

theorem valid (ws : List Row) (h : ∀ w ∈ ws, Ready w) (x : Int)
    (ts : List Nat) (hg : InGrid ws ts) :
    Marks ws (record ws x ts) := by
  induction ws generalizing x ts with
  | nil => cases ts <;> simp [record,Marks]
  | cons w ws ih =>
    cases ts with
    | nil => cases hg
    | cons t ts =>
      exact ⟨mark_range (h w (by simp)) x t,
        ih (fun v hv => h v (by simp [hv])) _ ts hg.2⟩

/-- Prescribing all remainder and residual digits determines every wait. -/
theorem triangular (ws : List Row) (h : ∀ w ∈ ws, Ready w) (x : Int)
    (ps : List (Int × Int)) (hs : Marks ws ps) :
    ∃ ts, InGrid ws ts ∧ record ws x ts = ps ∧
      ∀ us, InGrid ws us → record ws x us = ps → us = ts := by
  induction ws generalizing x ps with
  | nil =>
    cases ps with
    | cons => cases hs
    | nil =>
      refine ⟨[],trivial,rfl,?_⟩
      intro us hg _
      cases us with
      | nil => rfl
      | cons => cases hg
  | cons w ws ih =>
    cases ps with
    | nil => cases hs
    | cons p ps =>
      obtain ⟨t,ht,he,hu⟩ := launch_unique (h w (by simp)) x hs.1
      obtain ⟨ts,hg,hr,hv⟩ := ih (fun v hv => h v (by simp [hv])) (out w x t) ps hs.2
      refine ⟨t :: ts,⟨ht,hg⟩,by rw [record,he,hr],?_⟩
      intro us hg' he'
      cases us with
      | nil => cases hg'
      | cons u us =>
        rw [record,List.cons.injEq] at he'
        have hh := hu u hg'.1 he'.1
        subst u
        exact congrArg (List.cons t) (hv us hg'.2 he'.2)

def legal : List Row → Int → List Nat → Prop
  | [], _, [] => True
  | w :: ws, x, t :: ts => (w.D : Int) ∣ num w x t ∧ legal ws (out w x t) ts
  | _, _, _ => False

theorem zero_remainders (ws : List Row) (x : Int) (ts : List Nat) (hg : InGrid ws ts) :
    legal ws x ts ↔ ∀ p ∈ record ws x ts, p.1 = 0 := by
  induction ws generalizing x ts with
  | nil =>
    cases ts with
    | nil => simp [legal,record]
    | cons => cases hg
  | cons w ws ih =>
    cases ts with
    | nil => cases hg
    | cons t ts =>
      rw [legal,record,List.forall_mem_cons,ih _ _ hg.2,Int.dvd_iff_emod_eq_zero]
      rfl

/-- Cartesian product listing, for arbitrary per-coordinate restrictions. -/
def boxes : List (List Nat) → List (List Nat)
  | [] => [[]]
  | a :: as => a.flatMap fun i => (boxes as).map (List.cons i)

theorem volume (as : List (List Nat)) :
    (boxes as).length = (as.map List.length).prod := by
  induction as with
  | nil => rfl
  | cons a as ih =>
    rw [boxes,List.length_flatMap,List.map_cons,List.prod_cons]
    induction a with
    | nil => simp
    | cons i a ha =>
      rw [List.map_cons,List.sum_cons,List.length_map,ih,ha,List.length_cons,Nat.succ_mul,Nat.add_comm]

theorem disjoint (as : List (List Nat)) (h : ∀ a ∈ as, a.Nodup) :
    (boxes as).Nodup := by
  induction as with
  | nil => simp [boxes]
  | cons a as ih =>
    rw [boxes]
    refine List.pairwise_flatMap.mpr ⟨?_,?_⟩
    · intro i _
      exact List.pairwise_map.mpr ((ih (fun b hb => h b (by simp [hb]))).imp
        (fun ne eq => ne (List.cons.inj eq).2))
    · apply (h a (by simp)).imp
      intro i j ne x hx y hy
      obtain ⟨k,_,rfl⟩ := List.mem_map.mp hx
      obtain ⟨l,_,rfl⟩ := List.mem_map.mp hy
      exact fun he => ne (List.cons.inj he).1

def keys (ws : List Row) := boxes (ws.map fun w => List.range w.R)

theorem legal_keys (ws : List Row) :
    (keys ws).Nodup ∧ (keys ws).length = (ws.map Row.R).prod := by
  constructor
  · apply disjoint
    intro a ha
    obtain ⟨w,_,rfl⟩ := List.mem_map.mp ha
    exact List.nodup_range
  · simp [keys,volume,List.map_map,Function.comp_def]

def wanted (ks : List Nat) : List (Int × Int) := ks.map fun (i : Nat) => (0,Int.ofNat i)

theorem key_valid (ws : List Row) (h : ∀ w ∈ ws, Ready w)
    (ks : List Nat) (hk : ks ∈ keys ws) : Marks ws (wanted ks) := by
  induction ws generalizing ks with
  | nil =>
    simp [keys,boxes] at hk
    subst ks
    trivial
  | cons w ws ih =>
    rw [keys,List.map_cons,boxes] at hk
    obtain ⟨i,hi,hk⟩ := List.mem_flatMap.mp hk
    obtain ⟨ls,hl,rfl⟩ := List.mem_map.mp hk
    exact ⟨⟨Int.le_refl 0,Int.natCast_pos.mpr (h w (by simp)).1,Int.natCast_nonneg _,
      Int.ofNat_lt.mpr (List.mem_range.mp hi)⟩,ih (fun v hv => h v (by simp [hv])) ls hl⟩

theorem legal_preimage (ws : List Row) (h : ∀ w ∈ ws, Ready w) (x : Int)
    (ks : List Nat) (hk : ks ∈ keys ws) :
    ∃ ts, InGrid ws ts ∧ legal ws x ts ∧ record ws x ts = wanted ks ∧
      ∀ us, InGrid ws us → record ws x us = wanted ks → us = ts := by
  obtain ⟨ts,hg,he,hu⟩ := triangular ws h x _ (key_valid ws h ks hk)
  refine ⟨ts,hg,?_,he,hu⟩
  rw [zero_remainders ws x ts hg,he]
  intro p hp
  obtain ⟨i,_,rfl⟩ := List.mem_map.mp hp
  rfl

theorem key_complete (ws : List Row) (h : ∀ w ∈ ws, Ready w) (x : Int)
    (ts : List Nat) (hg : InGrid ws ts) (hl : legal ws x ts) :
    ∃ ks ∈ keys ws, record ws x ts = wanted ks := by
  induction ws generalizing x ts with
  | nil =>
    cases ts with
    | nil => exact ⟨[],by simp [keys,boxes],rfl⟩
    | cons => cases hg
  | cons w ws ih =>
    cases ts with
    | nil => cases hg
    | cons t ts =>
      obtain ⟨ks,hk,he⟩ := ih (fun v hv => h v (by simp [hv])) (out w x t) ts hg.2 hl.2
      have hh := mark_range (h w (by simp)) x t
      let i := (mark w x t).2.toNat
      have hi : i < w.R := (Int.toNat_lt hh.2.2.1).mpr hh.2.2.2
      have hz : mark w x t = (0,(i:Int)) :=
        Prod.ext (Int.dvd_iff_emod_eq_zero.mp hl.1) (Int.toNat_of_nonneg hh.2.2.1).symm
      refine ⟨i :: ks,?_,?_⟩
      · rw [keys,List.map_cons,boxes]
        exact List.mem_flatMap.mpr ⟨i,List.mem_range.mpr hi,List.mem_map.mpr ⟨ks,hk,rfl⟩⟩
      · rw [record,hz,he]
        rfl

theorem key_injective (ks ls : List Nat) (h : wanted ks = wanted ls) : ks = ls := by
  have recover (a : List Nat) : (wanted a).map (fun p => p.2.toNat) = a := by
    induction a with
    | nil => rfl
    | cons b a ih =>
      change b :: (wanted a).map (fun p => p.2.toNat) = _
      rw [ih]
  exact (recover ks).symm.trans ((congrArg _ h).trans (recover ls))

theorem final_count (ws : List Row) (z : Nat) :
    (boxes ((ws.map fun w => List.range w.R) ++ [[z]])).length =
      (ws.map Row.R).prod := by
  simp [volume,List.map_append,List.map_map,Function.comp_def,List.prod_append]

/-- Collapse all later, fixed waits and letters into one affine suffix.
For any chosen terminal phase the successful waits form exactly one class. -/
theorem fibre {w : Row} (h : Ready w) (x : Int) (z : Nat) (hz : z < w.R) :
    ∃ t, t < period w ∧ ∀ j,
      ((w.D : Int) ∣ num w x j ∧ out w x j % w.R = z) ↔
      (period w : Int) ∣ (j : Int) - t := by
  have hp : Target w (0,z) :=
    ⟨Int.le_refl 0,Int.natCast_pos.mpr h.1,Int.natCast_nonneg _,Int.ofNat_lt.mpr hz⟩
  obtain ⟨t,ht,he,_⟩ := launch_unique h x hp
  refine ⟨t,ht,?_⟩
  intro j
  rw [← minimal_period h x j t,he,Prod.ext_iff,Int.dvd_iff_emod_eq_zero]
  rfl

/-- At one fixed time, congruent inputs have congruent launches.
The suffix expects the precision left by the preceding division. -/
def Linked : List Row → Nat → Prop
  | [], _ => True
  | w :: ws, p => period w = p ∧ Ready w ∧
    (∀ x y : Int, ∀ i, (p : Int) ∣ x-y → (p : Int) ∣ w.launch x i-w.launch y i) ∧
    Linked ws w.R

def Shifted : List Row → List Nat → List Nat → Prop
  | [], [], [] => True
  | w :: ws, i :: is, j :: js =>
    (period w : Int) ∣ (i : Int)-j ∧ Shifted ws is js
  | _, _, _ => False

theorem simultaneous (ws : List Row) (P : Nat) (hc : Linked ws P)
    (x y : Int) (hx : (P : Int) ∣ x-y)
    (ts us : List Nat) (hm : Shifted ws ts us) :
    record ws x ts = record ws y us := by
  induction ws generalizing P x y ts us with
  | nil => cases ts <;> cases us <;> rfl
  | cons w ws ih =>
    obtain ⟨rfl,hr,hf,hs⟩ := hc
    cases ts with
    | nil => cases us <;> cases hm
    | cons i ts =>
      cases us with
      | nil => cases hm
      | cons j us =>
        have h₁ := (hr.2.2.2 x i j).mpr hm.1
        have h₂ := hf x y j hx
        have h₃ := Int.dvd_add h₁ h₂
        rw [show w.launch x i - w.launch x j + (w.launch x j - w.launch y j)
              = w.launch x i - w.launch y j by omega] at h₃
        have h₄ : (period w : Int) ∣ num w x i-num w y j := by
          rw [show num w x i - num w y j = w.M*(w.launch x i-w.launch y j)
                by unfold num; grind,unit_dvd hr.2.2.1]
          exact h₃
        have h₅ : mark w x i = mark w y j := by
          have mt := mark_test hr (mark_range hr y j)
          rw [mt,← same,same.mpr h₄,same]
          exact (mt y j).mp rfl
        have h₆ := same.mp (show out w x i % w.R = out w y j % w.R from congrArg Prod.snd h₅)
        rw [record,record,h₅,ih _ hs _ _ h₆ _ _ hm.2]

theorem acv_card :
    (boxes [List.range 9,List.range 3]).length = 27 ∧
    (boxes [List.range 9,[2]]).length = 9 := by
  rw [volume,volume]
  decide

theorem mixed_card :
    (boxes [List.range 75,List.range 15]).length = 1125 ∧
    (boxes [List.range 75,[0]]).length = 75 := by
  rw [volume,volume]
  decide

end Primorial.PhaseGrid

#print axioms Primorial.PhaseGrid.unit_dvd
#print axioms Primorial.PhaseGrid.numerator_iso
#print axioms Primorial.PhaseGrid.same
#print axioms Primorial.PhaseGrid.cycle
#print axioms Primorial.PhaseGrid.split_test
#print axioms Primorial.PhaseGrid.mark_test
#print axioms Primorial.PhaseGrid.mark_range
#print axioms Primorial.PhaseGrid.minimal_period
#print axioms Primorial.PhaseGrid.launch_unique
#print axioms Primorial.PhaseGrid.valid
#print axioms Primorial.PhaseGrid.triangular
#print axioms Primorial.PhaseGrid.zero_remainders
#print axioms Primorial.PhaseGrid.volume
#print axioms Primorial.PhaseGrid.disjoint
#print axioms Primorial.PhaseGrid.legal_keys
#print axioms Primorial.PhaseGrid.key_valid
#print axioms Primorial.PhaseGrid.legal_preimage
#print axioms Primorial.PhaseGrid.key_complete
#print axioms Primorial.PhaseGrid.key_injective
#print axioms Primorial.PhaseGrid.final_count
#print axioms Primorial.PhaseGrid.fibre
#print axioms Primorial.PhaseGrid.simultaneous
#print axioms Primorial.PhaseGrid.acv_card
#print axioms Primorial.PhaseGrid.mixed_card
