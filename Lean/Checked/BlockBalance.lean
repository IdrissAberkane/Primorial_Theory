import Std

/-! CH08. A block of budgets uses integral carries. The two populations of
period-box representatives can have different high-order correlations.
Low-order marginal identities suffice for every aligned block. -/
namespace Primorial.BlockBalance
variable {α : Type}

def total (f : α → Int) : List α → Int
  | [] => 0
  | x :: xs => f x + total f xs

def mono (x : α) : List (α → Int) → Int
  | [] => 1
  | g :: gs => g x * mono x gs

def Match (L R : List α) (S : (α → Int) → Prop) (d : Nat) : Prop :=
  ∀ gs : List (α → Int), gs.length ≤ d → (∀ g ∈ gs, S g) →
  total (fun x => mono x gs) L = total (fun x => mono x gs) R

theorem distribute (f g : α → Int) (rows : List α) :
    total (fun x => f x + g x) rows = total f rows + total g rows := by
  induction rows with
  | nil => simp [total]
  | cons _ _ ih => rw [total, total, total, ih]; omega

theorem scale (a : Int) (f : α → Int) (rows : List α) :
    total (fun x => a * f x) rows = a * total f rows := by
  induction rows with
  | nil => simp [total]
  | cons _ _ ih => rw [total, total, ih, Int.mul_add]

theorem total_congr {f g : α → Int} (h : ∀ x, f x = g x) (rows : List α) :
    total f rows = total g rows := by rw [funext h]

theorem zero_total (L : List α) : total (fun _ => 0) L = 0 := by
  induction L with
  | nil => rfl
  | cons _ _ ih => rw [total, ih, Int.zero_add]

theorem linear_step (L R : List α) (F : α → Int)
    (gs : List (α → Int))
    (h : ∀ g ∈ gs, total (fun x => g x * F x) L = total (fun x => g x * F x) R) :
    total (fun x => total (fun g => g x) gs * F x) L =
    total (fun x => total (fun g => g x) gs * F x) R := by
  induction gs with
  | nil => simp only [total, Int.zero_mul, zero_total]
  | cons g gs ih =>
    simp only [total, Int.add_mul, distribute]
    rw [h g (by simp), ih (fun i hi => h i (by simp [hi]))]

def factors (z : α → Int) (x : α) : List Int → Int
  | [] => 1
  | a :: as => (a + z x) * factors z x as

theorem affine_products {L R : List α} {S : (α → Int) → Prop} {d : Nat}
    (marg : Match L R S d) (gs : List (α → Int)) (hs : ∀ g ∈ gs, S g)
    (z : α → Int) (hz : ∀ x, z x = total (fun g => g x) gs)
    (cs : List Int) (ts : List (α → Int)) (ht : ∀ t ∈ ts, S t)
    (hd : cs.length + ts.length ≤ d) :
    total (fun x => factors z x cs * mono x ts) L =
    total (fun x => factors z x cs * mono x ts) R := by
  induction cs generalizing ts with
  | nil => simpa [factors] using marg ts (by simpa using hd) ht
  | cons a cs ih =>
    simp only [List.length_cons] at hd
    let F (x : α) := factors z x cs * mono x ts
    have hF : total F L = total F R := ih ts ht (by omega)
    have hG (g : α → Int) (hg : g ∈ gs) :
        total (fun x => g x * F x) L = total (fun x => g x * F x) R := by
      have h := ih (g :: ts) (by simp [hs g hg]; exact ht) (by simp; omega)
      simpa only [mono, F, Int.mul_left_comm, Int.mul_assoc, Int.mul_comm] using h
    have hZ : total (fun x => z x * F x) L = total (fun x => z x * F x) R := by
      rw [funext hz]; exact linear_step L R F gs hG
    have eq (x : α) : factors z x (a :: cs) * mono x ts = a * F x + z x * F x := by
      simp only [factors, F, Int.add_mul, Int.mul_assoc]
    rw [total_congr eq, total_congr eq R, distribute, distribute, scale, scale, hF, hZ]

