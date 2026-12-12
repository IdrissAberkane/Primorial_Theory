import Std

/-!
CH04. Multiplicative orders at arbitrary prime-power precision.
A return is an exact equality a^n = 1 + m*k. Precision starts at p for
odd p and at 4 for the binary tower. Natural subtraction truncates at zero.
-/

namespace Primorial.Orders

def Hit (a m n : Nat) : Prop := ∃ k : Nat, a^n = 1 + m*k

def Order (a m d : Nat) : Prop := 0 < d ∧ ∀ n : Nat, Hit a m n ↔ d ∣ n

/-- At a prime p, s is the exact valuation of x-1. -/
def Exact (x p s : Nat) : Prop := ∃ u : Nat, x = 1 + p^s*u ∧ p.Coprime u

theorem hit_mod (a m n : Nat) (hm : 1 < m) : Hit a m n ↔ a^n % m = 1 := by
  constructor
  · rintro ⟨k,hk⟩
    rw [hk, Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt hm]
  · intro h
    exact ⟨a^n/m, by rw [← h, Nat.mod_add_div]⟩

theorem hit_weaken (a m M n : Nat) (hm : m ∣ M) (h : Hit a M n) : Hit a m n := by
  obtain ⟨k,hk⟩ := h
  obtain ⟨c,rfl⟩ := hm
  exact ⟨c*k, by rw [hk, Nat.mul_assoc]⟩

theorem hit_mul (a m d c : Nat) (h : Hit a m d) : Hit a m (d*c) := by
  obtain ⟨k,hk⟩ := h
  induction c with
  | zero => exact ⟨0, by simp⟩
  | succ c ih =>
    obtain ⟨z,hz⟩ := ih
    refine ⟨k+z+m*z*k, ?_⟩
    rw [Nat.mul_succ, Nat.pow_add, hz, hk]
    grind

