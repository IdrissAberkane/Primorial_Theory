import Std

/-! Prime trials and distinct witnesses in Chapter 25, Part VI. -/
namespace Primorial.PrimeWitnesses

theorem smallTerms :
    let step := fun (s : Nat × Nat) (_ : Nat) => (s.2,s.1+s.2)
    let f := fun n => ((List.range n).foldl step (0,1)).1
    ((List.range' 1 6).map f) = [1,1,2,3,5,8] ∧
    2^2-1 = 3 ∧ 2^3-1 = 7 := by decide

theorem compositeIndex (a b : Nat) (ha : 2 ≤ a) (hb : 2 ≤ b)
    (h : 4 < a*b) : ∃ d, 3 ≤ d ∧ d < a*b ∧ d ∣ a*b := by
  by_cases u : 3 ≤ a
  · have := Nat.mul_le_mul_left a hb
    exact ⟨a,u,by omega,Nat.dvd_mul_right _ _⟩
  · have : a = 2 := by omega
    subst a
    exact ⟨b,by omega,by omega,Nat.dvd_mul_left _ _⟩

theorem properWitness (U d : Nat) (hd : 1 < d) (hu : d < U)
    (h : d ∣ U) : ∃ a b, 1 < a ∧ 1 < b ∧ U = a*b := by
  obtain ⟨k,rfl⟩ := h
  refine ⟨d,k,hd,?_,rfl⟩
  by_cases x : 1 < k
  · exact x
  have := Nat.mul_le_mul_left d (show k ≤ 1 by omega)
  omega

theorem plusFloor (h k R : Nat) (hh : 0 < h) (hr : 0 < R) :
    k ≤ (R-1)/h ↔ h*k+1 ≤ R := by
  rw [Nat.le_div_iff_mul_le hh, Nat.mul_comm k]
  omega

theorem minusFloor (h k R : Nat) (hh : 0 < h) :
    k ≤ (R+1)/h ↔ h*k-1 ≤ R := by
  rw [Nat.le_div_iff_mul_le hh, Nat.mul_comm k]
  omega

theorem splitSign (p m : Nat) (hp : Nat.Coprime 2 p)
    (he : 2 ∣ m) (hm : p ∣ m) : 2*p ∣ m :=
  hp.mul_dvd_of_dvd_of_dvd he hm

theorem fibExamples :
    let step := fun (s : Nat × Nat) (_ : Nat) => (s.2,s.1+s.2)
    let f := fun n => ((List.range n).foldl step (0,1)).1
    f 19 = 37*113 ∧ f 31 = 557*2417 ∧ f 37 = 73*149*2221 :=
  by decide +kernel

theorem productSigns (h k j e f : Int) :
    (h*k+e)*(h*j+f) = e*f+h*(k*f+(h*k+e)*j) := by grind

theorem mTrials :
    45^2 ≤ 2^11-1 ∧ 46^2 > 2^11-1 ∧ (45-1)/22 = 2 ∧
    90^2 ≤ 2^13-1 ∧ 91^2 > 2^13-1 ∧ (90-1)/26 = 3 ∧
    23*89 = 2047 ∧ (List.range' 2 89).all
      (fun a => 8191%a != 0) = true := by decide +kernel

theorem cofactorFace :
    let js := fun a k T => (List.range' k 21).filter fun j =>
      (k+a*j)%21 == T%21
    js 23 1 93 = [4] ∧ (93-1)/23 = 4 ∧
    js 53 2 315 = [17] ∧ (315-2)/53 = 5 ∧
    js 79 3 315 = [9] ∧ (315-3)/79 = 3 := by decide +kernel

theorem mFilter :
    [53,79].filter (fun a => a%8 == 1 || a%8 == 7) = [79] ∧
    23%8 = 7 ∧ 89%8 = 1 := by decide

theorem fibFilter :
    let cells := [(19,37),(19,113),(31,557),(31,2417),
                  (37,73),(37,149),(37,2221)]
    cells.all (fun (p,a) => a%4 == 1 &&
      ((a%(2*p) == 1 && (a%5 == 1 || a%5 == 4)) ||
       (a%(2*p) == 2*p-1 && (a%5 == 2 || a%5 == 3)))) = true :=
  by decide

theorem sumSquares {R : Type} [Lean.Grind.CommRing R]
    (a b c : R) (h : a^2+b^2 = 0) (u : b*c = 1) :
    (a*c)^2 = -1 := by
  calc
    _ = (a^2+b^2)*c^2-(b*c)^2 := by grind
    _ = _ := by rw [h,u]; grind

theorem cyclotomic {R : Type} [Lean.Grind.CommRing R] (x : R) :
    (x-1)*(x^4+x^3+x^2+x+1) = x^5-1 := by grind

theorem twoMeans :
    (2:Rat)/45360 = 1/22680 ∧ (8:Rat)/87816960 = 1/10977120 ∧
    1-(1-(1:Rat)/53)*(1-1/79) = 131/4187 := by decide +kernel

theorem phaseUnique (q h N t u : Nat) (hc : q.Coprime h)
    (ht : q ∣ N+h*t) (hu : q ∣ N+h*u) : q ∣ t-u := by
  apply hc.dvd_of_dvd_mul_left
  rw [Nat.mul_sub, ← Nat.add_sub_add_left N]
  exact Nat.dvd_sub ht hu

theorem countExcess (H L K : Rat) (hh : 1 ≤ H) (hk : 0 < K) :
    (1-L)/K ≤ H/K-L/K := by
  apply Rat.le_of_mul_le_mul_right _ hk
  rw [show (H/K-L/K)*K = H/K*K-L/K*K by grind,
      Rat.div_mul_cancel (Rat.ne_of_gt hk),
      Rat.div_mul_cancel (Rat.ne_of_gt hk),
      Rat.div_mul_cancel (Rat.ne_of_gt hk)]
  grind

theorem hitBounds (s : List Rat)
    (h : ∀ x ∈ s, 0 ≤ x ∧ x ≤ 1) :
    let a := 1-(s.map (1-·)).prod
    0 ≤ a ∧ a ≤ s.sum ∧ 2*s.sum-s.sum^2 ≤ 2*a := by
  induction s with
  | nil => simp; grind
  | cons x s ih =>
    obtain ⟨lo,hi⟩ := h x (by simp)
    obtain ⟨ha,hb,hc⟩ := ih (fun y hy => h y (by simp [hy]))
    have := Rat.mul_nonneg lo ha
    have := Rat.mul_nonneg (show 0 ≤ 1-x by grind) ha
    have := Rat.mul_le_mul_of_nonneg_left hb lo
    have := Rat.mul_nonneg lo lo
    simp only [List.map_cons,List.prod_cons,List.sum_cons]
    grind

theorem shellSize (p J k : Nat) (hp : 0 < p) (hj : 0 < J)
    (hk : J ≤ k) : p*J ≤ 2*p*k-1 := by
  have := Nat.mul_le_mul_left p hk
  have := Nat.mul_pos hp hj
  rw [Nat.mul_assoc]
  omega

theorem dyadicCost (C J p L : Rat) (hj : 0 < J) (hp : 0 < p)
    (hl : 0 < L) : C*J/L/(p*J) = C/(p*L) := by
  have a := Rat.ne_of_gt hj
  have b := Rat.ne_of_gt hp
  have c := Rat.ne_of_gt hl
  have d := Rat.ne_of_gt (Rat.mul_pos hp hj)
  have e := Rat.ne_of_gt (Rat.mul_pos hp hl)
  have := Rat.div_mul_cancel (a := C*J/L) d
  have := Rat.div_mul_cancel (a := C*J) c
  have := Rat.div_mul_cancel (a := C) e
  grind

theorem distinctPrime (N M q : Nat) (hc : N.Coprime M)
    (hn : q ∣ N) (hm : q ∣ M) : q = 1 := by
  have h := Nat.dvd_gcd hn hm
  rwa [hc.gcd_eq_one, Nat.dvd_one] at h

theorem sharedPhases :
    let hits := fun N p q => (List.range q).filter fun t =>
      (N+2*p*t)%q == 0
    hits 514229 29 59 = [44] ∧ hits 514229 29 173 = [127] ∧
    hits 433494437 43 173 = [66] ∧ hits 433494437 43 257 = [168] :=
  by decide +kernel

theorem matchingCount :
    let count := fun z => if z == 66 then 257
      else if z == 127 then 59 else 1
    ((List.range 173).map count).sum = 487 ∧
    59*173*257 = 2623199 := by decide +kernel

theorem twoRowSum (a b c d : Rat) :
    a*c+a*d+b*d+b*c = (a+b)*(c+d) := by grind

theorem sharedSquare :
    let hit := fun p q t => (p^2+t)%q == 0
    let a := hit 5 3
    let b := hit 5 5
    let c := hit 7 3
    let d := hit 7 7
    ((List.range 105).countP fun t =>
      (a t || b t) && (c t || d t)) = 37 ∧
    ((List.range 105).countP fun t =>
      (a t && d t) || (b t && c t) || (b t && d t)) = 13 :=
  by decide +kernel

theorem privateProduct (s : List (Rat × Rat))
    (h : ∀ z ∈ s, 0 ≤ z.1 ∧ z.1 ≤ z.2) :
    0 ≤ (s.map Prod.fst).prod ∧
    (s.map Prod.fst).prod ≤ (s.map Prod.snd).prod := by
  induction s with
  | nil => simp; decide +kernel
  | cons z s ih =>
    obtain ⟨ha,hb⟩ := h z (by simp)
    obtain ⟨hc,hd⟩ := ih (fun y hy => h y (by simp [hy]))
    simp only [List.map_cons,List.prod_cons]
    exact ⟨Rat.mul_nonneg ha hc,
      Rat.le_trans (Rat.mul_le_mul_of_nonneg_right hb hc)
        (Rat.mul_le_mul_of_nonneg_left hd (Rat.le_trans ha hb))⟩

theorem determinant (q p r N M t : Int) (hp : q ∣ N+2*p*t)
    (hr : q ∣ M+2*r*t) : q ∣ r*N-p*M := by
  rw [show r*N-p*M = r*(N+2*p*t)-p*(M+2*r*t) by grind]
  exact Int.dvd_sub (Int.dvd_mul_of_dvd_right hp)
    (Int.dvd_mul_of_dvd_right hr)

theorem conditionInflation (q m : Rat) (hm : m < q) :
    q/(q-m) = 1+m/(q-m) := by
  have h : q-m ≠ 0 := by grind
  have := Rat.div_mul_cancel (a := q) h
  have := Rat.div_mul_cancel (a := m) h
  grind

theorem ratioGrowth (p N M : Nat) (hp : 2 < p)
    (hn : 0 < N) (h : 3*N ≤ 2*M) : (p+1)*N < p*M := by
  have := Nat.mul_le_mul_left p h
  have := Nat.mul_lt_mul_of_pos_right hp hn
  grind

theorem twoSigns (s : List Rat) :
    (s.map (2*·)).prod = 2^s.length*s.prod := by
  induction s with
  | nil => simp
  | cons a s ih =>
    rw [List.map_cons, List.prod_cons, ih, List.length_cons,
        Rat.pow_succ, List.prod_cons]
    grind

theorem squareGcd (m n : Nat) :
    Nat.gcd (m^2) (n^2) = (Nat.gcd m n)^2 :=
  Nat.pow_gcd_pow

theorem squareHit (p t : Nat) : p ∣ p^2+t ↔ p ∣ t := by
  rw [Nat.pow_two]
  exact Nat.dvd_add_right (Nat.dvd_mul_right p p)

theorem squareRows :
    let ts := (List.range 385).filter fun t =>
      [5,7,11].all fun p => (p^2+t)%p == 0
    ts = [0] := by decide +kernel

theorem blockProduct (a b : List Nat) :
    (a++b).prod = a.prod*b.prod := List.prod_append

theorem toyGcd :
    Nat.gcd (73^2 * 41 * 11) (73^2 * 113^2 * 13) = 73^2 :=
  by decide

theorem productLoss (s : List (Rat × Rat))
    (h : ∀ z ∈ s, 0 ≤ z.1 ∧ z.1 ≤ z.2 ∧ z.2 ≤ 1) :
    let a := (s.map Prod.fst).prod
    let b := (s.map Prod.snd).prod
    0 ≤ a ∧ a ≤ b ∧ b ≤ 1 ∧
      b-a ≤ (s.map (fun z => z.2-z.1)).sum := by
  induction s with
  | nil => simp; decide +kernel
  | cons z s ih =>
    obtain ⟨hu,hv,hw⟩ := h z (by simp)
    obtain ⟨ha,hb,hc,hd⟩ := ih (fun y hy => h y (by simp [hy]))
    have := Rat.mul_nonneg hu ha
    have := Rat.mul_le_mul_of_nonneg_right hv ha
    have := Rat.mul_le_mul_of_nonneg_left hb (Rat.le_trans hu hv)
    have := Rat.mul_le_mul_of_nonneg_right hw (Rat.le_trans ha hb)
    have := Rat.mul_le_mul_of_nonneg_left (Rat.le_trans hb hc)
      (show 0 ≤ z.2-z.1 by grind)
    have := Rat.mul_le_mul_of_nonneg_right hw
      (show 0 ≤ (s.map Prod.snd).prod-(s.map Prod.fst).prod by grind)
    simp only [List.map_cons,List.prod_cons,List.sum_cons]
    grind

end Primorial.PrimeWitnesses
#print axioms Primorial.PrimeWitnesses.smallTerms
#print axioms Primorial.PrimeWitnesses.compositeIndex
#print axioms Primorial.PrimeWitnesses.properWitness
#print axioms Primorial.PrimeWitnesses.plusFloor
#print axioms Primorial.PrimeWitnesses.minusFloor
#print axioms Primorial.PrimeWitnesses.splitSign
#print axioms Primorial.PrimeWitnesses.fibExamples
#print axioms Primorial.PrimeWitnesses.productSigns
#print axioms Primorial.PrimeWitnesses.mTrials
#print axioms Primorial.PrimeWitnesses.cofactorFace
#print axioms Primorial.PrimeWitnesses.mFilter
#print axioms Primorial.PrimeWitnesses.fibFilter
#print axioms Primorial.PrimeWitnesses.sumSquares
#print axioms Primorial.PrimeWitnesses.cyclotomic
#print axioms Primorial.PrimeWitnesses.twoMeans
#print axioms Primorial.PrimeWitnesses.phaseUnique
#print axioms Primorial.PrimeWitnesses.countExcess
#print axioms Primorial.PrimeWitnesses.hitBounds
#print axioms Primorial.PrimeWitnesses.shellSize
#print axioms Primorial.PrimeWitnesses.dyadicCost
#print axioms Primorial.PrimeWitnesses.distinctPrime
#print axioms Primorial.PrimeWitnesses.sharedPhases
#print axioms Primorial.PrimeWitnesses.matchingCount
#print axioms Primorial.PrimeWitnesses.twoRowSum
#print axioms Primorial.PrimeWitnesses.sharedSquare
#print axioms Primorial.PrimeWitnesses.privateProduct
#print axioms Primorial.PrimeWitnesses.determinant
#print axioms Primorial.PrimeWitnesses.conditionInflation
#print axioms Primorial.PrimeWitnesses.ratioGrowth
#print axioms Primorial.PrimeWitnesses.twoSigns
#print axioms Primorial.PrimeWitnesses.squareGcd
#print axioms Primorial.PrimeWitnesses.squareHit
#print axioms Primorial.PrimeWitnesses.squareRows
#print axioms Primorial.PrimeWitnesses.blockProduct
#print axioms Primorial.PrimeWitnesses.toyGcd
#print axioms Primorial.PrimeWitnesses.productLoss
