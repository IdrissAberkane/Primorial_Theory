import Std

/-!
CH02 · A partial midpoint mirror and its exact integer diamond.
The geometric correspondence only requires positive factors.
Coprimality interprets the pair congruences as a single CRT permutation.
-/

namespace Primorial.Diamond

/-- Two indices in the interval satisfying the reflected and held congruences. -/
def Hit (Q R L x y : Int) : Prop :=
  0 ≤ x ∧ x < L ∧ 0 ≤ y ∧ y < L ∧ Q ∣ x+y-(L-1) ∧ R ∣ y-x

/-- The weighted diamond with the parity needed for integer inverse coordinates. -/
def Inside (Q R L m n : Int) : Prop :=
  ((Q*m).natAbs : Int) + (R*n).natAbs ≤ L-1 ∧ (Q*m + R*n) % 2 = (L-1) % 2

def encode (Q R L x y : Int) : Int × Int :=
  ((x+y-(L-1))/Q, (y-x)/R)

def decode (Q R L m n : Int) : Int × Int :=
  ((L-1+Q*m-R*n)/2, (L-1+Q*m+R*n)/2)

theorem encoded_products {Q R L x y : Int} (h : Hit Q R L x y) :
    Q*(encode Q R L x y).1 = x+y-(L-1) ∧ R*(encode Q R L x y).2 = y-x := by
  obtain ⟨_, _, _, _, hq, hr⟩ := h
  exact ⟨(Int.mul_comm _ _).trans (Int.ediv_mul_cancel hq),
         (Int.mul_comm _ _).trans (Int.ediv_mul_cancel hr)⟩

theorem encode_inside {Q R L x y : Int} (h : Hit Q R L x y) :
    Inside Q R L (encode Q R L x y).1 (encode Q R L x y).2 := by
  obtain ⟨hq, hr⟩ := encoded_products h
  obtain ⟨_, _, _, _, _, _⟩ := h
  unfold Inside
  rw [hq, hr]
  omega

theorem decode_encode {Q R L x y : Int} (h : Hit Q R L x y) :
    decode Q R L (encode Q R L x y).1 (encode Q R L x y).2 = (x,y) := by
  obtain ⟨hq, hr⟩ := encoded_products h
  unfold decode
  rw [hq, hr]
  apply Prod.ext <;> dsimp <;> omega

theorem decoded_products {Q R L m n : Int} (h : Inside Q R L m n) :
    (decode Q R L m n).1 + (decode Q R L m n).2 - (L-1) = Q*m ∧
    (decode Q R L m n).2 - (decode Q R L m n).1 = R*n := by
  obtain ⟨_, _⟩ := h
  simp only [decode]
  omega

theorem decode_hit {Q R L m n : Int} (h : Inside Q R L m n) :
    Hit Q R L (decode Q R L m n).1 (decode Q R L m n).2 := by
  obtain ⟨hq, hr⟩ := decoded_products h
  obtain ⟨_, _⟩ := h
  refine ⟨?_, ?_, ?_, ?_, ⟨m, hq⟩, ⟨n, hr⟩⟩ <;> simp only [decode] <;> omega

theorem encode_decode {Q R L m n : Int} (hQ : 0 < Q) (hR : 0 < R)
    (h : Inside Q R L m n) :
    encode Q R L (decode Q R L m n).1 (decode Q R L m n).2 = (m,n) := by
  obtain ⟨hq, hr⟩ := decoded_products h
  unfold encode
  rw [hq, hr, Int.mul_ediv_cancel_left m (by omega : Q ≠ 0),
      Int.mul_ediv_cancel_left n (by omega : R ≠ 0)]

theorem pair_iff_diamond (Q R L : Int) :
    (∃ x y, Hit Q R L x y) ↔ (∃ m n, Inside Q R L m n) := by
  constructor
  · rintro ⟨x, y, h⟩
    exact ⟨_, _, encode_inside h⟩
  · rintro ⟨m, n, h⟩
    exact ⟨_, _, decode_hit h⟩

