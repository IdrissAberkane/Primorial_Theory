import Std

/-! CH06. Common legal suffixes of packets and exchange cubes.
All entries and displacements are integers. The graph encodes divisibility
only. Numerical restrictions on the input domain are separate. -/

namespace Primorial.Inherited

structure Step where
  B : Int
  D : Int
  c : Int

def Graph (w : Step) (x y : Int) : Prop := w.D*y = w.B*x - w.c

def cat (w z : Step) : Step :=
  ⟨z.B*w.B, w.D*z.D, z.B*w.c + w.D*z.c⟩

def whole : List Step → Step
  | [] => ⟨1,1,0⟩
  | w :: ws => cat w (whole ws)

def Runs : List Step → Int → Int → Prop
  | [], x, y => x = y
  | w :: ws, x, y => ∃ a : Int, Graph w x a ∧ Runs ws a y

/-- Each letter denominator is coprime to the multiplier of the following suffix. -/
def Compatible : List Step → Prop
  | [] => True
  | w :: ws => w.D ≠ 0 ∧ w.D.natAbs.Coprime (whole ws).B.natAbs ∧ Compatible ws

theorem unit_dvd {M B a : Int} (hu : M.natAbs.Coprime B.natAbs) :
    M ∣ B*a ↔ M ∣ a := by
  constructor
  · intro h
    have hh := Int.natAbs_dvd_natAbs.mpr h
    rw [Int.natAbs_mul] at hh
    exact Int.natAbs_dvd_natAbs.mp (hu.dvd_of_dvd_mul_left hh)
  · rintro ⟨t, ht⟩
    exact ⟨B*t, by grind⟩

theorem exists_out (w : Step) (x : Int) :
    (∃ y, Graph w x y) ↔ w.D ∣ w.B*x-w.c := by
  unfold Graph
  exact ⟨fun ⟨y,h⟩ => ⟨y,h.symm⟩, fun ⟨y,h⟩ => ⟨y,h.symm⟩⟩

theorem unique_out {w : Step} {x y z : Int} (hn : w.D ≠ 0)
    (hy : Graph w x y) (hz : Graph w x z) : y = z :=
  Int.eq_of_mul_eq_mul_left hn (hy.trans hz.symm)

theorem composition {w z : Step} {x a y : Int}
    (hw : Graph w x a) (hz : Graph z a y) : Graph (cat w z) x y := by
  change w.D*z.D*y = z.B*w.B*x - (z.B*w.c + w.D*z.c)
  unfold Graph at hw hz
  grind

theorem split {w z : Step} {x y : Int} (hn : w.D ≠ 0)
    (hu : w.D.natAbs.Coprime z.B.natAbs) (h : Graph (cat w z) x y) :
    ∃ a, Graph w x a ∧ Graph z a y := by
  change w.D*z.D*y = z.B*w.B*x - (z.B*w.c + w.D*z.c) at h
  have hd : w.D ∣ z.B * (w.B*x - w.c) := ⟨z.D*y + z.c, by grind⟩
  obtain ⟨a, ha⟩ := (exists_out w x).mpr ((unit_dvd hu).mp hd)
  refine ⟨a, ha, ?_⟩
  unfold Graph at *
  apply Int.eq_of_mul_eq_mul_left hn
  grind

/-- Testing the cleared equation suffices for every intermediate division. -/
theorem terminal (ws : List Step) (hc : Compatible ws) (x y : Int) :
    Runs ws x y ↔ Graph (whole ws) x y := by
  induction ws generalizing x with
  | nil => simp [Runs, whole, Graph, eq_comm]
  | cons w ws ih =>
    obtain ⟨hn, hu, ht⟩ := hc
    rw [Runs, whole]
    constructor
    · rintro ⟨a,ha,hy⟩
      exact composition ha ((ih ht a).mp hy)
    · intro hy
      obtain ⟨a,ha,hz⟩ := split hn hu hy
      exact ⟨a,ha,(ih ht a).mpr hz⟩

theorem difference {w : Step} {a b x y : Int}
    (ha : Graph w a x) (hb : Graph w b y) :
    w.D*(x-y) = w.B*(a-b) := by
  unfold Graph at *
  grind

