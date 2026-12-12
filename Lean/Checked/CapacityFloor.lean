import Std

/-! CH10 (29)–(36). Rational algebra after the two scalar log inequalities. -/
namespace Primorial.CapacityFloor

variable {ι : Type}

def Contains (n c : ι → Rat) (b : Rat) : Prop := ∀ i, b*c i ≤ n i

theorem nested {n n' c : ι → Rat} {b : Rat}
    (h : Contains n c b) (inc : ∀ i, n i ≤ n' i) : Contains n' c b :=
  fun i => Rat.le_trans (h i) (inc i)

theorem maximal {n c : ι → Rat} {a b : Rat} (h : Contains n c b)
    (j : ι) (hc : 0 < c j) (tight : n j = a*c j) : b ≤ a := by
  have he := h j
  apply Classical.byContradiction
  intro hb
  have hh : a < b := by grind
  have ht := Rat.mul_lt_mul_of_pos_right hh hc
  grind

abbrev Rows := List (Rat × Rat)

def avg (g : Rat → Rat) : Rows → Rat
  | [] => 0
  | (w,z) :: r => w * g z + avg g r

theorem chord (g : Rat → Rat) (a b : Rat) (r : Rows)
    (h : ∀ e ∈ r, 0 ≤ e.1 ∧ g e.2 ≤ a*e.2+b) :
    avg g r ≤ a*avg id r + b*avg (fun _ => 1) r := by
  induction r with
  | nil => simp [avg] <;> grind
  | cons e r ih =>
    obtain ⟨w,z⟩ := e
    have hu := h (w,z) (by simp)
    have hw : w*g z ≤ w*(a*z+b) := Rat.mul_le_mul_of_nonneg_left hu.2 hu.1
    have ht := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
    simp only [avg,id_eq]
    grind

theorem forward (a m mi la lm g : Rat) (hi : 0 ≤ mi) (hinv : m*mi = 1)
    (hs : g ≤ a*(m-1)) (hl : la-lm ≤ a*mi-1) :
    g*mi-lm ≤ a-1-la := by
  have hw := Rat.mul_le_mul_of_nonneg_right hs hi
  have he : a*(m-1)*mi = a-a*mi := by grind
  grind

theorem reverse (a b m la lb lm g : Rat) (he : lb = la+b-a)
    (hs : g ≤ b*(1-m)) (hl : lb+lm ≤ b*m-1) :
    g+lm ≤ a-1-la := by
  grind

theorem gap_forward (a la lm u : Rat) :
    (a-1-la) - (a-u-lm) = u-1-(la-lm) := by grind

theorem gap_reverse (a b la lb lm m : Rat) (he : lb = la+b-a) :
    (a-1-la) - (b*(1-m)+lm) = b*m-1-(lb+lm) := by grind

theorem split_weights (x y a b r : Rat) (h : x*a+y*b = r) (hr : r ≠ 0) :
    (x*a)*r⁻¹ + (y*b)*r⁻¹ = 1 := by
  rw [← Rat.add_mul, h, Rat.mul_inv_cancel _ hr]

theorem mixture (x y a b u v : Rat) (h : x*a+y*b = 1) :
    x*a*u+y*b*v = v+x*a*(u-v) := by grind

theorem transfer (L a b H : Nat) (hl : L < a) (hm : a ≤ b) (hu : b < H) :
    L ≤ a-1 ∧ b+1 ≤ H ∧ a-1+(b+1) = a+b ∧ (a-1)*(b+1) < a*b := by
  have e : (a-1)*(b+1)+(b-a+1) = a*b := by
    have ha : a-1+1 = a := by omega
    have hb : b-a+a = b := by omega
    have hx : (a-1+1)*b = a*b := by rw [ha]
    rw [Nat.add_mul, Nat.one_mul] at hx
    rw [Nat.mul_add, Nat.mul_one]
    omega
  omega

theorem seven_greater_eight :
    944784^8 * 16777216^7 > 823543^8 * 19131876^7 := by decide

theorem reversed_order :
    7^3 * 54 > 8^3 * 36 := by decide

theorem trit_image :
    [0,3,6].map (fun (u : Nat) => 2*u/3%3) = [0,2,1] := by decide

theorem selected_increase :
    944784^19 * 19^(19*7) > 823543^19 * (9^19 * 3^3 * 2^16)^7 := by decide

end Primorial.CapacityFloor

#print axioms Primorial.CapacityFloor.nested
#print axioms Primorial.CapacityFloor.maximal
#print axioms Primorial.CapacityFloor.chord
#print axioms Primorial.CapacityFloor.forward
#print axioms Primorial.CapacityFloor.reverse
#print axioms Primorial.CapacityFloor.gap_forward
#print axioms Primorial.CapacityFloor.gap_reverse
#print axioms Primorial.CapacityFloor.split_weights
#print axioms Primorial.CapacityFloor.mixture
#print axioms Primorial.CapacityFloor.transfer
#print axioms Primorial.CapacityFloor.seven_greater_eight
#print axioms Primorial.CapacityFloor.reversed_order
#print axioms Primorial.CapacityFloor.trit_image
#print axioms Primorial.CapacityFloor.selected_increase
