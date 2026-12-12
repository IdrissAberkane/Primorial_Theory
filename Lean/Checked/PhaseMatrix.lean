import Std

/-! CH04.PROP006. Directed phase differences on the 27-tick wheel. -/

namespace Primorial.PhaseMatrix

def d (p q : Int) : Int := (q - p) % 27

theorem rotation (p q s : Int) : d (p+s) (q+s) = d p q := by
  unfold d
  omega

theorem cocycle (p q r : Int) : (d p q + d q r) % 27 = d p r := by
  unfold d
  omega

theorem reversal (p q : Int) : d q p = (-d p q) % 27 := by
  unfold d
  omega

theorem coincidence (p q : Int) : d p q = 0 ↔ p % 27 = q % 27 := by
  unfold d
  omega

theorem alignment (p q s : Int) : (p+s) % 27 = q % 27 ↔ s % 27 = d p q := by
  unfold d
  omega

theorem complete {ι : Type} (p q : ι → Int) (a : ι) :
    (∀ i j, d (p i) (p j) = d (q i) (q j)) ↔
      ∃ s : Int, ∀ i, (p i+s) % 27 = q i % 27 := by
  constructor
  · intro h
    refine ⟨q a - p a, ?_⟩
    intro i
    have e := h a i
    unfold d at e
    omega
  · rintro ⟨s, h⟩ i j
    have u := h i
    have v := h j
    unfold d
    omega

end Primorial.PhaseMatrix

#print axioms Primorial.PhaseMatrix.rotation
#print axioms Primorial.PhaseMatrix.cocycle
#print axioms Primorial.PhaseMatrix.reversal
#print axioms Primorial.PhaseMatrix.coincidence
#print axioms Primorial.PhaseMatrix.alignment
#print axioms Primorial.PhaseMatrix.complete
