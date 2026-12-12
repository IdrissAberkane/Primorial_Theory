import Std

/-!
CH01 · Residue cylinders and legal words.
GEN.P01, GEN.P03, GEN.P04, GEN.P11, GEN.P18, ISO.R32 and ARC §§03, 05.
All finite arithmetic uses natural residues. Affine relations use integer
equalities to avoid truncated subtraction or any division before legality.
-/

namespace Primorial.Cylinders

/-- Decode a residue modulo m*r into a parent and the next digit. -/
def splitCell {m r : Nat} (hm : 0 < m) (x : Fin (m*r)) : Fin m × Fin r :=
  (⟨x.val % m, Nat.mod_lt _ hm⟩, ⟨x.val / m, Nat.div_lt_of_lt_mul x.isLt⟩)

/-- The child with coordinates (a,j) lies in the parent a modulo m. -/
def joinCell {m r : Nat} (p : Fin m × Fin r) : Fin (m*r) :=
  ⟨p.1.val + m * p.2.val, by
    have h := Nat.mul_le_mul_left m p.2.isLt
    rw [Nat.mul_succ] at h
    exact Nat.lt_of_lt_of_le (by rw [Nat.add_comm]; exact Nat.add_lt_add_left p.1.isLt _) h⟩

theorem join_split {m r : Nat} (hm : 0 < m) (x : Fin (m*r)) :
    joinCell (splitCell hm x) = x :=
  Fin.ext (Nat.mod_add_div x.val m)

theorem split_join {m r : Nat} (hm : 0 < m) (p : Fin m × Fin r) :
    splitCell hm (joinCell p) = p := by
  apply Prod.ext
  · apply Fin.ext
    change (p.1.val + m * p.2.val) % m = p.1.val
    rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt p.1.isLt]
  · apply Fin.ext
    change (p.1.val + m * p.2.val) / m = p.2.val
    rw [Nat.add_mul_div_left _ _ hm, Nat.div_eq_of_lt p.1.isLt, Nat.zero_add]

/-- Refinement of an actual observation. No coprimality is required. -/
theorem refine_residue (x m r : Nat) :
    x % (m*r) = x % m + m * (x / m % r) :=
  Nat.mod_mul

/-- A unit-step progression cannot visit the same cell twice in one period. -/
theorem progression_injective {m d : Nat} (a : Nat) (hd : m.Coprime d)
    (i j : Fin m) (h : (a + d*i.val) % m = (a + d*j.val) % m) : i = j := by
  have bound (x y : Fin m) (he : (a + d*x.val) % m = (a + d*y.val) % m) :
      x.val ≤ y.val := by
    have dvd := Nat.dvd_of_mod_eq_zero (Nat.sub_mod_eq_zero_of_mod_eq he)
    rw [Nat.add_sub_add_left, ← Nat.mul_sub] at dvd
    have step := hd.dvd_of_dvd_mul_left dvd
    by_cases hlt : y.val < x.val
    · have hbig := Nat.le_of_dvd (Nat.sub_pos_of_lt hlt) step
      have hsmall := x.isLt
      omega
    · omega
  exact Fin.ext (Nat.le_antisymm (bound i j h) (bound j i h.symm))

/-- Each target occurs. Otherwise adjoining the missing cell would give
m+1 distinct elements of Fin m. -/
theorem progression_hits {m d : Nat} (a : Nat) (hd : m.Coprime d) (y : Fin m) :
    ∃ i : Fin m, (a + d*i.val) % m = y.val := by
  have hm : 0 < m := Nat.lt_of_le_of_lt (Nat.zero_le _) y.isLt
  let f : Fin m → Fin m := fun i => ⟨(a + d*i.val) % m, Nat.mod_lt _ hm⟩
  have hinj : Function.Injective f := by
    intro i j h
    exact progression_injective a hd i j (congrArg Fin.val h)
  have hn : ((List.finRange m).map f).Nodup := by
    apply List.pairwise_map.mpr
    exact (List.nodup_finRange m).imp (fun h h' => h (hinj h'))
  have hy : y ∈ (List.finRange m).map f := by
    apply Decidable.byContradiction
    intro h
    have hh := List.nodup_cons.mpr (And.intro h hn)
    have sub : y :: (List.finRange m).map f ⊆ List.finRange m :=
      fun z _ => List.mem_finRange z
    have ht := hh.length_le_of_subset sub
    simp at ht
    omega
  obtain ⟨i, _, hi⟩ := List.mem_map.mp hy
  exact ⟨i, congrArg Fin.val hi⟩