/-- A multiple of a permitted factor that fits in the radius must be even. -/
theorem small_even {M k L : Int} (hM : 0 < M) (ho : M % 2 = 1 → L ≤ M)
    (h : ((M*k).natAbs : Int) ≤ L-1) : (M*k) % 2 = 0 := by
  rcases Int.emod_two_eq M with he | he
  · exact Int.emod_eq_zero_of_dvd (Int.dvd_mul_of_dvd_left (Int.dvd_of_emod_eq_zero he))
  · by_cases hk : k = 0
    · simp [hk]
    · have hlarge := ho he
      have hmul := Nat.le_mul_of_pos_right M.natAbs (Int.natAbs_pos.mpr hk)
      rw [Int.natAbs_mul] at h
      omega

/-- Empty overlap is equivalent to even length and every odd factor being large. -/
theorem no_pair_iff (Q R L : Int) (hQ : 0 < Q) (hR : 0 < R) (hL : 0 < L) :
    (¬ ∃ x y, Hit Q R L x y) ↔
      L % 2 = 0 ∧ (Q % 2 = 1 → L ≤ Q) ∧ (R % 2 = 1 → L ≤ R) := by
  rw [pair_iff_diamond]
  constructor
  · intro hn
    have he : L % 2 = 0 := by
      apply Decidable.byContradiction
      intro hb
      apply hn
      refine ⟨0, 0, ?_⟩
      simp only [Inside, Int.mul_zero]
      omega
    refine ⟨he, ?_, ?_⟩
    · intro hodd
      apply Decidable.byContradiction
      intro hb
      apply hn
      refine ⟨1, 0, ?_⟩
      simp only [Inside, Int.mul_zero, Int.mul_one]
      omega
    · intro hodd
      apply Decidable.byContradiction
      intro hb
      apply hn
      refine ⟨0, 1, ?_⟩
      simp only [Inside, Int.mul_zero, Int.mul_one]
      omega
  · rintro ⟨he, hq, hr⟩ ⟨m, n, h, hp⟩
    have h1 := small_even (k := m) hQ hq (by omega)
    have h2 := small_even (k := n) hR hr (by omega)
    omega

/-- A single odd reflected factor controls the entire even-length obstruction. -/
theorem odd_even_iff (Q R L : Int) (hQ : 0 < Q) (hR : 0 < R) (hL : 0 < L)
    (hq : Q % 2 = 1) (hr : R % 2 = 0) (hl : L % 2 = 0) :
    (¬ ∃ x y, Hit Q R L x y) ↔ L ≤ Q := by
  rw [no_pair_iff Q R L hQ hR hL]
  omega

/-- A match in the Legendre window in the original numerical coordinates. -/
def LegendreHit (Q R p x y : Int) : Prop :=
  p < x ∧ x ≤ p*p ∧ p < y ∧ y ≤ p*p ∧ Q ∣ x+y-(p*p+p+1) ∧ R ∣ y-x

theorem legendre_shift (Q R p : Int) :
    (∃ x y, LegendreHit Q R p x y) ↔ (∃ i j, Hit Q R (p*p-p) i j) := by
  constructor
  · rintro ⟨x, y, hx, hx', hy, hy', hq, hr⟩
    refine ⟨x-(p+1), y-(p+1), by omega, by omega, by omega, by omega, ?_, ?_⟩
    · rw [show x-(p+1)+(y-(p+1))-(p*p-p-1) = x+y-(p*p+p+1) by omega]
      exact hq
    · rw [show y-(p+1)-(x-(p+1)) = y-x by omega]
      exact hr
  · rintro ⟨i, j, hi, hi', hj, hj', hq, hr⟩
    refine ⟨i+(p+1), j+(p+1), by omega, by omega, by omega, by omega, ?_, ?_⟩
    · rw [show i+(p+1)+(j+(p+1))-(p*p+p+1) = i+j-(p*p-p-1) by omega]
      exact hq
    · rw [show j+(p+1)-(i+(p+1)) = j-i by omega]
      exact hr

theorem legendre_length (p : Int) (hp : 2 ≤ p) :
    0 < p*p-p ∧ (p*p-p) % 2 = 0 := by
  have h := Int.mul_le_mul_of_nonneg_right hp (by omega : 0 ≤ p)
  have he := Int.mul_emod p p 2
  rcases Int.emod_two_eq p with hh | hh <;> rw [hh] at he <;> omega

