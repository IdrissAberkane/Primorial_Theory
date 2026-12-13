import Std

/-! Chapter 13. Residual conductors, pooling and the energy of the selected ACV update. -/
namespace Primorial.StripBalance

theorem residual_order (d P R : Nat) (hd : 0 < d) (h : d ∣ P*R) :
    d / d.gcd P ∣ R := by
  have hp := Nat.gcd_pos_of_pos_left P hd
  apply (Nat.coprime_div_gcd_div_gcd hp).dvd_of_dvd_mul_left
  apply (Nat.mul_dvd_mul_iff_left hp).mp
  rw [← Nat.mul_assoc, Nat.mul_div_cancel' (Nat.gcd_dvd_left d P),
      Nat.mul_div_cancel' (Nat.gcd_dvd_right d P)]
  exact h

theorem phase_identity (a P t k e p g : Nat) (h : P = g*p) :
    k*(a+P*t)*e = k*a*e + k*p*t*(g*e) := by grind

def shift (b : Int) (f : Int → Rat) (x : Int) := f (x-b)

theorem transport_charge (f : Int → Rat) (x b k : Int) :
    shift b (shift k f) x - shift k f x = shift k (fun y => shift b f y - f y) x := by
  simp only [shift]
  rw [show x-b-k = x-k-b by omega]

theorem jacobian (P H J X : Rat) (h : J*H = P) :
    H*(J*X) = P*X := by grind

theorem phase_count :
    [1,2,3,4,6,9,12,18,36].map (fun d : Nat => d / d.gcd 6) =
    [1,1,1,2,1,3,2,3,6] := by decide

theorem overlap_pair (u v a b : Rat) :
    (u+v)*(u*a^2 + v*b^2) = (u*a+v*b)^2 + u*v*(a-b)^2 := by grind

def W (s : List (Rat × Rat)) : Rat := (s.map Prod.fst).sum
def M (s : List (Rat × Rat)) : Rat := (s.map (fun p => p.1*p.2)).sum
def E (s : List (Rat × Rat)) : Rat := (s.map (fun p => p.1*p.2^2)).sum

def pairs : List (Rat × Rat) → Rat
  | [] => 0
  | (u,a)::s => u * (s.map (fun p => p.1*(a-p.2)^2)).sum + pairs s

theorem shift_square (s : List (Rat × Rat)) (a : Rat) :
    (s.map (fun p => p.1*(a-p.2)^2)).sum = W s * a^2 - 2*a*M s + E s := by
  induction s with
  | nil => simp [W,M,E] <;> grind
  | cons p s ih =>
    simp only [W,M,E,List.map_cons,List.sum_cons] at *
    grind

theorem overlap (s : List (Rat × Rat)) :
    W s * E s = (M s)^2 + pairs s := by
  induction s with
  | nil => simp [W,M,E,pairs] <;> grind
  | cons p s ih =>
    rcases p with ⟨u,a⟩
    rw [pairs, shift_square]
    simp only [W,M,E,List.map_cons,List.sum_cons] at *
    grind

theorem pooled_example :
    W [(1/2, -1), (1, 0)] = 3/2 ∧ E [(1/2, -1), (1, 0)] = 1/2 ∧
    pairs [(1/2, -1), (1, 0)] = 1/2 ∧ (1/6:Rat)+1/12 = 1/4 := by
  decide +kernel

theorem excess (s : List (Rat × Rat)) (l : Rat) :
    M s - W s*l = (s.map (fun p => p.1*(p.2-l))).sum := by
  induction s with
  | nil => simp [W,M] <;> grind
  | cons p s ih =>
    simp only [W,M,List.map_cons,List.sum_cons] at *
    grind

theorem lower_sharp (s : List (Rat × Rat)) (l : Rat)
    (h : ∀ p ∈ s, 0 < p.1 ∧ l ≤ p.2) :
    W s*l ≤ M s ∧ (M s = W s*l ↔ ∀ p ∈ s, p.2 = l) := by
  induction s with
  | nil => simp [W,M]
  | cons p s ih =>
    have hp := h p (by simp)
    obtain ⟨hle,he⟩ := ih (fun q hq => h q (by simp [hq]))
    have h₁ := Rat.mul_le_mul_of_nonneg_left hp.2 (by exact Rat.le_of_lt hp.1)
    have h₂ : p.1*l = p.1*p.2 → p.2 = l := by
      intro hx
      apply Classical.byContradiction
      intro hn
      have hh := Rat.mul_lt_mul_of_pos_left (Rat.lt_of_le_of_ne hp.2 (Ne.symm hn)) hp.1
      grind
    change (p.1+W s)*l ≤ p.1*p.2 + M s ∧
      (p.1*p.2 + M s = (p.1+W s)*l ↔ _)
    simp only [List.forall_mem_cons]
    grind

theorem contrast_gap (l u a b g : Rat) (hl : 0 ≤ l) (hu : 0 ≤ u)
    (ha : g*l ≤ a) (hb : b ≤ g*u) : l*b ≤ u*a := by
  have := Rat.mul_le_mul_of_nonneg_left ha hu
  have := Rat.mul_le_mul_of_nonneg_left hb hl
  grind

theorem residual_example :
    [0,1,2].map (fun t : Nat => ((3*t+1)*5)%9 + ((3*t+1)*7)%9 + 2) =
    [14,5,14] := by decide

theorem triple_power (h r : Nat) (le : h ≤ r) :
    3^h * 3^(r-h) = 3^r := by rw [← Nat.pow_add, Nat.add_sub_of_le le]

theorem singular_square (h : Nat) :
    3^h*2^h = 6^h := by rw [← Nat.mul_pow]

theorem repeat_rows (n t : Nat) (a : Rat) :
    (List.replicate n ((List.replicate t a).sum)).sum = (n:Rat)*t*a := by
  have H (k : Nat) (b : Rat) : (List.replicate k b).sum = (k:Rat)*b := by
    induction k with
    | zero => simp
    | succ k h =>
      rw [List.replicate_succ, List.sum_cons, h]
      grind
  rw [H, H]
  grind

theorem block_deviation (s : List (Rat × Rat)) (m : Rat) (hm : M s = W s*m) :
    (s.map (fun p => p.1*(1-p.2)^2)).sum =
    (s.map (fun p => p.1*(m-p.2)^2)).sum + W s*(1-m)^2 := by
  rw [shift_square, shift_square, hm]
  grind

theorem between_groups (c p a b : Rat) (ha : c*a = p) (hb : (1-c)*b = 1-p) :
    c*(1-c)*(c*(1-a)^2 + (1-c)*(1-b)^2) = (p-c)^2 := by
  have h : (1-c)*(1-b) = p-c := by grind
  have h₁ : (p-c)^2 = c^2*(1-a)^2 := by grind
  have h₂ : (p-c)^2 = (1-c)^2*(1-b)^2 := by
    rw [← h]
    grind
  calc
    _ = (1-c)*(c^2*(1-a)^2) + c*((1-c)^2*(1-b)^2) := by grind
    _ = _ := by rw [← h₁, ← h₂]; grind

theorem transfer_scale (c p a g : Rat) (ha : c*a = p) :
    c*(c*(a*g-a)^2) = p^2*(g-1)^2 := by grind

def back (x : Nat) : List Nat := [((3*x+1)*14)%27, ((3*x+1)*7)%27]
def inversePair (x : Nat) := (back x).flatMap back
theorem three_blocks :
    [0,1,2].map inversePair = [[8,4,11,19], [17,22,2,1], [26,13,20,10]] := by
  decide +kernel

theorem gain_example :
    (4/9 : Rat) * (2/3) = 8/27 ∧ (2/3 : Rat)/(8/27) = 9/4 := by
  decide +kernel

end Primorial.StripBalance

#print axioms Primorial.StripBalance.residual_order
#print axioms Primorial.StripBalance.phase_identity
#print axioms Primorial.StripBalance.transport_charge
#print axioms Primorial.StripBalance.jacobian
#print axioms Primorial.StripBalance.phase_count
#print axioms Primorial.StripBalance.overlap_pair
#print axioms Primorial.StripBalance.shift_square
#print axioms Primorial.StripBalance.overlap
#print axioms Primorial.StripBalance.pooled_example
#print axioms Primorial.StripBalance.excess
#print axioms Primorial.StripBalance.lower_sharp
#print axioms Primorial.StripBalance.contrast_gap
#print axioms Primorial.StripBalance.residual_example
#print axioms Primorial.StripBalance.triple_power
#print axioms Primorial.StripBalance.singular_square
#print axioms Primorial.StripBalance.repeat_rows
#print axioms Primorial.StripBalance.block_deviation
#print axioms Primorial.StripBalance.between_groups
#print axioms Primorial.StripBalance.transfer_scale
#print axioms Primorial.StripBalance.three_blocks
#print axioms Primorial.StripBalance.gain_example