/-- The coprime refinement realizes any two prescribed residues once. -/
theorem crt_pair {m r : Nat} (hc : m.Coprime r) (a : Fin m) (b : Fin r) :
    ∃ x : Fin (m*r), (x.val % m = a.val ∧ x.val % r = b.val) ∧
      ∀ y : Fin (m*r), y.val % m = a.val → y.val % r = b.val → y = x := by
  obtain ⟨j, hj⟩ := progression_hits a.val hc.symm b
  refine ⟨joinCell (a,j), ⟨?_, hj⟩, ?_⟩
  · exact (Nat.add_mul_mod_self_left a.val m j.val).trans (Nat.mod_eq_of_lt a.isLt)
  · intro y hym hyr
    have hm : 0 < m := Nat.lt_of_le_of_lt (Nat.zero_le _) a.isLt
    have hparent : (splitCell hm y).1 = a := Fin.ext hym
    have hchild : (splitCell hm y).2 = j := by
      apply progression_injective a.val hc.symm
      rw [hj, ← hyr]
      change (a.val + m * (y.val / m)) % r = y.val % r
      rw [← hym, Nat.mod_add_div]
    exact (join_split hm y).symm.trans (congrArg joinCell (Prod.ext hparent hchild))

/-- On G₁₅ multiplication by 11 reverses only the 3-coordinate.
Multiplication by 4 reverses only the 5-coordinate. Both are involutions. -/
theorem reflections_15 (n : Nat) :
    (11*n+n) % 3 = 0 ∧ 11*n % 5 = n % 5 ∧
    (4*n+n) % 5 = 0 ∧ 4*n % 3 = n % 3 ∧
    (11*(4*n)+n) % 15 = 0 ∧ 11*(11*n) % 15 = n % 15 ∧
    4*(4*n) % 15 = n % 15 := by omega

/-- Two nonunit directions together fill every cell modulo 6 exactly once. -/
theorem additive_box_6 (a r : Nat) :
    ∃ p : Fin 3 × Fin 2, (a + 2*p.1.val + 3*p.2.val) % 6 = r % 6 ∧
      ∀ p' : Fin 3 × Fin 2, (a + 2*p'.1.val + 3*p'.2.val) % 6 = r % 6 → p' = p := by
  let i : Fin 3 := ⟨(2*r+a)%3, by omega⟩
  let j : Fin 2 := ⟨(r+a)%2, by omega⟩
  refine ⟨(i,j), ?_, ?_⟩
  · dsimp [i, j]
    omega
  · rintro ⟨i',j'⟩ h
    apply Prod.ext
    · apply Fin.ext
      dsimp [i] at *
      omega
    · apply Fin.ext
      dsimp [j] at *
      omega

/-- For a unit numerator, the affine input congruence selects one class. -/
theorem legal_cell {D N : Nat} (hD : 0 < D) (hc : D.Coprime N) (d : Nat) :
    ∃ a : Fin D, ∀ x : Nat, N*x % D = d % D ↔ x % D = a.val := by
  obtain ⟨a, ha⟩ := progression_hits 0 hc ⟨d % D, Nat.mod_lt d hD⟩
  change (0 + N*a.val) % D = d % D at ha
  rw [Nat.zero_add] at ha
  refine ⟨a, fun x => ?_⟩
  constructor
  · intro hx
    let i : Fin D := ⟨x % D, Nat.mod_lt _ hD⟩
    have hi : i = a := by
      apply progression_injective 0 hc
      change (0 + N*(x % D)) % D = (0 + N*a.val) % D
      rw [Nat.zero_add, Nat.zero_add, Nat.mul_mod_mod, ha, hx]
    exact congrArg Fin.val hi
  · intro hx
    rw [← Nat.mul_mod_mod, hx, ha]

/-- Chronological composition including the converse for integral intermediate
values. The second numerator must be a unit modulo the first denominator. -/
theorem affine_chain (N D d x M E c z : Int) (hd : D ≠ 0)
    (hu : D.natAbs.Coprime M.natAbs) :
    (D*E)*z = M*N*x - (M*d + D*c) ↔
      ∃ y : Int, D*y = N*x - d ∧ E*z = M*y - c := by
  constructor
  · intro h
    have div : D ∣ M*(N*x-d) := ⟨E*z+c, by grind⟩
    have dv : D ∣ N*x-d := by
      apply Int.natAbs_dvd_natAbs.mp
      have hh := Int.natAbs_dvd_natAbs.mpr div
      rw [Int.natAbs_mul] at hh
      exact hu.dvd_of_dvd_mul_left hh
    obtain ⟨y,hy⟩ := dv
    refine ⟨y,hy.symm,Int.eq_of_mul_eq_mul_left hd ?_⟩
    grind
  · rintro ⟨y,hy,hz⟩
    grind