theorem legal_fibre {w : Step} {a x : Int} (ha : Graph w a x)
    (hu : w.D.natAbs.Coprime w.B.natAbs) (b : Int) :
    (∃ y, Graph w b y) ↔ w.D ∣ b-a := by
  constructor
  · rintro ⟨y,hy⟩
    exact (unit_dvd hu).mp ⟨y-x,(difference hy ha).symm⟩
  · rintro ⟨t,ht⟩
    refine ⟨x+w.B*t,?_⟩
    unfold Graph at *
    grind

/-- Q may share prime factors with the consumed precision D. -/
theorem lift {w : Step} {a b x y Q : Int}
    (hn : w.D ≠ 0) (hu : (w.D*Q).natAbs.Coprime w.B.natAbs)
    (ha : Graph w a x) (hb : Graph w b y) :
    Q ∣ x-y ↔ w.D*Q ∣ a-b := by
  rw [← Int.mul_dvd_mul_iff_left hn, difference ha hb, unit_dvd hu]

theorem exact_layer {w : Step} {a b x y Q p : Int} (hn : w.D ≠ 0)
    (hu : (w.D*Q).natAbs.Coprime w.B.natAbs)
    (hu' : (w.D*(Q*p)).natAbs.Coprime w.B.natAbs)
    (ha : Graph w a x) (hb : Graph w b y) :
    (Q ∣ x-y ∧ ¬ Q*p ∣ x-y) ↔ (w.D*Q ∣ a-b ∧ ¬ w.D*(Q*p) ∣ a-b) := by
  rw [lift hn hu ha hb, lift hn hu' ha hb]

/-- At one finite precision, test only the two indices involved. -/
theorem inherited {w : Step} {a b x y i j Q : Int}
    (hn : w.D ≠ 0) (hu : (w.D*Q).natAbs.Coprime w.B.natAbs)
    (ha : Graph w a x) (hb : Graph w b y)
    (his : w.D*Q ∣ a-b ↔ w.D*Q ∣ w.D*(i-j)) :
    Q ∣ x-y ↔ Q ∣ i-j := by
  rw [lift hn hu ha hb, his, Int.mul_dvd_mul_iff_left hn]

def Iso (M : Int) (f : Int → Int) : Prop :=
  ∀ i j, M ∣ f i - f j ↔ M ∣ i-j

def child (w : Step) (f : Int → Int) (i₀ i : Int) : Int :=
  (w.B * f (i₀+w.D*i) - w.c) / w.D

theorem selected {w : Step} {f : Int → Int} {i₀ z : Int}
    (hu : w.D.natAbs.Coprime w.B.natAbs) (h : Iso w.D f)
    (h₀ : Graph w (f i₀) z) (j : Int) :
    (∃ y, Graph w (f j) y) ↔ w.D ∣ j-i₀ :=
  (legal_fibre h₀ hu _).trans (h _ _)

theorem child_graph {w : Step} {f : Int → Int} {i₀ z : Int}
    (hu : w.D.natAbs.Coprime w.B.natAbs) (h : Iso w.D f)
    (h₀ : Graph w (f i₀) z) (i : Int) :
    Graph w (f (i₀+w.D*i)) (child w f i₀ i) := by
  have hs := (selected hu h h₀ (i₀+w.D*i)).mpr ⟨i, by omega⟩
  exact Int.mul_ediv_cancel' ((exists_out _ _).mp hs)

theorem inherited_packet {w : Step} {f : Int → Int} {i₀ z Q : Int}
    (hn : w.D ≠ 0) (hu : (w.D*Q).natAbs.Coprime w.B.natAbs)
    (h : Iso w.D f) (hr : Iso (w.D*Q) f) (h₀ : Graph w (f i₀) z) :
    Iso Q (child w f i₀) := by
  rw [Int.natAbs_mul, Nat.coprime_mul_iff_left] at hu
  have hs := child_graph hu.1 h h₀
  intro i j
  apply inherited hn (by rwa [Int.natAbs_mul, Nat.coprime_mul_iff_left]) (hs i) (hs j)
  rw [hr]
  rw [show i₀+w.D*i-(i₀+w.D*j) = w.D*(i-j) by grind]

/-- Include or skip each displacement, retaining signed increments. -/
def Subsum : List Int → Int → Prop
  | [], a => a = 0
  | d :: ds, a => Subsum ds a ∨ Subsum ds (a-d)

theorem empty_choice (ds : List Int) : Subsum ds 0 := by
  induction ds with
  | nil => rfl
  | cons d ds ih => exact Or.inl ih

theorem singleton_choice {ds : List Int} {d : Int} (hd : d ∈ ds) :
    Subsum ds d := by
  induction ds with
  | nil => simp at hd
  | cons a ds ih =>
    rcases List.mem_cons.mp hd with h|h
    · apply Or.inr
      rw [h,Int.sub_self]
      exact empty_choice ds
    · exact Or.inl (ih h)

theorem all_multiple {D a : Int} (ds : List Int) (hm : ∀ d ∈ ds, D ∣ d)
    (hs : Subsum ds a) : D ∣ a := by
  induction ds generalizing a with
  | nil => rw [show a = 0 from hs]; exact Int.dvd_zero _
  | cons d ds ih =>
    have ht := fun e (he : e ∈ ds) => hm e (List.mem_cons_of_mem _ he)
    rcases hs with h|h
    · exact ih ht h
    · have ha := Int.dvd_add (ih ht h) (hm d (List.mem_cons_self ..))
      rwa [Int.sub_add_cancel] at ha

theorem switch_test {w : Step} {x y : Int} (h : Graph w x y)
    (hu : w.D.natAbs.Coprime w.B.natAbs) (ds : List Int) :
    (∀ a, Subsum ds a → ∃ z, Graph w (x+a) z) ↔ ∀ d ∈ ds, w.D ∣ d := by
  have he (a : Int) : (∃ z, Graph w (x+a) z) ↔ w.D ∣ a := by
    rw [legal_fibre h hu, show x+a-x = a by omega]
  exact ⟨fun hf d hd => (he d).mp (hf d (singleton_choice hd)),
    fun hm a ha => (he a).mpr (all_multiple ds hm ha)⟩

theorem transport {w : Step} {x y a : Int} (h : Graph w x y) (hd : w.D ∣ a) :
    Graph w (x+a) (y+w.B*(a/w.D)) := by
  have hh := Int.mul_ediv_cancel' hd
  unfold Graph at *
  grind

theorem add_increments {D B a b : Int} (hn : D ≠ 0) (ha : D ∣ a) (hb : D ∣ b) :
    B*((a+b)/D) = B*(a/D) + B*(b/D) := by
  have hh := Int.mul_ediv_cancel' (Int.dvd_add ha hb)
  have h₁ := Int.mul_ediv_cancel' ha
  have h₂ := Int.mul_ediv_cancel' hb
  apply Int.eq_of_mul_eq_mul_left hn
  grind

theorem same_residue {M a b : Int} :
    a % M = b % M ↔ M ∣ a-b := by
  rw [Int.emod_eq_emod_iff_emod_sub_eq_zero, Int.dvd_iff_emod_eq_zero]

/-- Every block of Q consecutive quotient indices contains one of each residue. -/
theorem full_cycle (Q : Nat) (hq : 0 < Q) (f : Int → Int) (hi : Iso (↑Q) f)
    (j : Int) (r : Fin Q) :
    ∃ i : Fin Q, f (j+i.val) % Q = r.val ∧
      ∀ k : Fin Q, f (j+k.val) % Q = r.val → k = i := by
  have hp := Int.natCast_pos.mpr hq
  have hn (i : Fin Q) := Int.emod_nonneg (f (j+i.val)) (Int.ne_of_gt hp)
  let g (i : Fin Q) : Fin Q := ⟨(f (j+i.val) % Q).toNat,
    (Int.toNat_lt (hn i)).mpr (Int.emod_lt_of_pos _ hp)⟩
  have hv (i : Fin Q) : ((g i).val : Int) = f (j+i.val) % Q :=
    Int.toNat_of_nonneg (hn i)
  have he (i : Fin Q) : (i.val : Int) % Q = i.val :=
    Int.emod_eq_of_lt (Int.natCast_nonneg _) (Int.ofNat_lt.mpr i.isLt)
  have inj : Function.Injective g := by
    intro a b h
    have hr := congrArg (fun t : Fin Q => (t.val : Int)) h
    rw [hv,hv,same_residue,hi,show j+a.val-(j+b.val) = (a.val : Int)-b.val by omega,
      ← same_residue,he,he] at hr
    exact Fin.ext (Int.ofNat_inj.mp hr)
  have nd : ((List.finRange Q).map g).Nodup :=
    List.pairwise_map.mpr ((List.nodup_finRange Q).imp (fun h h' => h (inj h')))
  have hr : r ∈ (List.finRange Q).map g := by
    apply Decidable.byContradiction
    intro h
    have ht := List.nodup_cons.mpr (And.intro h nd)
    have sub : r :: (List.finRange Q).map g ⊆ List.finRange Q :=
      fun z _ => List.mem_finRange z
    have hl := ht.length_le_of_subset sub
    simp at hl
    omega
  obtain ⟨i,_,h⟩ := List.mem_map.mp hr
  refine ⟨i, by rw [← hv,h],?_⟩
  intro k hk
  apply inj
  rw [h]
  exact Fin.ext (Int.ofNat_inj.mp ((hv k).trans hk))

/-- The order matters: chronological division by three, then by five. -/
def mixed : List Step := [⟨2,3,1⟩,⟨4,5,1⟩]

theorem mixed_legal (x y : Int) :
    Runs mixed x y ↔ 15*y = 8*x - 7 := by
  have hc : Compatible mixed := by
    simp only [mixed, Compatible, whole, cat]
    decide
  rw [terminal mixed hc]
  change 15*y = 8*x-7 ↔ _
  rfl

theorem mixed_row (j : Int) : Runs mixed (14+15*j) (7+8*j) := by
  rw [mixed_legal]
  omega

def A : Step := ⟨2,3,1⟩
def C : Step := ⟨4,3,1⟩
def V : Step := ⟨4,1,-1⟩

def exchange (t u : Nat) : List Step :=
  List.replicate t V ++ [A] ++ List.replicate u V

/-- The two launch schedules have the same total length but disagree on C. -/
theorem blocked :
    Runs (exchange 0 4) 5 853 ∧ Runs (exchange 3 1) 5 909 ∧
    Graph C 853 1137 ∧ ¬ ∃ y, Graph C 909 y := by
  have h₀ : Compatible (exchange 0 4) := by
    simp only [exchange, List.replicate_succ, List.replicate_zero, List.nil_append,
      List.cons_append, Compatible, whole, cat, A, V]
    decide
  have h₁ : Compatible (exchange 3 1) := by
    simp only [exchange, List.replicate_succ, List.replicate_zero, List.nil_append,
      List.cons_append, Compatible, whole, cat, A, V]
    decide
  rw [terminal _ h₀, terminal _ h₁, exists_out]
  unfold Graph
  decide

/-- Moving nine steps leaves a common C and a primitive final difference. -/
theorem recovered :
    Runs (exchange 0 10) 5 3495253 ∧ Runs (exchange 9 1) 5 3728269 ∧
    Graph C 3495253 4660337 ∧ Graph C 3728269 4971025 ∧
    (4971025 - 4660337 : Int) % 3 = 2 := by
  have h₀ : Compatible (exchange 0 10) := by
    simp only [exchange, List.replicate_succ, List.replicate_zero, List.nil_append,
      List.cons_append, Compatible, whole, cat, A, V]
    decide
  have h₁ : Compatible (exchange 9 1) := by
    simp only [exchange, List.replicate_succ, List.replicate_zero, List.nil_append,
      List.cons_append, Compatible, whole, cat, A, V]
    decide
  rw [terminal _ h₀, terminal _ h₁]
  unfold Graph
  decide

end Primorial.Inherited

#print axioms Primorial.Inherited.unit_dvd
#print axioms Primorial.Inherited.exists_out
#print axioms Primorial.Inherited.unique_out
#print axioms Primorial.Inherited.composition
#print axioms Primorial.Inherited.split
#print axioms Primorial.Inherited.terminal
#print axioms Primorial.Inherited.difference
#print axioms Primorial.Inherited.legal_fibre
#print axioms Primorial.Inherited.lift
#print axioms Primorial.Inherited.exact_layer
#print axioms Primorial.Inherited.inherited
#print axioms Primorial.Inherited.selected
#print axioms Primorial.Inherited.child_graph
#print axioms Primorial.Inherited.inherited_packet
#print axioms Primorial.Inherited.empty_choice
#print axioms Primorial.Inherited.singleton_choice
#print axioms Primorial.Inherited.all_multiple
#print axioms Primorial.Inherited.switch_test
#print axioms Primorial.Inherited.transport
#print axioms Primorial.Inherited.add_increments
#print axioms Primorial.Inherited.same_residue
#print axioms Primorial.Inherited.full_cycle
#print axioms Primorial.Inherited.mixed_legal
#print axioms Primorial.Inherited.mixed_row
#print axioms Primorial.Inherited.blocked
#print axioms Primorial.Inherited.recovered