theorem legendre_iff (Q R p : Int) (hQ : 0 < Q) (hR : 0 < R) (hp : 2 ≤ p) :
    (¬ ∃ x y, LegendreHit Q R p x y) ↔
      (Q % 2 = 1 → p*p-p ≤ Q) ∧ (R % 2 = 1 → p*p-p ≤ R) := by
  obtain ⟨hpos, heven⟩ := legendre_length p hp
  rw [legendre_shift, no_pair_iff _ _ _ hQ hR hpos]
  exact and_iff_right heven

theorem legendre_odd_even (Q R p : Int) (hQ : 0 < Q) (hR : 0 < R) (hp : 2 ≤ p)
    (hq : Q % 2 = 1) (hr : R % 2 = 0) :
    (¬ ∃ x y, LegendreHit Q R p x y) ↔ p*p-p ≤ Q := by
  rw [legendre_iff Q R p hQ hR hp]
  omega

/-- Count shared observations in each listed address, with multiplicity. -/
def shared (xs ys cells : List (Int × Int)) : Nat :=
  (cells.map fun c => min (xs.count c) (ys.count c)).sum

theorem shared_zero_iff (xs ys cells : List (Int × Int)) :
    shared xs ys cells = 0 ↔ ¬ ∃ c, c ∈ cells ∧ c ∈ xs ∧ c ∈ ys := by
  induction cells with
  | nil => simp [shared]
  | cons c cs ih =>
    have eq : shared xs ys (c :: cs) =
        min (xs.count c) (ys.count c) + shared xs ys cs := by
      simp [shared]
    rw [eq]
    constructor
    · rintro h ⟨d, hd, hx, hy⟩
      rcases List.mem_cons.mp hd with he | he
      · subst d
        have h1 := List.count_pos_iff.mpr hx
        have h2 := List.count_pos_iff.mpr hy
        omega
      · exact ih.mp (by omega) ⟨d, he, hx, hy⟩
    · intro hn
      have hh := ih.mpr (by
        rintro ⟨d, hd, hx, hy⟩
        exact hn ⟨d, List.mem_cons.mpr (.inr hd), hx, hy⟩)
      have hd : ¬ (0 < xs.count c ∧ 0 < ys.count c) := by
        rintro ⟨hx, hy⟩
        exact hn ⟨c, List.mem_cons.mpr (.inl rfl), List.count_pos_iff.mp hx,
                  List.count_pos_iff.mp hy⟩
      omega

/-- The sum of the two masses equals twice their overlap plus the absolute gap. -/
theorem shared_gap (xs ys cells : List (Int × Int)) :
    2 * shared xs ys cells +
      (cells.map fun c => ((xs.count c : Int) - ys.count c).natAbs).sum =
        (cells.map (fun c => xs.count c)).sum + (cells.map (fun c => ys.count c)).sum := by
  induction cells with
  | nil => simp [shared]
  | cons c cs ih =>
    simp only [shared, List.map_cons, List.sum_cons] at *
    omega

/-- Read each original address once. Absent original addresses have no overlap. -/
def overlap (xs ys : List (Int × Int)) : Nat :=
  shared xs ys xs.eraseDups

theorem overlap_zero_iff (xs ys : List (Int × Int)) :
    overlap xs ys = 0 ↔ ¬ ∃ c, c ∈ xs ∧ c ∈ ys := by
  simp [overlap, shared_zero_iff, List.mem_eraseDups, and_self_left]

def window (p : Int) : List Int :=
  (List.range (p*p-p).toNat).map fun (i : Nat) => p+1+(i : Int)

theorem mem_window (p x : Int) :
    x ∈ window p ↔ p < x ∧ x ≤ p*p := by
  simp only [window, List.mem_map, List.mem_range]
  constructor
  · rintro ⟨i, hi, hx⟩
    omega
  · rintro ⟨hx, hx'⟩
    exact ⟨(x-(p+1)).toNat, by omega, by omega⟩

