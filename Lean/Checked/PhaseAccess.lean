import Std

/-! CH09 (49)–(51). The last letter must be horizontal. -/
namespace Primorial.PhaseAccess

variable {α : Type}

inductive Birth (V : α → α) (X : α → Option α) : α → Nat → Nat → α → Prop
 | last {u z} : X u = some z → Birth V X u 1 0 z
 | vert {u z k v} : Birth V X (V u) k v z → Birth V X u k (v+1) z
 | horiz {u w z k v} : X u = some w → Birth V X w k v z → Birth V X u (k+1) v z

variable {V : α → α} {X : α → Option α} {u z : α} {k v : Nat}

theorem positive (h : Birth V X u k v z) : 0 < k := by
  induction h <;> omega

theorem zero_X : ¬ Birth V X u 0 v z := fun h => (Nat.lt_irrefl 0) (positive h)

theorem split (u z : α) (V : α → α) (X : α → Option α) (k v : Nat) :
    Birth V X u k v z ↔
    (v > 0 ∧ Birth V X (V u) k (v-1) z) ∨
    (k = 1 ∧ v = 0 ∧ X u = some z) ∨
    (k > 0 ∧ ∃ w, X u = some w ∧ Birth V X w (k-1) v z) := by
  constructor
  · intro h
    cases h with
    | last hz => exact .inr (.inl ⟨rfl,rfl,hz⟩)
    | vert h' => exact .inl ⟨by omega,h'⟩
    | horiz hw h' => exact .inr (.inr ⟨by omega,_,hw,h'⟩)
  · rintro (⟨hv,h⟩|⟨rfl,rfl,h⟩|⟨hk,w,e,h⟩)
    · have h' := Birth.vert (u:=u) h
      rwa [Nat.sub_add_cancel hv] at h'
    · exact Birth.last h
    · have h' := Birth.horiz e h
      rwa [Nat.sub_add_cancel hk] at h'

def Covers (V : α → α) (X : α → Option α) (cell : α → Nat)
    (q k v : Nat) : Prop :=
  ∀ u b, b < q → ∃ z, Birth V X u k v z ∧ cell z = b

theorem extra (cell : α → Nat) (q : Nat) (h : Covers V X cell q k v) :
    Covers V X cell q k (v+1) := by
  intro u b hb
  obtain ⟨z,hw,he⟩ := h (V u) b hb
  exact ⟨z,Birth.vert hw,he⟩

theorem more (cell : α → Nat) (q : Nat) (h : Covers V X cell q k v) (d : Nat) :
    Covers V X cell q k (v+d) := by
  induction d with
  | zero => exact h
  | succ d ih => exact extra cell q ih

theorem sharp (cell : α → Nat) (q n : Nat)
    (h : ¬ Covers V X cell q k n) (hv : v ≤ n) : ¬ Covers V X cell q k v := by
  intro he
  have hh := more cell q he (n-v)
  exact h (by rwa [Nat.add_sub_of_le hv] at hh)

theorem divA (a m h : Nat) :
    2*(a+3*m*h)/3 = 2*a/3 + 2*m*h := by
  have e : 2*(a+3*m*h) = 2*a+3*(2*m*h) := by
    simp only [Nat.mul_add, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm]
  rw [e, Nat.add_mul_div_left _ _ (by decide : 0 < 3)]

theorem count (n : Nat) : (27^n) * 27 = 27^(n+1) := (Nat.pow_succ _ _).symm

theorem complete_count :
    29^21 * 6740 > 743794286 * (10^21 * 46512) ∧
    29^21 * 6740 ≤ 743794287 * (10^21 * 46512) := by decide

end Primorial.PhaseAccess

#print axioms Primorial.PhaseAccess.positive
#print axioms Primorial.PhaseAccess.zero_X
#print axioms Primorial.PhaseAccess.split
#print axioms Primorial.PhaseAccess.extra
#print axioms Primorial.PhaseAccess.more
#print axioms Primorial.PhaseAccess.sharp
#print axioms Primorial.PhaseAccess.divA
#print axioms Primorial.PhaseAccess.count
#print axioms Primorial.PhaseAccess.complete_count