/-- A finite certificate of minimality determines the complete return set. -/
theorem of_minimal (a m d : Nat) (hm : 1 < m) (hd : 0 < d)
    (h : a^d % m = 1) (hmin : ∀ i : Fin d, 0 < i.val → a^i.val % m ≠ 1) :
    Order a m d := by
  have hd' := (hit_mod a m d hm).mpr h
  refine ⟨hd, fun n => ⟨?_,?_⟩⟩
  · intro hn
    have hc := (hit_mod a m (d*(n/d)) hm).mp (hit_mul a m d (n/d) hd')
    have hn' := (hit_mod a m n hm).mp hn
    rw [← Nat.mod_add_div n d, Nat.pow_add, Nat.mul_mod, hc, Nat.mul_one, Nat.mod_mod] at hn'
    apply Nat.dvd_of_mod_eq_zero
    by_cases hz : n%d = 0
    · exact hz
    · exact False.elim (hmin ⟨n%d, Nat.mod_lt n hd⟩ (Nat.pos_of_ne_zero hz) hn')
  · rintro ⟨c,rfl⟩
    exact hit_mul a m d c hd'

def tri : Nat → Nat
  | 0 => 0
  | n+1 => tri n + n

theorem tri_odd (c : Nat) : tri (2*c+1) = (2*c+1)*c := by
  induction c with
  | zero => rfl
  | succ c ih =>
    rw [show 2*c.succ+1 = (2*c+1)+1+1 by omega, tri, tri, ih]
    grind

/-- A quadratic expansion with an exact natural cubic remainder. -/
theorem expansion (t n : Nat) :
    ∃ z : Nat, (1+t)^n = 1 + n*t + tri n*t^2 + z*t^3 := by
  induction n with
  | zero => exact ⟨0, by simp [tri]⟩
  | succ n ih =>
    obtain ⟨z,hz⟩ := ih
    refine ⟨z + tri n + z*t, ?_⟩
    rw [Nat.pow_succ, hz, tri]
    grind

theorem unit_shift (p u k : Nat) (hu : p.Coprime u) : p.Coprime (u+p*k) := by
  unfold Nat.Coprime at *
  rw [Nat.gcd_rec, Nat.add_mul_mod_self_left, ← Nat.gcd_rec]
  exact hu

theorem odd_step (x p s : Nat) (hp : p%2 = 1) (hs : 1 ≤ s) (he : Exact x p s) :
    Exact (x^p) p (s+1) := by
  obtain ⟨u,hx,hu⟩ := he
  obtain ⟨g,hg⟩ := (show p ∣ p^s by
    simpa using Nat.pow_dvd_pow p hs)
  obtain ⟨z,hz⟩ := expansion (p^s*u) p
  have ht : tri p = p*(p/2) := by
    have h : 2*(p/2)+1 = p := by omega
    simpa only [h] using tri_odd (p/2)
  refine ⟨u + p*((p/2)*g*u^2 + z*g^2*u^3), ?_, unit_shift _ _ _ hu⟩
  rw [hx, hz, ht, Nat.pow_succ p s, hg]
  grind

/-- For doubling the exponent, divisibility by 4 starts the stable lift. -/
theorem binary_step (x s : Nat) (hs : 2 ≤ s) (he : Exact x 2 s) :
    Exact (x^2) 2 (s+1) := by
  obtain ⟨u,hx,hu⟩ := he
  obtain ⟨g,hg⟩ := (show 4 ∣ 2^s from Nat.pow_dvd_pow 2 hs)
  refine ⟨u+2*(g*u^2), ?_, unit_shift _ _ _ hu⟩
  rw [hx, Nat.pow_succ 2 s, hg]
  grind

theorem next_digit (x p s n : Nat) (hp : 0 < p) (hs : 1 ≤ s) (he : Exact x p s) :
    Hit x (p^(s+1)) n ↔ p ∣ n := by
  obtain ⟨u,hx,hu⟩ := he
  obtain ⟨g,hg⟩ := (show p ∣ p^s by simpa using Nat.pow_dvd_pow p hs)
  obtain ⟨z,hz⟩ := expansion (p^s*u) n
  have h : ∃ k : Nat, x^n = 1 + p^s*(n*u+p*k) := by
    refine ⟨tri n*g*u^2 + z*p*g^2*u^3, ?_⟩
    rw [hx, hz, hg]
    grind
  obtain ⟨k,hk⟩ := h
  constructor
  · rintro ⟨b,hb⟩
    rw [Nat.pow_succ, Nat.mul_assoc] at hb
    have heq : n*u + p*k = p*b :=
      Nat.mul_left_cancel (Nat.pow_pos hp) (Nat.add_left_cancel (hk.symm.trans hb))
    exact hu.dvd_of_dvd_mul_right
      ((Nat.dvd_add_iff_left (Nat.dvd_mul_right p k)).mpr ⟨b,heq⟩)
  · rintro ⟨c,rfl⟩
    exact ⟨c*u+k, by rw [hk, Nat.pow_succ]; grind⟩

theorem plateau (a p b s h d : Nat) (hb : b ≤ h) (hh : h ≤ s)
    (ho : Order a (p^b) d) (he : Exact (a^d) p s) : Order a (p^h) d := by
  obtain ⟨u,hu,_⟩ := he
  refine ⟨ho.1, fun n => ⟨?_,?_⟩⟩
  · intro hn
    exact (ho.2 n).mp (hit_weaken _ _ _ _ (Nat.pow_dvd_pow p hb) hn)
  · rintro ⟨c,rfl⟩
    exact hit_mul a _ d c (hit_weaken _ _ _ _ (Nat.pow_dvd_pow p hh) ⟨u,hu⟩)

theorem order_step (a p d s : Nat) (hp : 0 < p) (hs : 1 ≤ s)
    (ho : Order a (p^s) d) (he : Exact (a^d) p s) :
    Order a (p^(s+1)) (d*p) := by
  refine ⟨Nat.mul_pos ho.1 hp, fun n => ⟨?_,?_⟩⟩
  · intro hn
    obtain ⟨c,rfl⟩ := (ho.2 n).mp
      (hit_weaken _ _ _ _ (Nat.pow_dvd_pow p (by omega : s ≤ s+1)) hn)
    rw [Nat.mul_dvd_mul_iff_left ho.1, ← next_digit (a^d) p s c hp hs he]
    unfold Hit at *
    rw [Nat.pow_mul] at hn
    exact hn
  · rintro ⟨c,rfl⟩
    rw [Nat.mul_assoc]
    unfold Hit
    rw [Nat.pow_mul]
    exact (next_digit (a^d) p s (p*c) hp hs he).mpr (Nat.dvd_mul_right _ _)

/-- Start from precision b. The exact height s supplies a plateau, then each
new digit multiplies the period by p as long as exact heights lift by one. -/
theorem tower (a p b d s h : Nat) (hp : 0 < p) (hb : 1 ≤ b) (hs : b ≤ s) (hh : b ≤ h)
    (ho : Order a (p^b) d) (he : Exact (a^d) p s)
    (lift : ∀ x k, b ≤ k → Exact x p k → Exact (x^p) p (k+1)) :
    Order a (p^h) (d*p^(h-s)) := by
  by_cases hle : h ≤ s
  · rw [Nat.sub_eq_zero_of_le hle, Nat.pow_zero, Nat.mul_one]
    exact plateau a p b s h d hh hle ho he
  have H : ∀ i : Nat, Order a (p^(s+i)) (d*p^i) ∧ Exact (a^(d*p^i)) p (s+i) := by
    intro i
    induction i with
    | zero =>
      rw [Nat.pow_zero, Nat.mul_one, Nat.add_zero]
      exact ⟨plateau a p b s s d hs (Nat.le_refl _) ho he, he⟩
    | succ i ih =>
      rw [Nat.pow_succ p i, ← Nat.mul_assoc, Nat.add_succ]
      refine ⟨order_step _ _ _ _ hp (by omega) ih.1 ih.2, ?_⟩
      rw [Nat.pow_mul a (d*p^i)]
      exact lift _ _ (by omega) ih.2
  have ha := (H (h-s)).1
  rwa [show s + (h-s) = h by omega] at ha

theorem exact_bound (x p s b : Nat) (hp : 1 < p) (he : Exact x p s)
    (h : Hit x (p^b) 1) : b ≤ s := by
  by_cases hs : b ≤ s
  · exact hs
  obtain ⟨u,hx,hu⟩ := he
  obtain ⟨k,hk⟩ := hit_weaken x _ _ 1 (Nat.pow_dvd_pow p (by omega : s+1 ≤ b)) h
  rw [Nat.pow_one, hx, Nat.pow_succ, Nat.mul_assoc] at hk
  have hud : p ∣ u :=
    ⟨k, Nat.mul_left_cancel (Nat.pow_pos (by omega : 0 < p)) (Nat.add_left_cancel hk)⟩
  have := hu.eq_one_of_dvd hud
  omega

theorem odd_order (a p d s h : Nat) (hp : 1 < p) (hodd : p%2 = 1)
    (hh : 1 ≤ h) (ho : Order a p d) (he : Exact (a^d) p s) :
    Order a (p^h) (d*p^(h-s)) := by
  have base : Hit (a^d) (p^1) 1 := by
    simpa [Hit] using (ho.2 d).mpr (Nat.dvd_refl d)
  have hs := exact_bound _ _ _ _ hp he base
  apply tower a p 1 d s h (by omega) (by decide) hs hh (by simpa using ho) he
  exact fun x k => odd_step x p k hodd

theorem binary_order (a d s h : Nat) (hh : 2 ≤ h)
    (ho : Order a 4 d) (he : Exact (a^d) 2 s) :
    Order a (2^h) (d*2^(h-s)) := by
  have base : Hit (a^d) (2^2) 1 := by
    simpa [Hit] using (ho.2 d).mpr (Nat.dvd_refl d)
  have hs := exact_bound _ _ _ _ (by decide) he base
  exact tower a 2 2 d s h (by decide) (by decide) hs hh ho he binary_step

theorem binary_mod_two (a : Nat) (ha : a%2 = 1) : Order a 2 1 := by
  apply of_minimal _ _ _ (by decide) (by decide) (by simpa using ha)
  intro i hi
  omega

theorem binary_one (a s h : Nat) (ha : a%4 = 1) (hh : 2 ≤ h)
    (he : Exact a 2 s) : Order a (2^h) (2^(h-s)) := by
  have ho : Order a 4 1 := by
    apply of_minimal _ _ _ (by decide) (by decide) (by simpa using ha)
    intro i hi
    omega
  simpa using binary_order a 1 s h hh ho (by simpa using he)

theorem odd_square (a : Nat) (ha : a%2 = 1) : a^2 % 8 = 1 := by
  have h : ∀ i : Fin 8, i.val % 2 = 1 → i.val^2 % 8 = 1 := by decide
  rw [Nat.pow_mod]
  exact h ⟨a%8, Nat.mod_lt a (by decide)⟩ (by change a%8%2 = 1; omega)

theorem binary_three (a s h : Nat) (ha : a%4 = 3) (hh : 2 ≤ h)
    (he : Exact (a^2) 2 s) : 3 ≤ s ∧ Order a (2^h) (2*2^(h-s)) := by
  have ho : Order a 4 2 := by
    apply of_minimal _ _ _ (by decide) (by decide)
    · rw [Nat.pow_mod, ha]
    · intro i hi
      rw [show i.val = 1 by omega, Nat.pow_one, ha]
      decide
  have base : Hit (a^2) (2^3) 1 :=
    (hit_mod _ _ _ (by decide)).mpr (by rw [Nat.pow_one]; exact odd_square a (by omega))
  exact ⟨exact_bound _ _ _ _ (by decide) he base, binary_order _ _ _ _ hh ho he⟩

theorem two_109 : Order 2 109 36 :=
  of_minimal 2 109 36 (by decide) (by decide) (by decide) (by decide)

theorem four_109 : Order 4 109 18 :=
  of_minimal 4 109 18 (by decide) (by decide) (by decide) (by decide)

theorem three_11 : Order 3 11 5 :=
  of_minimal 3 11 5 (by decide) (by decide) (by decide) (by decide)

theorem tower_109 (h : Nat) (hh : 1 ≤ h) :
    Order 2 (109^h) (36*109^(h-1)) ∧ Order 4 (109^h) (18*109^(h-1)) := by
  have he : Exact (2^36) 109 1 := ⟨630453915, by decide, by decide⟩
  exact ⟨odd_order _ _ _ _ _ (by decide) (by decide) hh two_109 he,
    odd_order _ _ _ _ _ (by decide) (by decide) hh four_109 he⟩

theorem tower_11 (h : Nat) (hh : 1 ≤ h) : Order 3 (11^h) (5*11^(h-2)) :=
  odd_order 3 11 5 2 h (by decide) (by decide) hh three_11 ⟨2, by decide, by decide⟩

theorem three_121 : Order 3 121 5 := tower_11 2 (by decide)

theorem three_1331 : Order 3 1331 55 := tower_11 3 (by decide)

end Primorial.Orders

#print axioms Primorial.Orders.hit_mod
#print axioms Primorial.Orders.hit_weaken
#print axioms Primorial.Orders.hit_mul
#print axioms Primorial.Orders.of_minimal
#print axioms Primorial.Orders.tri_odd
#print axioms Primorial.Orders.expansion
#print axioms Primorial.Orders.unit_shift
#print axioms Primorial.Orders.odd_step
#print axioms Primorial.Orders.binary_step
#print axioms Primorial.Orders.next_digit
#print axioms Primorial.Orders.plateau
#print axioms Primorial.Orders.order_step
#print axioms Primorial.Orders.tower
#print axioms Primorial.Orders.exact_bound
#print axioms Primorial.Orders.odd_order
#print axioms Primorial.Orders.binary_order
#print axioms Primorial.Orders.binary_mod_two
#print axioms Primorial.Orders.binary_one
#print axioms Primorial.Orders.odd_square
#print axioms Primorial.Orders.binary_three
#print axioms Primorial.Orders.two_109
#print axioms Primorial.Orders.four_109
#print axioms Primorial.Orders.three_11
#print axioms Primorial.Orders.tower_109
#print axioms Primorial.Orders.tower_11
#print axioms Primorial.Orders.three_121
#print axioms Primorial.Orders.three_1331