/-- One seed parametrizes the entire graph over the integers. -/
theorem affine_lifts (N D d x y u v : Int) (hd : D ≠ 0)
    (hu : D.natAbs.Coprime N.natAbs) (seed : D*y = N*x-d) :
    D*v = N*u-d ↔ ∃ t : Int, u = x+D*t ∧ v = y+N*t := by
  constructor
  · intro h
    have div : D ∣ N*(u-x) := ⟨v-y, by grind⟩
    have dv : D ∣ u-x := by
      apply Int.natAbs_dvd_natAbs.mp
      have hh := Int.natAbs_dvd_natAbs.mpr div
      rw [Int.natAbs_mul] at hh
      exact hu.dvd_of_dvd_mul_left hh
    obtain ⟨t,ht⟩ := dv
    refine ⟨t, by omega, Int.eq_of_mul_eq_mul_left hd ?_⟩
    grind
  · rintro ⟨t,ht,hv⟩
    grind

/-- In u coordinates, AC applies A first and C second. The equations
include both divisions and therefore exclude illegal intermediate steps. -/
theorem ac_cylinder (u y : Nat) :
    (∃ a : Nat, 3*a = 2*u ∧ 3*y+1 = 4*a) ↔
      (∃ t : Nat, u = 6+9*t ∧ y = 5+8*t) := by
  constructor
  · rintro ⟨a, ha, hy⟩
    exact ⟨u / 9, by omega⟩
  · rintro ⟨t, hu, hy⟩
    exact ⟨4+6*t, by omega⟩

inductive Letter where
  | A | C | V
  deriving DecidableEq

/-- Recover the most recent letter and its parent from an output. -/
def peel (y : Nat) : Letter × Nat :=
  if y % 2 = 0 then (.A, 3*y/2)
  else if y % 4 = 1 then (.C, (3*y+1)/4)
  else (.V, (y+1)/4)

/-- The leading bit records the depth. The last three bits here are 101. -/
def godel (e y : Nat) : Nat := 2^e + y % 2^e

/-- Every point of this image yields code 13. Reading backwards recovers
C and then A, together with the original input. -/
theorem ac_decode (t : Nat) :
    godel 3 (5+8*t) = 13 ∧
    peel (5+8*t) = (.C, 4+6*t) ∧
    peel (peel (5+8*t)).2 = (.A, 6+9*t) := by
  have hc : peel (5+8*t) = (.C, 4+6*t) := by
    unfold peel
    rw [ite_eq_right (by omega), ite_eq_left (by omega)]
    exact Prod.ext rfl (show (3*(5+8*t)+1)/4 = 4+6*t by omega)
  refine ⟨?_, hc, ?_⟩
  · change 8 + (5+8*t) % 8 = 13
    omega
  · rw [hc]
    change peel (4+6*t) = _
    unfold peel
    rw [ite_eq_left (by omega)]
    exact Prod.ext rfl (show 3*(4+6*t)/2 = 6+9*t by omega)

/-- Peel until the specified number of bits is spent. The accumulated list
is chronological. Crossing the bit budget gives an invalid code. -/
def decodeBits : Nat → Nat → Option (List Letter)
  | 0, _ => some []
  | k+1, y =>
    let (a,u) := peel y
    match a with
    | .A => (decodeBits k u).map (fun w => w ++ [.A])
    | .C | .V =>
      match k with
      | 0 => none
      | j+1 => (decodeBits j u).map (fun w => w ++ [a])

def decode (code : Nat) : Option (List Letter) :=
  if code = 0 then none
  else
    let e := Nat.log2 code
    decodeBits e (code - 2^e)

/-- Start from the code alone and recover the original two letters. -/
theorem decode_13 : Nat.log2 13 = 3 ∧ decode 13 = some [.A, .C] := by
  decide

end Primorial.Cylinders

#print axioms Primorial.Cylinders.join_split
#print axioms Primorial.Cylinders.split_join
#print axioms Primorial.Cylinders.refine_residue
#print axioms Primorial.Cylinders.progression_injective
#print axioms Primorial.Cylinders.progression_hits
#print axioms Primorial.Cylinders.crt_pair
#print axioms Primorial.Cylinders.reflections_15
#print axioms Primorial.Cylinders.additive_box_6
#print axioms Primorial.Cylinders.legal_cell
#print axioms Primorial.Cylinders.affine_chain
#print axioms Primorial.Cylinders.affine_lifts
#print axioms Primorial.Cylinders.ac_cylinder
#print axioms Primorial.Cylinders.ac_decode
#print axioms Primorial.Cylinders.decode_13
