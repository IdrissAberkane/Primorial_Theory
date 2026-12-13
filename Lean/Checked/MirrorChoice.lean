import Std

/-! Chapter 17, Part E. Integer identities after clearing denominators. -/
namespace Primorial.MirrorChoice

theorem pooled (a b x y : Int) :
    (a*x + b*y)^2 = a^2*x^2 + b^2*y^2 + 2*a*b*(x*y) := by
  grind

theorem pair_score (q m n x y : Int) :
    (q*x-m)*(q*y-n) = q*(q*x*y-x*n-y*m)+m*n := by
  grind

theorem lift_sum (v : List Int) (q w : Int) :
    (v.map (fun x => q * v.length * x - w)).sum =
      v.length * (q * v.sum - w) := by
  suffices h : ∀ (u : List Int) (a : Int),
      (u.map (fun x => a*x-w)).sum = a*u.sum-u.length*w by
    rw [h]
    grind
  intro u a
  induction u with
  | nil => simp
  | cons x u ih =>
    simp only [List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add,
      Int.natCast_one, ih]
    grind

theorem sum_lower (v : List Int) (l : Int) (hl : ∀ x ∈ v, l ≤ x) :
    (v.length : Int)*l ≤ v.sum := by
  induction v with
  | nil => simp
  | cons a v ih =>
    simp only [List.mem_cons, forall_eq_or_imp] at hl
    have := ih hl.2
    simp only [List.sum_cons, List.length_cons, Int.natCast_add, Int.natCast_one]
    rw [Int.add_mul, Int.one_mul]
    omega

theorem one_upper (v : List Int) (l : Int) (hl : ∀ x ∈ v, l ≤ x) (x : Int)
    (hx : x ∈ v) : x + ((v.length : Int)-1)*l ≤ v.sum := by
  induction v with
  | nil => simp at hx
  | cons a v ih =>
    simp only [List.mem_cons, forall_eq_or_imp] at hl
    simp only [List.sum_cons, List.length_cons, Int.natCast_add, Int.natCast_one]
    rw [Int.add_sub_cancel]
    rcases List.mem_cons.mp hx with rfl | hv
    · have := sum_lower v l hl.2
      omega
    · have := ih hl.2 hv
      rw [Int.sub_mul, Int.one_mul] at this
      omega

theorem square_sum (v : List Int) (l u : Int) (hl : ∀ x ∈ v, l ≤ x) (hu : ∀ x ∈ v, x ≤ u) :
    (v.map (fun x => x^2)).sum ≤ (l+u)*v.sum - v.length*l*u := by
  induction v with
  | nil => simp
  | cons a v ih =>
    simp only [List.mem_cons, forall_eq_or_imp] at hl hu
    have := ih hl.2 hu.2
    have hp := Int.mul_nonneg (Int.sub_nonneg.mpr hl.1) (Int.sub_nonneg.mpr hu.1)
    simp only [List.map_cons, List.sum_cons, List.length_cons, Int.natCast_add, Int.natCast_one]
    grind

theorem weighted_drop (v : List Int) (a b : Int) (hz : v.sum = 0)
    (ha : ∀ x ∈ v, -a ≤ x) (hb : ∀ x ∈ v, x ≤ b) :
    (v.map (fun x => x^2)).sum ≤ v.length*a*b := by
  have h := square_sum v (-a) b ha hb
  rw [hz] at h
  grind

theorem branch_drop (v : List Int) (a : Int) (hz : v.sum = 0)
    (ha : ∀ x ∈ v, -a ≤ x) :
    (v.map (fun x => x^2)).sum ≤ v.length*a*(((v.length : Int)-1)*a) := by
  apply weighted_drop v a _ hz ha
  intro x hx
  have h := one_upper v (-a) ha x hx
  rw [hz, Int.mul_neg] at h
  omega

def scores : List (Int × Int × Int) :=
  [(1,-4,-19), (-1,8,-25), (1,-4,-19), (-1,-4,11), (1,8,41), (-1,-4,11)]

theorem obstruction :
    ∀ x ∈ scores, x.1 > 0 ∨ x.2.1 > 0 ∨ x.2.2 > 0 := by
  decide

theorem total_scores :
    scores.map (fun x => x.1+x.2.1+x.2.2) = [-22,-18,-22,6,50,6] := by
  decide

theorem square_penalty (q s w h : Int) :
    (q-s+w+h)*s^2 + (s-2*(w+h))*(q-s)^2 + (w+h)*(2*q-s)^2 =
      (q-s+w)*s^2 + (s-2*w)*(q-s)^2 + w*(2*q-s)^2 + 2*q^2*h := by
  grind

theorem low_penalty (q s h : Int) :
    (q-s+h)*s = (q-s)*s + h*s := by
  grind

theorem high_penalty (q s h : Int) :
    (s-q+h)*(2*q-s) = (s-q)*(2*q-s) + h*(2*q-s) := by
  grind

def overlap (q j k t : Int) : Int :=
  min (max (j-t) 0) k + min j (max (t+k-q) 0)

theorem optimal_arc (q j k t : Int)
    (hj : 0 < j) (hj' : j < q) (hk : 0 < k) (hk' : k < q) (ht : 0 ≤ t) (ht' : t < q) :
    overlap q j k t = max (j+k-q) 0 ↔
      min j (q-k) ≤ t ∧ t ≤ max j (q-k) := by
  unfold overlap
  omega

theorem joined (a b h i j : Int) :
    a+b+h*(i+j-1) - (b+h*(j-1)) = a+h*i := by
  grind

end Primorial.MirrorChoice

#print axioms Primorial.MirrorChoice.pooled
#print axioms Primorial.MirrorChoice.pair_score
#print axioms Primorial.MirrorChoice.lift_sum
#print axioms Primorial.MirrorChoice.sum_lower
#print axioms Primorial.MirrorChoice.one_upper
#print axioms Primorial.MirrorChoice.square_sum
#print axioms Primorial.MirrorChoice.weighted_drop
#print axioms Primorial.MirrorChoice.branch_drop
#print axioms Primorial.MirrorChoice.obstruction
#print axioms Primorial.MirrorChoice.total_scores
#print axioms Primorial.MirrorChoice.square_penalty
#print axioms Primorial.MirrorChoice.low_penalty
#print axioms Primorial.MirrorChoice.high_penalty
#print axioms Primorial.MirrorChoice.optimal_arc
#print axioms Primorial.MirrorChoice.joined
