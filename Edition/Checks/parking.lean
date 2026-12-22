import Std

/-! Strict growth of circular gap support. Work on the integer line.
A wheel W repeats every D. It is refined by suppressing multiples of q.
The user of the lemma supplies the Bézout coefficients for D and q. -/
namespace Primorial.Edition.Parking

def Gap (W : Int → Prop) (a g : Int) : Prop :=
  0 < g ∧ W a ∧ W (a+g) ∧ ∀ x, a < x → x < a+g → ¬ W x

def After (W : Int → Prop) (q x : Int) := W x ∧ ¬ q ∣ x

theorem first (P : Nat → Prop) (n : Nat) (atN : P n) :
    ∃ k, P k ∧ ∀ j, j < k → ¬ P j := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases h : ∃ j, j < n ∧ P j
    · obtain ⟨j, hj, hjp⟩ := h
      exact ih j hj hjp
    · exact ⟨n, atN, fun j hj hp => h ⟨j, hj, hp⟩⟩

/-- An empty string starting at a and of length g, flanked by some hits,
lies in an actual gap of length greater than g. -/
theorem bigger (V : Int → Prop) (a g : Int) (pos : 0 < g)
    (miss : ∀ x, a ≤ x → x < a+g → ¬ V x)
    (left : ∃ n : Nat, V (a-1-n)) (right : ∃ n : Nat, V (a+g+n)) :
    ∃ b h, Gap V b h ∧ g < h := by
  obtain ⟨i, hi⟩ := left
  obtain ⟨j, hj⟩ := right
  obtain ⟨l, hl, hleast⟩ := first (fun t => V (a-1-t)) i hi
  obtain ⟨r, hr, hright⟩ := first (fun t => V (a+g+t)) j hj
  refine ⟨a-1-l, g+1+l+r, ⟨by omega, hl, ?_, ?_⟩, by omega⟩
  · rw [show a-1-l+(g+1+l+r) = a+g+r by omega]
    exact hr
  · intro x hx hy
    by_cases h : x < a
    · have h' := hleast (a-1-x).toNat (by omega)
      rw [show a-1-((a-1-x).toNat : Int) = x by omega] at h'
      exact h'
    by_cases h2 : x < a+g
    · exact miss x (by omega) h2
    have h' := hright (x-(a+g)).toNat (by omega)
    rw [show a+g+((x-(a+g)).toNat : Int) = x by omega] at h'
    exact h'

theorem translated {W : Int → Prop} {a g D : Int}
    (cycle : ∀ x j, W (x+D*j) ↔ W x) (h : Gap W a g) (j : Int) :
    Gap W (a+D*j) g := by
  refine ⟨h.1, (cycle a j).mpr h.2.1, ?_, ?_⟩
  · rw [show a+D*j+g = a+g+D*j by omega]
    exact (cycle (a+g) j).mpr h.2.2.1
  · intro x lo hi hx
    apply h.2.2.2 (x-D*j) (by omega) (by omega)
    apply (cycle (x-D*j) j).mp
    rwa [show x-D*j+D*j=x by omega]

/-- At least two of the q copies have a surviving left endpoint.
At most one of these two loses its right endpoint. A copy with
deleted left endpoint supplies an even longer gap. -/
theorem gapGrowth {W : Int → Prop} {a g D q u v : Int}
    (cycle : ∀ x j, W (x+D*j) ↔ W x)
    (h : Gap W a g) (dpos : 0 < D) (qbig : 3 ≤ q)
    (unitStep : D*u = 1 + q*v) :
    (∃ start, Gap (After W q) start g) ∧
    (∃ start width, Gap (After W q) start width ∧ g < width) := by
  have small : ∀ k : Int, 0 < k → k < q → ¬ q ∣ k := by
    intro k hk hkq div
    have hle := Int.le_of_dvd hk div
    omega
  have nd : ¬ q ∣ D := by
    intro hd
    apply small 1 (by decide) (by omega)
    rw [show (1:Int)=D*u-q*v by omega]
    exact Int.dvd_sub (Int.dvd_mul_of_dvd_left hd) (Int.dvd_mul_right q v)
  have n2 : ¬ q ∣ 2*D := by
    intro hd
    apply small 2 (by decide) qbig
    rw [show (2:Int)=(2*D)*u-q*(2*v) by grind]
    exact Int.dvd_sub (Int.dvd_mul_of_dvd_left hd) (Int.dvd_mul_right q (2*v))
  let x := a+D*(-a*u)
  have kill : q ∣ x := by
    refine ⟨-a*v, ?_⟩
    unfold x
    grind
  have base : Gap W x g := translated cycle h (-a*u)
  have shift : ∀ j : Int, Gap W (x+D*j) g := translated cycle base
  have survives : ∀ y, q ∣ y → ¬ q ∣ y+D := by
    intro y hy hy'
    apply nd
    rw [show D=y+D-y by omega]
    exact Int.dvd_sub hy' hy
  constructor
  · have one : Gap W (x+D) g := by simpa using shift 1
    have two : Gap W (x+2*D) g := by simpa [Int.mul_comm] using shift 2
    by_cases hit : q ∣ x+D+g
    · refine ⟨x+2*D, two.1, ⟨two.2.1, ?_⟩, ⟨two.2.2.1, ?_⟩, ?_⟩
      · intro hd
        apply n2
        rw [show 2*D=x+2*D-x by omega]
        exact Int.dvd_sub hd kill
      · rw [show x+2*D+g=x+D+g+D by omega]
        exact survives _ hit
      · exact fun z l r hz => two.2.2.2 z l r hz.1
    · exact ⟨x+D, one.1, ⟨one.2.1, survives x kill⟩, ⟨one.2.2.1, hit⟩,
             fun z l r hz => one.2.2.2 z l r hz.1⟩
  · apply bigger (After W q) x g base.1
    · intro z l r hz
      by_cases eq : z = x
      · subst z
        exact hz.2 kill
      exact base.2.2.2 z (by omega) r hz.1
    · refine ⟨(D-1).toNat, ?_⟩
      rw [show x-1-((D-1).toNat : Int) = x+D*(-1) by omega]
      refine ⟨(cycle x (-1)).mpr base.2.1, ?_⟩
      intro hd
      apply nd
      rw [show D=x-(x+D*(-1)) by omega]
      exact Int.dvd_sub kill hd
    · by_cases hit : q ∣ x+g
      · refine ⟨D.toNat, ?_⟩
        rw [show x+g+(D.toNat : Int) = x+g+D by omega]
        exact ⟨by simpa using (cycle (x+g) 1).mpr base.2.2.1, survives _ hit⟩
      · exact ⟨0, by simpa [After] using And.intro base.2.2.1 hit⟩

/-- The arithmetic underlying single-axis sliding ledgers. -/
theorem slide (old new entering leaving reference : Int)
    (update : new = old + entering - leaving)
    (left : old = reference) (right : new = reference) :
    entering = leaving := by omega

theorem benchmark (p q : Int) (hp : 0 < p) (hq : p + 2 ≤ q) :
    p*p < q*(q-2) := by
  have h := Int.mul_le_mul_of_nonneg_right hq (Int.le_of_lt hp)
  have h' := Int.mul_le_mul_of_nonneg_left (show p ≤ q-2 by omega) (show 0 ≤ q by omega)
  grind

#print axioms gapGrowth
#print axioms benchmark
end Primorial.Edition.Parking