def addr (Q R x : Int) : Int × Int := (x % Q, x % R)

def reflected (Q R p x : Int) : Int × Int := ((p*p+p+1-x) % Q, x % R)

theorem address_match (Q R p x y : Int) :
    addr Q R y = reflected Q R p x ↔ Q ∣ x+y-(p*p+p+1) ∧ R ∣ y-x := by
  simp only [addr, reflected, Prod.mk.injEq, Int.emod_eq_emod_iff_emod_sub_eq_zero,
             Int.dvd_iff_emod_eq_zero]
  rw [show y-(p*p+p+1-x) = x+y-(p*p+p+1) by omega]

/-- Unnormalised common mass of the original and reflected Legendre histograms. -/
def common (Q R p : Int) : Nat :=
  overlap ((window p).map (addr Q R)) ((window p).map (reflected Q R p))

theorem common_zero_iff (Q R p : Int) :
    common Q R p = 0 ↔ ¬ ∃ x y, LegendreHit Q R p x y := by
  unfold common
  rw [overlap_zero_iff]
  apply not_congr
  constructor
  · rintro ⟨c, h1, h2⟩
    obtain ⟨y, hy, hcy⟩ := List.mem_map.mp h1
    obtain ⟨x, hx, hcx⟩ := List.mem_map.mp h2
    obtain ⟨hx, hx'⟩ := (mem_window p x).mp hx
    obtain ⟨hy, hy'⟩ := (mem_window p y).mp hy
    exact ⟨x, y, hx, hx', hy, hy', (address_match Q R p x y).mp (hcy.trans hcx.symm)⟩
  · rintro ⟨x, y, hx, hx', hy, hy', hq, hr⟩
    exact ⟨addr Q R y, List.mem_map.mpr ⟨y, (mem_window p y).mpr ⟨hy, hy'⟩, rfl⟩,
      List.mem_map.mpr ⟨x, (mem_window p x).mpr ⟨hx, hx'⟩,
      ((address_match Q R p x y).mpr ⟨hq, hr⟩).symm⟩⟩

theorem legendre_disjoint (Q R p : Int) (hQ : 0 < Q) (hR : 0 < R) (hp : 2 ≤ p) :
    common Q R p = 0 ↔
      (Q % 2 = 1 → p*p-p ≤ Q) ∧ (R % 2 = 1 → p*p-p ≤ R) := by
  rw [common_zero_iff, legendre_iff Q R p hQ hR hp]

theorem legendre_disjoint_odd_even (Q R p : Int) (hQ : 0 < Q) (hR : 0 < R)
    (hp : 2 ≤ p) (hq : Q % 2 = 1) (hr : R % 2 = 0) :
    common Q R p = 0 ↔ p*p-p ≤ Q := by
  rw [common_zero_iff, legendre_odd_even Q R p hQ hR hp hq hr]

end Primorial.Diamond

#print axioms Primorial.Diamond.encoded_products
#print axioms Primorial.Diamond.encode_inside
#print axioms Primorial.Diamond.decode_encode
#print axioms Primorial.Diamond.decoded_products
#print axioms Primorial.Diamond.decode_hit
#print axioms Primorial.Diamond.encode_decode
#print axioms Primorial.Diamond.pair_iff_diamond
#print axioms Primorial.Diamond.small_even
#print axioms Primorial.Diamond.no_pair_iff
#print axioms Primorial.Diamond.odd_even_iff
#print axioms Primorial.Diamond.legendre_shift
#print axioms Primorial.Diamond.legendre_length
#print axioms Primorial.Diamond.legendre_iff
#print axioms Primorial.Diamond.legendre_odd_even
#print axioms Primorial.Diamond.shared_zero_iff
#print axioms Primorial.Diamond.shared_gap
#print axioms Primorial.Diamond.overlap_zero_iff
#print axioms Primorial.Diamond.mem_window
#print axioms Primorial.Diamond.address_match
#print axioms Primorial.Diamond.common_zero_iff
#print axioms Primorial.Diamond.legendre_disjoint
#print axioms Primorial.Diamond.legendre_disjoint_odd_even
