import Std

/-!
CH04. The Gauss sign of multiplication on opposite pairs modulo an odd number.
All sums below start at 1. Reciprocity requires only oddness and coprimality.
The Legendre interpretation uses the explicit field condition FieldUnits.
-/

namespace Primorial.Reciprocity

def segment (h : Nat) := List.range' 1 h

def total (h : Nat) (f : Nat → Nat) := ((segment h).map f).sum

theorem mem_segment {h i : Nat} : i ∈ segment h ↔ 0 < i ∧ i ≤ h := by
  simp only [segment, List.mem_range', Nat.one_mul]
  constructor
  · rintro ⟨j, hj, he⟩
    omega
  · intro hi
    exact ⟨i-1, by omega, by omega⟩

theorem total_succ (n : Nat) (f : Nat → Nat) :
    total (n+1) f = total n f + f (n+1) := by
  simp [total, segment, List.range'_1_concat, List.sum_append, Nat.add_comm]

theorem total_congr {h : Nat} {f g : Nat → Nat}
    (p : ∀ i, 0 < i → i ≤ h → f i = g i) : total h f = total h g := by
  induction h with
  | zero => rfl
  | succ h ih =>
    rw [total_succ, total_succ, ih (fun i a b => p i a (by omega)), p (h+1) (by omega) (by omega)]

theorem total_parity {h : Nat} {f g : Nat → Nat}
    (p : ∀ i, 0 < i → i ≤ h → f i % 2 = g i % 2) :
    total h f % 2 = total h g % 2 := by
  induction h with
  | zero => rfl
  | succ h ih =>
    rw [total_succ, total_succ, Nat.add_mod, Nat.add_mod (total h g),
      ih (fun i a b => p i a (by omega)), p (h+1) (by omega) (by omega)]

theorem total_add (h : Nat) (f g : Nat → Nat) :
    total h (fun i => f i + g i) = total h f + total h g := by
  induction h with
  | zero => rfl
  | succ h ih =>
    rw [total_succ, ih, total_succ, total_succ]
    omega

theorem total_const (h k : Nat) : total h (fun _ => k) = h*k := by
  induction h with
  | zero => simp [total, segment]
  | succ h ih => rw [total_succ, ih, Nat.succ_mul]

theorem transpose (m n : Nat) (f : Nat → Nat → Nat) :
    total m (fun i => total n (f i)) =
    total n (fun j => total m (fun i => f i j)) := by
  induction m with
  | zero => simp [show ∀ g, total 0 g = 0 from fun _ => rfl, total_const]
  | succ m ih =>
    rw [total_succ, ih]
    simp only [total_succ m, total_add]

theorem cut (m x : Nat) :
    total m (fun j => if j ≤ x then 1 else 0) = min m x := by
  induction m with
  | zero => rfl
  | succ m ih =>
    rw [total_succ, ih]
    split <;> omega

-- Fold a residue to the positive representative of its opposite pair.
def folded (q x : Nat) := if q/2 < x%q then q-x%q else x%q

def flip (q x : Nat) := if q/2 < x%q then 1 else 0

def flips (q r : Nat) := total (q/2) (fun i => flip q (r*i))

def sign (q r : Nat) := (-1 : Int) ^ flips q r

def floors (q r : Nat) := total (q/2) (fun i => r*i/q)

theorem nonzero {q r i : Nat} (hc : Nat.Coprime q r) (hi : 0 < i) (h : i < q) :
    r*i % q ≠ 0 := by
  intro e
  have := Nat.le_of_dvd hi (hc.dvd_of_dvd_mul_left (Nat.dvd_of_mod_eq_zero e))
  omega

theorem folded_mem {q r i : Nat} (hc : Nat.Coprime q r) (hi : i ∈ segment (q/2)) :
    folded q (r*i) ∈ segment (q/2) := by
  rw [mem_segment] at hi ⊢
  have := nonzero hc hi.1 (by omega)
  have := Nat.mod_lt (r*i) (show 0 < q by omega)
  unfold folded
  split <;> omega

theorem cancel_mod {q r i j : Nat} (hc : Nat.Coprime q r) (hi : i < q)
    (e : r*i % q = r*j % q) : i ≤ j := by
  have hd : q ∣ r * (i-j) := by
    have := Nat.mod_add_div (r*i) q
    have := Nat.mod_add_div (r*j) q
    rw [Nat.mul_sub, show r*i-r*j = q*(r*i/q)-q*(r*j/q) by omega]
    exact Nat.dvd_sub (Nat.dvd_mul_right ..) (Nat.dvd_mul_right ..)
  by_cases h : j < i
  · have := Nat.le_of_dvd (show 0 < i-j by omega) (hc.dvd_of_dvd_mul_left hd)
    omega
  · omega

theorem folded_injective {q r i j : Nat} (hq : q % 2 = 1) (hc : Nat.Coprime q r)
    (hi : i ∈ segment (q/2)) (hj : j ∈ segment (q/2))
    (e : folded q (r*i) = folded q (r*j)) : i = j := by
  rw [mem_segment] at hi hj
  have a := Nat.mod_lt (r*i) (show 0 < q by omega)
  have b := Nat.mod_lt (r*j) (show 0 < q by omega)
  have h : r*i%q = r*j%q ∨ r*i%q+r*j%q = q := by
    unfold folded at e
    split at e <;> split at e <;> omega
  rcases h with h | h
  · exact Nat.le_antisymm (cancel_mod hc (by omega) h) (cancel_mod hc (by omega) h.symm)
  · apply False.elim (nonzero (i := i+j) hc (by omega) (by omega) ?_)
    rw [Nat.mul_add, Nat.add_mod, h, Nat.mod_self]

theorem nodup_map_on (L : List Nat) (f : Nat → Nat) (h : L.Nodup)
    (hf : ∀ i ∈ L, ∀ j ∈ L, f i = f j → i = j) : (L.map f).Nodup := by
  induction L with
  | nil => exact .nil
  | cons a t ih =>
    rw [List.nodup_cons] at h
    rw [List.map_cons, List.nodup_cons]
    constructor
    · intro he
      obtain ⟨i, hi, e⟩ := List.mem_map.mp he
      have := hf i (by simp [hi]) a (by simp) e
      exact h.1 (this ▸ hi)
    · apply ih h.2
      intro i hi j hj
      exact hf i (by simp [hi]) j (by simp [hj])

theorem pairs_permute {q r : Nat} (hq : q % 2 = 1) (hc : Nat.Coprime q r) :
    ((segment (q/2)).map (fun i => folded q (r*i))).Perm (segment (q/2)) := by
  have hd : (segment (q/2)).Nodup := List.nodup_range'
  have hm := nodup_map_on _ (fun i => folded q (r*i)) hd
    (fun _ hi _ hj => folded_injective hq hc hi hj)
  have hs : (segment (q/2)).map (fun i => folded q (r*i)) ⊆ segment (q/2) := by
    intro x hx
    obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hx
    exact folded_mem hc hi
  apply (List.perm_ext_iff_of_nodup hm hd).mpr
  intro x
  refine ⟨fun h => hs h, fun h => ?_⟩
  apply Classical.byContradiction
  intro hx
  have bound := (List.nodup_cons.mpr ⟨hx, hm⟩).length_le_of_subset (List.cons_subset.mpr ⟨h, hs⟩)
  simp at bound
  omega

theorem permute_total {q r : Nat} (hq : q % 2 = 1) (hc : Nat.Coprime q r)
    (f : Nat → Nat) :
    total (q/2) (fun i => f (folded q (r*i))) = total (q/2) f := by
  simpa [total, List.map_map, Function.comp_def] using ((pairs_permute hq hc).map f).sum_nat

-- Eisenstein's parity argument, with an explicit permutation of representatives.
theorem odd_mul {a : Nat} (ha : a % 2 = 1) (b : Nat) : a*b % 2 = b % 2 := by
  rw [Nat.mul_mod, ha, Nat.one_mul, Nat.mod_mod]

theorem local_parity {q r : Nat} (hq : q % 2 = 1) (hr : r % 2 = 1) (i : Nat) :
    (flip q (r*i) + i) % 2 = (r*i/q + folded q (r*i)) % 2 := by
  have hm := Nat.mod_add_div (r*i) q
  have a := odd_mul hr i
  have b := odd_mul hq (r*i/q)
  have := Nat.mod_lt (r*i) (show 0 < q by omega)
  unfold flip folded
  split <;> omega

theorem floor_parity {q r : Nat} (hq : q % 2 = 1) (hr : r % 2 = 1)
    (hc : Nat.Coprime q r) : flips q r % 2 = floors q r % 2 := by
  have h := total_parity (h := q/2)
    (f := fun i => flip q (r*i) + i) (g := fun i => r*i/q + folded q (r*i))
    (fun i _ _ => local_parity hq hr i)
  have hp := permute_total hq hc (fun i => i)
  rw [total_add, total_add, hp] at h
  unfold flips floors
  omega

-- Count lattice points in the rectangle by rows, then by columns.
theorem floor_bound {q r i : Nat} (hq : q % 2 = 1) (hr : r % 2 = 1) (hi : i ≤ q/2) :
    r*i/q ≤ r/2 := by
  have hq' : 0 < q := by omega
  have hr' : 0 < r := by omega
  have h := Nat.mul_lt_mul_of_pos_left (show 2*i < q by omega) hr'
  have k := Nat.mul_le_mul_left 2 (Nat.div_mul_le_self (r*i) q)
  have hi' : 2 * (r*i/q) < r := by
    apply (Nat.mul_lt_mul_right hq').mp
    rw [Nat.mul_assoc]
    rw [Nat.mul_left_comm r 2 i] at h
    omega
  omega

def cell (q r i j : Nat) : Nat := if j*q ≤ r*i then 1 else 0

theorem row_count {q r i : Nat} (hq : q % 2 = 1) (hr : r % 2 = 1) (hi : i ≤ q/2) :
    total (r/2) (cell q r i) = r*i/q := by
  have hq' : 0 < q := by omega
  unfold cell
  simp only [← Nat.le_div_iff_mul_le hq']
  rw [cut, Nat.min_eq_right (floor_bound hq hr hi)]

theorem opposite_cells {q r i : Nat} (hq : q % 2 = 1) (hc : Nat.Coprime q r)
    (hi : 0 < i) (h : i ≤ q/2) (j : Nat) : cell q r i j + cell r q j i = 1 := by
  have ne : r*i ≠ j*q := by
    intro he
    apply nonzero hc hi (by omega)
    rw [he, Nat.mul_mod_left]
  unfold cell
  rw [Nat.mul_comm i r, Nat.mul_comm q j]
  split <;> split <;> omega

theorem rectangle {q r : Nat} (hq : q % 2 = 1) (hr : r % 2 = 1)
    (hc : Nat.Coprime q r) : floors q r + floors r q = q/2 * (r/2) := by
  have count {a b : Nat} (ha : a%2 = 1) (hb : b%2 = 1) :
      floors a b = total (a/2) (fun i => total (b/2) (cell a b i)) :=
    total_congr (fun _ _ hi => (row_count ha hb hi).symm)
  rw [count hq hr, count hr hq, transpose (r/2) (q/2) (cell r q), ← total_add, ← total_const]
  apply total_congr
  intro i hi h
  rw [← total_add]
  have e := total_congr (h := r/2) (f := fun j => cell q r i j + cell r q j i)
    (g := fun _ => 1) (fun j _ _ => opposite_cells hq hc hi h j)
  rw [e, total_const, Nat.mul_one]

theorem power_parity (n : Nat) : (-1 : Int)^n = (-1 : Int)^(n%2) := by
  calc
    _ = (-1 : Int)^(n%2+2*(n/2)) := by rw [Nat.mod_add_div]
    _ = _ := by
      rw [Int.pow_add, Int.pow_mul, show (-1 : Int)^2 = 1 by decide, Int.one_pow, Int.mul_one]

theorem reciprocity {q r : Nat} (hq : q % 2 = 1) (hr : r % 2 = 1)
    (hc : Nat.Coprime q r) : sign q r * sign r q = (-1 : Int)^(q/2 * (r/2)) := by
  have a := floor_parity hq hr hc
  have b := floor_parity hr hq hc.symm
  have e := rectangle hq hr hc
  unfold sign
  rw [← Int.pow_add, power_parity, power_parity (q/2 * (r/2))]
  congr 1
  omega

theorem two_count {q : Nat} (hq : q % 2 = 1) : flips q 2 = q/2 - q/4 := by
  have h := total_congr (h := q/2)
    (f := fun i => flip q (2*i) + (if i ≤ q/4 then 1 else 0))
    (g := fun _ => 1) (by
      intro i _ hi
      unfold flip
      rw [Nat.mod_eq_of_lt (show 2*i < q by omega)]
      split <;> split <;> omega)
  rw [total_add, cut, total_const, Nat.mul_one] at h
  unfold flips
  omega

theorem supplement_two {q : Nat} (hq : q % 2 = 1) :
    sign q 2 = if q%8 = 3 ∨ q%8 = 5 then -1 else 1 := by
  unfold sign
  rw [two_count hq, power_parity]
  split
  · rw [show (q/2-q/4)%2 = 1 by omega]
    decide
  · rw [show (q/2-q/4)%2 = 0 by omega]
    decide

theorem examples :
    sign 3 2 = -1 ∧ sign 3 4 = 1 ∧
    sign 3 7 = 1 ∧ sign 7 3 = -1 ∧
    sign 5 13 = -1 ∧ sign 13 5 = -1 ∧
    sign 3 13 = 1 ∧ sign 7 13 = -1 ∧ sign 11 13 = -1 := by
  decide +kernel

-- Two nonnegative residues whose sum vanishes are opposite when the first is nonzero.
theorem opposite {q a b : Nat} (hq : q % 2 = 1) (ha : a%q ≠ 0)
    (h : (a+b)%q = 0) : a%q + b%q = q := by
  have x := Nat.mod_lt a (show 0 < q by omega)
  have y := Nat.mod_lt b (show 0 < q by omega)
  rw [Nat.add_mod] at h
  have z := Nat.le_of_dvd (show 0 < a%q + b%q by omega) (Nat.dvd_of_mod_eq_zero h)
  rw [Nat.mod_eq_sub_mod z, Nat.mod_eq_of_lt (by omega)] at h
  omega

theorem flip_product {q r s i : Nat} (hq : q%2 = 1) (hr : Nat.Coprime q r)
    (hs : Nat.Coprime q s) (hi : 0 < i) (h : i ≤ q/2) :
    flip q (r*s*i) % 2 = (flip q (s*i) + flip q (r*folded q (s*i))) % 2 := by
  have e : r*s*i%q = r*(s*i%q)%q := by rw [Nat.mul_mod_mod, Nat.mul_assoc]
  have hx := Nat.mod_lt (s*i) (show 0 < q by omega)
  by_cases hk : q/2 < s*i%q
  · have ne := nonzero (hr.mul_right hs) hi (by omega)
    rw [e] at ne
    have H := opposite (b := r*(q-s*i%q)) hq ne (by
      rw [← Nat.mul_add, Nat.add_sub_of_le (Nat.le_of_lt hx), Nat.mul_mod_left])
    unfold flip folded
    rw [e, ite_eq_left hk, ite_eq_left hk]
    split <;> split <;> omega
  · unfold flip folded
    rw [e, ite_eq_right hk, ite_eq_right hk]
    omega

theorem multiplicative {q r s : Nat} (hq : q%2 = 1) (hr : Nat.Coprime q r)
    (hs : Nat.Coprime q s) : sign q (r*s) = sign q r * sign q s := by
  have e := total_parity (h := q/2) (f := fun i => flip q (r*s*i))
    (g := fun i => flip q (s*i) + flip q (r*folded q (s*i)))
    (fun _ hi h => flip_product hq hr hs hi h)
  rw [total_add, permute_total hq hs (fun j => flip q (r*j)), Nat.add_comm] at e
  unfold sign flips
  rw [← Int.pow_add, power_parity, e, ← power_parity]

theorem supplement_minus {q : Nat} (hq : q % 2 = 1) :
    sign q (q-1) = (-1 : Int)^(q/2) := by
  have e : flips q (q-1) = total (q/2) (fun _ => 1) := by
    apply total_congr
    intro i hi h
    have he := Nat.mod_eq_of_lt (show i < q by omega)
    have H := opposite (a := i) (b := (q-1)*i) hq (by omega) (by
      rw [Nat.sub_mul, Nat.one_mul, Nat.add_sub_of_le (by
        have := Nat.mul_le_mul_right i (show 1 ≤ q by omega)
        omega), Nat.mul_mod_right])
    unfold flip
    rw [ite_eq_left (by omega)]
  rw [sign, e, total_const, Nat.mul_one]

-- Move a product from the modulus to the multiplier by reciprocity.
theorem half_product {q s : Nat} (hq : q%2 = 1) (hs : s%2 = 1) :
    (q*s/2)%2 = (q/2 + s/2)%2 := by
  have a : q%4 = 1 ∨ q%4 = 3 := by omega
  have b : s%4 = 1 ∨ s%4 = 3 := by omega
  have e := Nat.mul_mod q s 4
  rcases a with a | a <;> rcases b with b | b <;> rw [a, b] at e <;> omega

theorem sign_square (q r : Nat) : sign q r * sign q r = 1 := by
  unfold sign
  rw [← Int.pow_add, power_parity, show (flips q r + flips q r)%2 = 0 by omega]
  rfl

theorem swap {q r : Nat} (hq : q%2 = 1) (hr : r%2 = 1) (hc : Nat.Coprime q r) :
    sign q r = (-1 : Int)^(q/2 * (r/2)) * sign r q := by
  rw [← reciprocity hq hr hc, Int.mul_assoc, sign_square, Int.mul_one]

theorem modulus_odd {q s r : Nat} (hq : q%2 = 1) (hs : s%2 = 1) (hr : r%2 = 1)
    (hc : Nat.Coprime q r) (hd : Nat.Coprime s r) :
    sign (q*s) r = sign q r * sign s r := by
  have eq : (-1 : Int)^(q*s/2*(r/2)) =
      (-1 : Int)^(q/2*(r/2)) * (-1 : Int)^(s/2*(r/2)) := by
    rw [← Int.pow_add, ← Nat.add_mul, power_parity, power_parity ((q/2+s/2)*(r/2)),
      Nat.mul_mod, half_product hq hs, ← Nat.mul_mod]
  have hqs : (q*s)%2 = 1 := by rw [odd_mul hq, hs]
  rw [swap hqs hr (hc.mul_left hd), multiplicative hr hc.symm hd.symm, eq,
    swap hq hr hc, swap hs hr hd]
  ac_rfl

theorem sign_period {q r s : Nat} (h : r%q = s%q) : sign q r = sign q s := by
  have e : flips q r = flips q s := by
    apply total_congr
    intro i _ _
    unfold flip
    rw [Nat.mul_mod, h, ← Nat.mul_mod]
  rw [sign, sign, e]

theorem modulus_product {q s r : Nat} (hq : q%2 = 1) (hs : s%2 = 1)
    (hc : Nat.Coprime q r) (hd : Nat.Coprime s r) :
    sign (q*s) r = sign q r * sign s r := by
  rcases Nat.mod_two_eq_zero_or_one r with hr | hr
  · have h : (r+q*s)%2 = 1 := by rw [Nat.add_mod, hr, odd_mul hq, hs]
    have a : Nat.Coprime q (r+q*s) := by
      unfold Nat.Coprime
      rw [Nat.mul_comm q s, Nat.gcd_add_mul_right_right]
      exact hc
    have b : Nat.Coprime s (r+q*s) := by
      unfold Nat.Coprime
      rw [Nat.gcd_add_mul_right_right]
      exact hd
    have e := modulus_odd hq hs h a b
    rw [sign_period (Nat.add_mod_right r (q*s)),
      sign_period (Nat.add_mul_mod_self_left r q s),
      sign_period (Nat.add_mul_mod_self_right r q s)] at e
    exact e
  · exact modulus_odd hq hs hr hc hd

theorem modulus_power {q r : Nat} (hq : q%2 = 1) (hc : Nat.Coprime q r) (k : Nat) :
    sign (q^k) r = (sign q r)^k := by
  induction k with
  | zero => simp [sign, flips, total, segment]
  | succ k ih =>
    have hk : q^k%2 = 1 := by rw [Nat.pow_mod, hq, Nat.one_pow]
    rw [Nat.pow_succ, modulus_product hk hq (hc.pow_left k) hc, ih, Int.pow_succ]

-- Euler's congruence by multiplying the signed pair identities.
theorem negative_residue {q i : Nat} (hq : q%2 = 1) (hi : 0 < i) (h : i < q) :
    (q-1)*i%q = q-i := by
  have he := Nat.mod_eq_of_lt h
  have H := opposite (a := i) (b := (q-1)*i) hq (by omega) (by
    rw [Nat.sub_mul, Nat.one_mul, Nat.add_sub_of_le (by
      have := Nat.mul_le_mul_right i (show 1 ≤ q by omega)
      omega), Nat.mul_mod_right])
  omega

theorem signed_pair {q x : Nat} (hq : q%2 = 1) :
    x%q = (q-1)^(flip q x)*folded q x%q := by
  have := Nat.mod_lt x (show 0 < q by omega)
  unfold flip folded
  split
  · rw [Nat.pow_one, negative_residue hq (by omega) (by omega)]
    omega
  · rw [Nat.pow_zero, Nat.one_mul, Nat.mod_mod]

theorem signed_product {q : Nat} (hq : q%2 = 1) (r : Nat) (L : List Nat) :
    (r^L.length * L.prod)%q =
    ((q-1)^(L.map (fun i => flip q (r*i))).sum *
      (L.map (fun i => folded q (r*i))).prod)%q := by
  induction L with
  | nil => simp
  | cons i L ih =>
    simp only [List.length_cons, List.prod_cons, List.map_cons, List.sum_cons, Nat.pow_succ,
      Nat.pow_add]
    rw [show r^L.length*r*(i*L.prod) = r*i*(r^L.length*L.prod) by ac_rfl,
      Nat.mul_mul_mul_comm ((q-1)^_), Nat.mul_mod, ih, signed_pair (x := r*i) hq, ← Nat.mul_mod]

theorem product_unit {q : Nat} {L : List Nat} (h : ∀ i ∈ L, Nat.Coprime q i) :
    Nat.Coprime q L.prod := by
  induction L with
  | nil => exact Nat.coprime_one_right q
  | cons i L ih =>
    rw [List.prod_cons]
    exact (h i (by simp)).mul_right (ih (fun j hj => h j (by simp [hj])))

theorem euler_congruence {q r : Nat} (hq : q%2 = 1) (hc : Nat.Coprime q r)
    (hp : ∀ i, 0 < i → i ≤ q/2 → Nat.Coprime q i) :
    r^(q/2)%q = (q-1)^(flips q r)%q := by
  have p := signed_product hq r (segment (q/2))
  have hl : (segment (q/2)).length = q/2 := List.length_range'
  rw [hl, (pairs_permute hq hc).prod_nat, Nat.mul_comm, Nat.mul_comm ((q-1)^_)] at p
  have hp' : Nat.Coprime q (segment (q/2)).prod := by
    apply product_unit
    intro i hi
    rw [mem_segment] at hi
    exact hp i hi.1 hi.2
  have e : (segment (q/2)).prod * (r^(q/2)%q)%q =
      (segment (q/2)).prod * ((q-1)^(flips q r)%q)%q := by
    rw [Nat.mul_mod_mod, Nat.mul_mod_mod]
    exact p
  have h : 0 < q := by omega
  exact Nat.le_antisymm (cancel_mod hp' (Nat.mod_lt _ h) e) (cancel_mod hp' (Nat.mod_lt _ h) e.symm)

-- Over a prime, every nonzero representative is a unit.
def FieldUnits (q : Nat) := ∀ i, 0 < i → i < q → Nat.Coprime q i

def residues (q : Nat) := segment (q-1)

theorem mem_residues {q i : Nat} : i ∈ residues q ↔ 0 < i ∧ i < q := by
  rw [residues, mem_segment]
  omega

theorem solve_product {q r x : Nat} (hx : Nat.Coprime q x) (h : r ∈ residues q) :
    ∃ y ∈ residues q, x*y%q = r := by
  let L := residues q
  let f := fun y => x*y%q
  have hd : L.Nodup := List.nodup_range'
  have hm := nodup_map_on L f hd (by
    intro i hi j hj e
    exact Nat.le_antisymm (cancel_mod hx (mem_residues.mp hi).2 e)
      (cancel_mod hx (mem_residues.mp hj).2 e.symm))
  have hs : L.map f ⊆ L := by
    intro b hb
    obtain ⟨i, hi, rfl⟩ := List.mem_map.mp hb
    obtain ⟨a, b⟩ := mem_residues.mp hi
    exact mem_residues.mpr ⟨Nat.pos_of_ne_zero (nonzero hx a b), Nat.mod_lt _ (by omega)⟩
  apply (List.mem_map (f := f) (l := L)).mp
  apply Classical.byContradiction
  intro hn
  have bound := (List.nodup_cons.mpr ⟨hn, hm⟩).length_le_of_subset (List.cons_subset.mpr ⟨h, hs⟩)
  simp [L] at bound
  omega

theorem cancel_residues {q x i j : Nat} (hp : FieldUnits q) (hx : x ∈ residues q)
    (hi : i ∈ residues q) (hj : j ∈ residues q) (e : x*i%q = x*j%q) : i = j := by
  have hc := hp x (mem_residues.mp hx).1 (mem_residues.mp hx).2
  exact Nat.le_antisymm (cancel_mod hc (mem_residues.mp hi).2 e)
    (cancel_mod hc (mem_residues.mp hj).2 e.symm)

theorem paired_product {q r n : Nat} (hp : FieldUnits q) (L : List Nat)
    (hl : L.length = 2*n) (hd : L.Nodup) (hs : L ⊆ residues q)
    (pair : ∀ i ∈ L, ∃ j ∈ L, j ≠ i ∧ i*j%q = r) :
    L.prod%q = r^n%q := by
  induction n generalizing L with
  | zero =>
    have : L = [] := List.eq_nil_of_length_eq_zero (by omega)
    simp [this]
  | succ n ih =>
    cases L with
    | nil => simp at hl
    | cons x L =>
      obtain ⟨y, hy, hyx, e⟩ := pair x (by simp)
      have hy' : y ∈ L := (List.mem_cons.mp hy).resolve_left hyx
      rw [List.nodup_cons] at hd
      have sub : L.erase y ⊆ residues q := fun _ h =>
        hs (List.mem_cons.mpr (.inr (List.mem_of_mem_erase h)))
      have len : (L.erase y).length = 2*n := by
        rw [List.length_erase_of_mem hy']
        rw [List.length_cons] at hl
        omega
      have ih' := ih (L.erase y) len (hd.2.erase y) sub (by
        intro i hi
        have hi' := List.mem_of_mem_erase hi
        obtain ⟨j, hj, hji, eq⟩ := pair i (List.mem_cons.mpr (.inr hi'))
        refine ⟨j, ?_, hji, eq⟩
        have ax : x ∈ residues q := hs (by simp)
        have ay := hs hy
        have ai := sub hi
        have jx : j ≠ x := by
          intro h
          subst j
          rw [Nat.mul_comm] at eq
          exact (hd.2.mem_erase_iff.mp hi).1 (cancel_residues hp ax ai ay (eq.trans e.symm))
        have jy : j ≠ y := by
          intro h
          subst j
          rw [Nat.mul_comm] at eq e
          have := cancel_residues hp ay ai ax (eq.trans e.symm)
          exact hd.1 (this ▸ hi')
        exact (List.mem_erase_of_ne jy).mpr ((List.mem_cons.mp hj).resolve_left jx))
      rw [List.prod_cons, (List.perm_cons_erase hy').prod_nat, List.prod_cons, ← Nat.mul_assoc,
        Nat.mul_mod, e, ih', Nat.pow_succ', Nat.mul_mod_mod]

-- Boundary parity without any oddness condition on the multiplier.
theorem triangle (n : Nat) : 2 * total n (fun i => i) = n * (n+1) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [total_succ, Nat.mul_add, ih, Nat.succ_mul n (n+1+1), Nat.mul_succ n (n+1)]
    omega

theorem triangle_odd {q : Nat} (hq : q%2 = 1) :
    total (q/2) (fun i => i) = (q*q-1)/8 := by
  have h := triangle (q/2)
  rw [Nat.mul_succ] at h
  have e : q*q = (2*(q/2)+1)*(2*(q/2)+1) := by
    have := show 2*(q/2)+1 = q by omega
    rw [this]
  rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one] at e
  have a : 2*(q/2)*(2*(q/2)) = 4*((q/2)*(q/2)) := by
    rw [Nat.mul_mul_mul_comm]
  rw [a] at e
  omega

theorem total_mul (h r : Nat) : total h (fun i => r*i) = r * total h (fun i => i) := by
  induction h with
  | zero => simp [total, segment]
  | succ h ih => rw [total_succ, ih, total_succ, Nat.mul_add r (total h _) (h+1)]

theorem floor_parity_all {q r : Nat} (hq : q % 2 = 1) (hc : Nat.Coprime q r) :
    floors q r % 2 = ((r-1)*((q*q-1)/8) + flips q r) % 2 := by
  have h := total_parity (h := q/2)
    (f := fun i => flip q (r*i) + r*i) (g := fun i => r*i/q + folded q (r*i)) (by
      intro i _ _
      have hm := Nat.mod_add_div (r*i) q
      have b := odd_mul hq (r*i/q)
      have := Nat.mod_lt (r*i) (show 0 < q by omega)
      unfold flip folded
      split <;> omega)
  have hp := permute_total hq hc (fun i => i)
  rw [total_add, total_add, hp, total_mul, triangle_odd hq] at h
  unfold flips floors
  cases r with
  | zero =>
    have : q = 1 := by simpa [Nat.Coprime] using hc
    subst q
    decide
  | succ r =>
    rw [Nat.succ_mul] at h
    rw [Nat.succ_sub_one]
    omega

-- Wilson's product by pairing every unit other than 1 and −1 with its inverse.
theorem square_one {q x : Nat} (hp : FieldUnits q) (hx : x ∈ residues q)
    (e : x*x%q = 1) : x = 1 ∨ x = q-1 := by
  obtain ⟨h, k⟩ := mem_residues.mp hx
  by_cases a : x = 1
  · exact .inl a
  · have hc := hp (x-1) (by omega) (by omega)
    have hmul : (x-1)*(x+1)+1 = x*x := by
      have hh := Nat.mul_le_mul_right x h
      rw [Nat.one_mul] at hh
      rw [Nat.sub_mul, Nat.one_mul, Nat.mul_succ]
      omega
    have d : q ∣ (x-1)*(x+1) := by
      have hh := Nat.mod_add_div (x*x) q
      exact ⟨x*x/q, by omega⟩
    have := Nat.le_of_dvd (show 0 < x+1 by omega) (hc.dvd_of_dvd_mul_left d)
    exact .inr (by omega)

theorem wilson {q : Nat} (hq : q%2 = 1) (h : 1 < q) (hp : FieldUnits q) :
    (residues q).prod%q = q-1 := by
  let L := ((residues q).erase 1).erase (q-1)
  have hd : (residues q).Nodup := List.nodup_range'
  have a : 1 ∈ residues q := mem_residues.mpr (by omega)
  have b : q-1 ∈ (residues q).erase 1 :=
    hd.mem_erase_iff.mpr ⟨by omega, mem_residues.mpr (by omega)⟩
  have hd' := hd.erase 1
  have hs : L ⊆ residues q := fun _ hi => List.mem_of_mem_erase (List.mem_of_mem_erase hi)
  have len : L.length = 2*(q/2 - 1) := by
    unfold L
    rw [List.length_erase_of_mem b, List.length_erase_of_mem a]
    simp only [residues, segment, List.length_range']
    omega
  have d := paired_product (r := 1) hp L len (hd'.erase _) hs (by
    intro i hi
    have ai := hs hi
    obtain ⟨ne, hi'⟩ := hd'.mem_erase_iff.mp hi
    have ne' := (hd.mem_erase_iff.mp hi').1
    obtain ⟨pos, lt⟩ := mem_residues.mp ai
    obtain ⟨j, hj, e⟩ := solve_product (hp i pos lt) a
    have nij : j ≠ i := by
      intro he
      subst j
      exact (square_one hp ai e).elim ne' ne
    have nj : j ≠ 1 := by
      intro he
      subst j
      rw [Nat.mul_one, Nat.mod_eq_of_lt lt] at e
      exact ne' e
    have nj' : j ≠ q-1 := by
      intro he
      subst j
      rw [Nat.mul_comm, negative_residue hq pos lt] at e
      omega
    exact ⟨j, hd'.mem_erase_iff.mpr ⟨nj', hd.mem_erase_iff.mpr ⟨nj, hj⟩⟩, nij, e⟩)
  rw [Nat.one_pow, Nat.mod_eq_of_lt h] at d
  rw [(List.perm_cons_erase a).prod_nat, List.prod_cons, Nat.one_mul,
    (List.perm_cons_erase b).prod_nat, List.prod_cons, Nat.mul_mod, d, Nat.mul_one,
    Nat.mod_mod, Nat.mod_eq_of_lt (by omega)]

theorem nonsquare_euler {q r : Nat} (hq : q%2 = 1) (h : 1 < q) (hp : FieldUnits q)
    (hr : r ∈ residues q) (hn : ¬∃ i : Nat, i*i%q = r) :
    r^(q/2)%q = q-1 := by
  have hl : (residues q).length = 2*(q/2) := by
    simp only [residues, segment, List.length_range']
    omega
  have e := paired_product (r := r) hp (residues q) hl List.nodup_range'
    (fun _ hx => hx) (by
      intro i hi
      obtain ⟨a, b⟩ := mem_residues.mp hi
      obtain ⟨j, hj, eq⟩ := solve_product (hp i a b) hr
      exact ⟨j, hj, fun he => hn ⟨i, he ▸ eq⟩, eq⟩)
  exact e.symm.trans (wilson hq h hp)

theorem nonsquare_sign {q r : Nat} (hq : q%2 = 1) (h : 1 < q) (hp : FieldUnits q)
    (hc : Nat.Coprime q r) (hn : ¬∃ i : Nat, i*i%q = r%q) : sign q r = -1 := by
  have hr : r%q ∈ residues q := by
    have ne := nonzero hc (i := 1) (by decide) h
    rw [Nat.mul_one] at ne
    exact mem_residues.mpr ⟨Nat.pos_of_ne_zero ne, Nat.mod_lt _ (by omega)⟩
  have e := nonsquare_euler hq h hp hr hn
  rw [← Nat.pow_mod, euler_congruence hq hc (fun i a b => hp i a (by omega))] at e
  have hm : (q-1)^2%q = 1 := by
    rw [Nat.pow_succ, Nat.pow_one, negative_residue hq (by omega) (by omega)]
    omega
  unfold sign
  rw [power_parity]
  rcases Nat.mod_two_eq_zero_or_one (flips q r) with he | he
  · have eq : flips q r = 2*(flips q r/2) := by omega
    rw [eq, Nat.pow_mul, Nat.pow_mod, hm, Nat.one_pow, Nat.mod_eq_of_lt h] at e
    omega
  · rw [he]
    rfl

theorem legendre {q r : Nat} (hq : q%2 = 1) (h : 1 < q) (hp : FieldUnits q)
    (hc : Nat.Coprime q r) : sign q r = 1 ↔ ∃ i : Nat, i*i%q = r%q := by
  constructor
  · intro hs
    apply Classical.byContradiction
    intro hn
    have := nonsquare_sign hq h hp hc hn
    omega
  · rintro ⟨i, hi⟩
    have ne := nonzero hc (i := 1) (by decide) h
    rw [Nat.mul_one] at ne
    have hn : i%q ≠ 0 := by
      intro he
      rw [Nat.mul_mod, he, Nat.zero_mul, Nat.zero_mod] at hi
      exact ne hi.symm
    have hu := hp (i%q) (Nat.pos_of_ne_zero hn) (Nat.mod_lt i (by omega))
    rw [Nat.mul_mod] at hi
    rw [sign_period hi.symm, multiplicative hq hu hu, sign_square]

theorem floor_sign {q r : Nat} (hq : q % 2 = 1) (hc : Nat.Coprime q r) :
    (-1 : Int)^(floors q r) = (-1 : Int)^((r-1)*((q*q-1)/8)) * sign q r := by
  rw [sign, ← Int.pow_add, power_parity, floor_parity_all hq hc, ← power_parity]

#print axioms mem_segment
#print axioms total_succ
#print axioms total_congr
#print axioms total_parity
#print axioms total_add
#print axioms total_const
#print axioms transpose
#print axioms cut
#print axioms nonzero
#print axioms folded_mem
#print axioms cancel_mod
#print axioms folded_injective
#print axioms nodup_map_on
#print axioms pairs_permute
#print axioms permute_total
#print axioms odd_mul
#print axioms local_parity
#print axioms floor_parity
#print axioms floor_bound
#print axioms row_count
#print axioms opposite_cells
#print axioms rectangle
#print axioms power_parity
#print axioms reciprocity
#print axioms two_count
#print axioms supplement_two
#print axioms examples
#print axioms opposite
#print axioms flip_product
#print axioms multiplicative
#print axioms supplement_minus
#print axioms half_product
#print axioms sign_square
#print axioms swap
#print axioms modulus_odd
#print axioms sign_period
#print axioms modulus_product
#print axioms modulus_power
#print axioms negative_residue
#print axioms signed_pair
#print axioms signed_product
#print axioms product_unit
#print axioms euler_congruence
#print axioms mem_residues
#print axioms solve_product
#print axioms cancel_residues
#print axioms paired_product
#print axioms triangle
#print axioms triangle_odd
#print axioms total_mul
#print axioms floor_parity_all
#print axioms square_one
#print axioms wilson
#print axioms nonsquare_euler
#print axioms nonsquare_sign
#print axioms legendre
#print axioms floor_sign

end Primorial.Reciprocity
