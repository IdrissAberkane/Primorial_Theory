import Std

/-! Legal moves, mirror phases, target cylinders and rail weights. -/
namespace Primorial.PhysicalMirrors

theorem physicalIdentities (y u : Nat) (hy : y%3 = 2) (hu : u%3 = 1) :
    let A := fun x : Nat => (2*x-1)/3
    let C := fun x : Nat => (4*x-1)/3
    let S := fun x : Nat => 2*x+1
    let G := fun x : Nat => 2*x-1
    let V := fun x : Nat => 4*x+1
    S y % 3 = 2 ∧ G u % 3 = 1 ∧ V u % 3 = 2 ∧
    A (S y) = S (A y) ∧ C (G u) = G (C u) ∧ A (V u) = S (C u) := by
  dsimp
  omega

theorem pairedStep (z : Nat) :
    (z%3 ≠ 0 ∧ (2*z+1)%3 ≠ 0) ↔
    (z%3 = 2 ∧ (2*z+1)%3 = 2) := by omega

theorem pairedSeats (k t : Nat) :
    2*k+3 ∣ 2*t+3 ↔ ∃ j, t = k+j*(2*k+3) := by
  constructor
  · rintro ⟨m, hm⟩
    have hm' : m%2 = 1 := by
      have e := congrArg (· % 2) hm
      rw [Nat.mul_mod (2*k+3), show (2*k+3)%2 = 1 by omega] at e
      omega
    obtain ⟨j, rfl⟩ : ∃ j, m = 2*j+1 := ⟨m/2, by omega⟩
    exact ⟨j, by grind⟩
  · rintro ⟨j, rfl⟩
    exact ⟨2*j+1, by grind⟩

theorem alternatingDigits (d : Nat) :
    let pair := fun n : Nat => ((n+1)%3+1, (2*n+1)%3+1)
    [pair (2^d), pair (2^d*3), pair (2^d*5)] =
    if d%2 = 1 then [(1,3),(2,2),(3,1)] else [(3,1),(2,2),(1,3)] := by
  have h : 2^d%3 = if d%2 = 1 then 2 else 1 := by
    induction d with
    | zero => decide
    | succ d ih =>
      rw [Nat.pow_succ]
      split at ih <;> split <;> omega
  dsimp
  split at h <;> split <;> simp only [List.cons.injEq, Prod.mk.injEq, and_true] <;> omega

theorem translatedWait (p a b q : Int) :
    let r := (p+(b-a))%q
    (b-r)%q = (a-p)%q ∧ (r+(a-b))%q = p%q := by
  dsimp
  rw [Int.sub_emod_emod, Int.emod_add_emod,
    show b-(p+(b-a)) = a-p by omega, show p+(b-a)+(a-b) = p by omega]
  exact ⟨rfl, rfl⟩

theorem mirrorCost (a c t : Nat) :
    (2*t+a+2*c)+(2*t+c+2*a) = 4*t+3*(a+c) := by omega

theorem targetLift (d j : Nat) (u y : Int) (hu : u = 3^d*y) :
    3^j ∣ y+1 ↔ 3^(d+j) ∣ u+3^d := by
  rw [hu, Int.pow_add, show (3:Int)^d*y+3^d = 3^d*(y+1) by grind,
    Int.mul_dvd_mul_iff_left (Int.ne_of_gt (Int.pow_pos (by decide)))]

theorem compensatedReturn (j n z L : Nat) (h : 3^j*(z+1) = 2^j*L) :
    z < 2^n ↔ 2^j*L ≤ 3^j*2^n := by
  rw [← h]
  constructor
  · exact fun hz => Nat.mul_le_mul_left _ hz
  · exact fun hz => Nat.le_of_mul_le_mul_left hz (Nat.pow_pos (by decide))