/-- For a row x the signed linear form is r minus the sum of its waits,
hence minus P times the carry. The factors clear the denominators of the
stars-and-bars lift polynomial at the chosen block number. -/
theorem aligned {L R : List α} {S : (α → Int) → Prop} {d : Nat}
    (marg : Match L R S d) (gs : List (α → Int)) (hs : ∀ g ∈ gs, S g)
    (P h : Int) (carry : α → Int)
    (hc : ∀ x, -(P * carry x) = total (fun g => g x) gs) :
    let cs := (List.range d).map (fun (j : Nat) => P * (h + j + 1))
    let lift := fun x => factors (fun y => -(P * carry y)) x cs
    total lift L = total lift R := by
  intro cs lift
  simpa only [mono, Int.mul_one, lift] using
    affine_products marg gs hs _ hc cs [] (by simp) (by simp [cs])

theorem block_index (P h w : Nat) (r : Nat) (hp : r < P) :
    (P*w+r)/P = w ∧ (P*w+r < P*(h+1) ↔ w ≤ h) := by
  have pos : 0 < P := by omega
  constructor
  · rw [Nat.add_comm, Nat.add_mul_div_left _ _ pos, Nat.div_eq_of_lt hp, Nat.zero_add]
  · constructor
    · intro he
      apply Decidable.byContradiction
      intro hb
      have hh := Nat.mul_le_mul_left P (show h+1 ≤ w by omega)
      omega
    · intro he
      have hh := Nat.mul_le_mul_left P he
      rw [Nat.mul_add, Nat.mul_one]
      omega

theorem empty_lift (P h w d : Nat) (hw : h < w) (hd : w ≤ d) :
    ∃ j : Nat, j < d ∧ (P : Int) * ((h : Int) + j + 1) + -(P * (w : Int)) = 0 := by
  refine ⟨w-h-1, by omega, ?_⟩
  have h' : (h : Int) + ↑(w-h-1) + 1 = w := by omega
  rw [h', Int.add_right_neg]

theorem last_cell (cost fixed displacement slack : Nat)
    (h : fixed ≤ cost) (hu : cost ≤ fixed + displacement) :
    (fixed + displacement ≤ slack → cost ≤ slack) ∧
    (cost ≤ slack → fixed ≤ slack) := by omega

theorem phase_index {P i j a b : Nat} (hi : i < P) (hj : j < P)
    (h : i + a*P = j + b*P) : i = j ∧ a = b := by
  have e := congrArg (fun z => z % P) h
  simp only [Nat.add_mul_mod_self_right, Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj] at e
  subst j
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_right (by omega : 0 < P) (Nat.add_left_cancel h)⟩

/-- At fixed budget residue the common factors of two adjacent lift
polynomials have degree m−2. Their sums agree by the two-free-wait test. -/
theorem periodic_gap {L R : List α} {S : (α → Int) → Prop} {d : Nat}
    (marg : Match L R S d) (gs : List (α → Int)) (hs : ∀ g ∈ gs, S g)
    (z : α → Int) (hz : ∀ x, z x = total (fun g => g x) gs)
    (a b : Int) (cs : List Int) (hd : cs.length ≤ d) :
    total (fun x => factors z x (b :: cs)) L - total (fun x => factors z x (b :: cs)) R =
    total (fun x => factors z x (a :: cs)) L - total (fun x => factors z x (a :: cs)) R := by
  have he : total (fun x => factors z x cs) L = total (fun x => factors z x cs) R := by
    simpa only [mono, Int.mul_one] using affine_products marg gs hs z hz cs [] (by simp) hd
  simp only [factors, Int.add_mul, distribute, scale, he]
  omega

theorem ratio_gap (u v L H : Nat) (hl : L ≤ u) (hh : v ≤ H) (hv : u < v) :
    0 < H - L ∧ L * v ≤ H * u := by
  exact ⟨by omega, by rw [Nat.mul_comm H u]; exact Nat.mul_le_mul hl hh⟩

#print axioms periodic_gap

#print axioms affine_products
#print axioms aligned
#print axioms empty_lift
#print axioms phase_index
end Primorial.BlockBalance

#print axioms Primorial.BlockBalance.last_cell