theorem seedChoice (k M : Nat) (h : M%2 = 1)
    (hs : (2^(k+1)*M-1)%8 ≠ 5) :
    (3^(k+1)*M%4 = 3 ↔ ¬ (0 < k ∧ 3^k*M%4 = 3)) ∧
    (k = 0 → 3^(k+1)*M%4 = 3) := by
  have hm : 3^k%2 = 1 := by
    clear hs
    induction k with
    | zero => decide
    | succ k ih => rw [Nat.pow_succ, Nat.mul_mod, ih]
  have ho : (3^k*M)%2 = 1 := by rw [Nat.mul_mod, hm, h]
  have h0 : k = 0 → 3^k*M%4 = 1 := by
    intro hk
    subst k
    simp at hs ⊢
    omega
  rw [Nat.pow_succ', Nat.mul_assoc]
  omega

theorem stripTail (y : Nat) :
    y%8 = 5 ↔ ∃ x, x%2 = 1 ∧ 4*x+1 = y ∧ x < y ∧
      ∀ z, 4*z+1 = y → z = x := by
  constructor
  · intro h
    refine ⟨y/4, ?_, ?_, ?_, ?_⟩ <;> omega
  · rintro ⟨x, h, h', _⟩
    omega

theorem cylinderStep (m b n : Nat) (odd : m%2 = 1) :
    2^b ∣ m*n ↔ 2^b ∣ n := by
  induction b generalizing n with
  | zero => simp
  | succ b ih =>
    rw [Nat.pow_succ']
    constructor
    · intro h
      have h2 := Nat.mod_eq_zero_of_dvd
        (Nat.dvd_trans (Nat.dvd_mul_right 2 (2^b)) h)
      rw [Nat.mul_mod, odd, Nat.one_mul, Nat.mod_mod] at h2
      obtain ⟨k, rfl⟩ := Nat.dvd_of_mod_eq_zero h2
      rw [Nat.mul_left_comm, Nat.mul_dvd_mul_iff_left (by decide)] at h
      exact Nat.mul_dvd_mul_left _ ((ih k).mp h)
    · rintro ⟨k, rfl⟩
      exact ⟨m*k, Nat.mul_left_comm _ _ _⟩

theorem ancestorStep (E s b l D : Nat)
    (h : 2^b*D = 3^l*(2*3^s*2^b)) :
    2^(E+1)*2^b = 2^(E+b+1) ∧ D = 2*3^(s+l) := by
  constructor
  · rw [← Nat.pow_add, show E+1+b = E+b+1 by omega]
  · apply Nat.eq_of_mul_eq_mul_left (Nat.pow_pos (by decide : 0 < 2) (n := b))
    rw [h, Nat.pow_add]
    grind

theorem pairedShare (q u v : Rat) (h : u+v ≠ 0) :
    ((u+v)/(1-q^3))/((u+v)/(1-q)) = (1-q)/(1-q^3) := by
  simp only [Rat.div_def, Rat.inv_mul_rev, Rat.inv_inv]
  have := Rat.mul_inv_cancel _ h
  grind

theorem legacyShare :
    let q : Rat := 1/8
    (1-q)/(1-q^3) = 448/511 ∧ (448:Rat)/511 = 64/73 := by decide +kernel

end Primorial.PhysicalMirrors
#print axioms Primorial.PhysicalMirrors.physicalIdentities
#print axioms Primorial.PhysicalMirrors.pairedStep
#print axioms Primorial.PhysicalMirrors.pairedSeats
#print axioms Primorial.PhysicalMirrors.alternatingDigits
#print axioms Primorial.PhysicalMirrors.translatedWait
#print axioms Primorial.PhysicalMirrors.mirrorCost
#print axioms Primorial.PhysicalMirrors.targetLift
#print axioms Primorial.PhysicalMirrors.compensatedReturn
#print axioms Primorial.PhysicalMirrors.seedChoice
#print axioms Primorial.PhysicalMirrors.stripTail
#print axioms Primorial.PhysicalMirrors.cylinderStep
#print axioms Primorial.PhysicalMirrors.ancestorStep
#print axioms Primorial.PhysicalMirrors.pairedShare
#print axioms Primorial.PhysicalMirrors.legacyShare
