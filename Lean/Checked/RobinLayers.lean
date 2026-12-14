import Std

/-! Exact calculations for Robin, primorial layers and projective charts. -/
namespace Primorial.RobinLayers

theorem robinRatio (S n y e : Rat) (hn : 0 < n) (hy : 0 < y) :
    S/(n*y) < e ↔ S/n < e*y := by
  rw [Rat.div_lt_iff (Rat.mul_pos hn hy), Rat.div_lt_iff hn]
  rw [Rat.mul_comm n y, Rat.mul_assoc]

theorem scoreShift (u v c : Rat) :
    u - v < c ↔ u < c + v := by grind

theorem entranceValues :
    let f := fun (q a : Nat) =>
      ((List.range (a+1)).map (fun i => q^i)).sum
    let s := fun a b => f 2 a * f 3 b * f 5 1 * f 7 1
    s 4 2 * 105 = 403*5040 ∧ s 3 3 * 21 = 80*7560 ∧
    s 5 2 * 10 = 39*10080 := by decide +kernel

theorem entranceCases :
    let ratio := fun (n : Nat) =>
      let sum := ((List.range' 1 98).map (fun d =>
        if d*d < n && n%d == 0 then d+n/d else 0)).sum
      (sum:Rat)/n
    ratio 9240 = 288/77 ∧ ratio 6300 = 806/225 ∧
    ratio 2520 = 26/7 ∧ ratio 8400 < 80/21 ∧
    ratio 7920 < 80/21 ∧ ratio 9360 < 80/21 :=
  by decide +kernel

theorem entranceOrder :
    (80:Rat)/21 < 403/105 ∧ (403:Rat)/105 < 39/10 := by
  decide +kernel

theorem entranceTaylor :
    let A := fun (x : Rat) => 1+x+x^2/2+x^3/6+
      x^4/24+x^5/120+x^6/720
    let B := fun x => A x+x^7/(5040*(1-x/8))
    let h := (7381:Rat)/2520
    B (213/100)^4 < 5016 ∧ B (2142/1000) < 852/100 ∧
    3811/1000 < 2142/10000*(A ((h-1/20)/3))^3 ∧
    (80:Rat)/21 < 3811/1000 := by decide +kernel

theorem recordTransfer (r b : Nat → Rat) (j n : Nat)
    (hj : j ≤ n) (hm : r n ≤ r j)
    (hb : ∀ i k, i ≤ k → b i ≤ b k)
    (h : r j < b j) : r n < b n := by
  have := hb j n hj
  grind

theorem primorialBudget :
    2*3*5*7 = 210 ∧ 210*48 = 10080 ∧
    10080 = 210*6*2*2*2 := by decide

theorem divisorPair (d n : Nat) (hn : 0 < n) (h : d ∣ n) :
    n/d ∣ n ∧ n/(n/d) = d := by
  have he := Nat.div_mul_cancel h
  have hu : 0 < n/d := Nat.pos_of_mul_pos_right (he ▸ hn)
  exact ⟨⟨d,he.symm⟩,Nat.div_eq_of_eq_mul_right hu he.symm⟩

theorem trainSum (q a : Nat) :
    let s := ((List.range (a+1)).map (fun j => q^j)).sum
    q*s+1 = s+q^(a+1) := by
  induction a with
  | zero => simp [Nat.add_comm]
  | succ a ih =>
    simp only [List.range_succ, List.map_append,
      List.map_cons, List.map_nil, List.sum_append,
      List.sum_cons, List.sum_nil] at *
    rw [Nat.pow_succ q (a+1)]
    grind

theorem gainStep (d : Rat) (h : 0 < d) :
    (d+1)/d = 1+1/d := by
  rw [Rat.div_def, Rat.div_def]
  have := Rat.inv_mul_cancel d (Rat.ne_of_gt h)
  grind

theorem gainOrder (d e : Nat) (h : d < e) :
    (e+1)*d < (d+1)*e := by grind

theorem stepDepth (q j : Nat) (h : 0 < q) :
    let d := fun k =>
      ((List.range k).map (fun i => q^(i+1))).sum
    d j < d (j+1) := by
  simp only [List.range_succ, List.map_append,
    List.sum_append, List.map_cons, List.map_nil,
    List.sum_cons, List.sum_nil]
  have : 0 < q^(j+1) := Nat.pow_pos h
  omega

theorem stepPrime (q r j : Nat) (h : q < r) :
    let d := fun p k =>
      ((List.range k).map (fun i => p^(i+1))).sum
    d q (j+1) < d r (j+1) := by
  induction j with
  | zero => simpa
  | succ j ih =>
    dsimp only at *
    rw [List.range_succ (n := j+1)]
    simp only [List.map_append, List.sum_append,
      List.map_cons, List.map_nil, List.sum_cons,
      List.sum_nil, Nat.add_zero]
    exact Nat.add_lt_add ih (Nat.pow_lt_pow_left h (by omega))

theorem squarefreeSwap (q r m : Nat) (h : q < r)
    (hm : 0 < m) :
    q*m < r*m ∧ (r+1)*q < (q+1)*r := by
  exact ⟨Nat.mul_lt_mul_of_pos_right h hm,by grind⟩

theorem exchangeGain (d e q r m : Nat) (hd : d < e)
    (hq : q < r) (hm : 0 < m) :
    m*q < m*r ∧ d*(e+1) < (d+1)*e := by
  exact ⟨Nat.mul_lt_mul_of_pos_left hq hm,by grind⟩

theorem layerProduct (v : List (Nat × Nat)) :
    let f := fun (z : Nat × Nat) => z.1^z.2
    (v.map (fun z => z.1^(z.2+1))).prod =
      (v.map Prod.fst).prod * (v.map f).prod := by
  induction v with
  | nil => simp
  | cons z v ih =>
    simp only [List.map_cons,List.prod_cons]
    rw [Nat.pow_succ,ih]
    grind

theorem budget210 :
    let s := fun n => ((List.range' 1 n).filter
      (fun d => n%d == 0)).sum
    s 210 * 35 = 96*210 ∧ s 180 * 30 = 91*180 ∧
    s 120 = 3*120 ∧ (96:Rat)/35 < 3 ∧ (3:Rat) < 91/30 :=
  by decide +kernel

theorem greedy210 :
    [2,3,2,5,2].prod = 120 ∧ 120*2 > 210 ∧
    210/7*2*3 = 180 ∧ 180 = (2*3*5)*(2*3) := by decide

theorem factorialCases :
    55440 = 2310*(1*2*3*4) ∧ 55440 = 2310*6*2*2 ∧
    10810800 = 30030*30*6*2 ∧
    10810800/30030 = 360 ∧ 120*6 > 360 := by decide

theorem factorialBarrier (l : List Nat)
    (h : ∀ a ∈ l, a = 1 ∨ 2 ∣ a) : 120*l.prod ≠ 360 := by
  suffices l.prod = 1 ∨ 2 ∣ l.prod by omega
  induction l with
  | nil => simp
  | cons a l ih =>
    rw [List.prod_cons]
    rcases h a (by simp) with ha | ha
    · rw [ha,Nat.one_mul]
      exact ih (fun b hb => h b (by simp [hb]))
    · exact Or.inr (Nat.dvd_mul_right_of_dvd ha _)

theorem lineCount (q a : Nat) (hq : 0 < q) :
    let s := ((List.range (a+1)).map (fun i => q^i)).sum
    (q-1)*s+1 = q^(a+1) := by
  induction a with
  | zero => simp [Nat.sub_add_cancel hq]
  | succ a ih =>
    dsimp only at *
    rw [List.range_succ (n := a+1)]
    simp only [List.map_append, List.sum_append,
      List.map_cons,List.map_nil,List.sum_cons,
      List.sum_nil,Nat.add_zero]
    have : q-1+1 = q := by omega
    rw [Nat.pow_succ q (a+1)]
    grind

theorem freeSlots (q a j : Nat) (h : j ≤ a) :
    q^j * q^(a-j) = q^a := by
  rw [← Nat.pow_add, Nat.add_sub_of_le h]

theorem chartTwelve :
    let x := [2^2,2^1,2^0]
    let y := [3^1,3^0]
    x.sum * y.sum = 28 ∧ x.head! * y.head! = 12 ∧
    (12:Rat)/28 = 3/7 := by decide +kernel

theorem digitCRT :
    let decode := fun t =>
      (9*(t%2 + 2*(t/2%2)) + 4*(t%3))%12
    (List.range 12).map decode = List.range 12 :=
  by decide +kernel

theorem stratumProduct (s : List (Nat × Nat)) :
    (s.map Prod.fst).prod * (s.map Prod.snd).prod =
      (s.map (fun x => x.1*x.2)).prod := by
  induction s with
  | nil => simp
  | cons a s ih =>
    simp only [List.map_cons, List.prod_cons]
    rw [← ih]
    grind

theorem divisorTwelve :
    let ds := [1,2,3,4,6,12]
    ds.map (12/·) = [12,6,4,3,2,1] ∧
    ds.sum = 28 ∧ (ds.map (12/·)).sum = 28 :=
  by decide +kernel

theorem primitiveTwelve :
    let s := List.range 72
    let a := s.filter (fun t => t%8 != 0 && t%9 != 0)
    let b := s.filter (fun t => Nat.gcd t 72 == 1)
    a.length = 56 ∧ b.length = 24 ∧
    a.length = 2*28 ∧ b.length = 2*12 := by decide +kernel

theorem hnfShear (a b c k x y : Int) :
    (a*x + (b+k*a)*y, c*y) =
    (a*(x+k*y) + b*y, c*y) := by
  congr 1
  grind

theorem chartShare (n s : Rat) (hn : 0 < n) (hs : 0 < s) :
    n/s * (s/n) = 1 := by
  rw [Rat.div_def, Rat.div_def]
  have := Rat.inv_mul_cancel n (Rat.ne_of_gt hn)
  have := Rat.inv_mul_cancel s (Rat.ne_of_gt hs)
  grind

theorem densityRatio (n s : Rat) (hs : 0 < s) :
    1/s * (s/n) = 1/n := by
  rw [Rat.div_def, Rat.div_def, Rat.div_def]
  have := Rat.inv_mul_cancel s (Rat.ne_of_gt hs)
  grind

theorem chartTV (n s : Rat) (hn : 0 < n) (hs : 0 < s) :
    n*(1/n-1/s) + (s-n)*(1/s) = 2*(1-n/s) := by
  simp only [Rat.div_def]
  have := Rat.inv_mul_cancel n (Rat.ne_of_gt hn)
  have := Rat.inv_mul_cancel s (Rat.ne_of_gt hs)
  grind

theorem reciprocalTest (n s y e : Rat) (hn : 0 < n)
    (hs : 0 < s) (hy : 0 < y) (he : 0 < e) :
    s/n < e*y ↔ 1/(e*y) < n/s := by
  rw [Rat.div_lt_iff hn, Rat.div_lt_iff (Rat.mul_pos he hy),
      ← Rat.mul_lt_mul_right (a := 1) hs, Rat.one_mul]
  have := Rat.div_mul_cancel (a := n) (Rat.ne_of_gt hs)
  grind

theorem massProduct (s : List Rat)
    (h : ∀ a ∈ s, 0 < a) :
    s.prod * (s.map (fun a => 1/a)).prod = 1 := by
  induction s with
  | nil => simp
  | cons a s ih =>
    have := Rat.inv_mul_cancel a (Rat.ne_of_gt (h a (by simp)))
    have := ih (fun b hb => h b (by simp [hb]))
    simp only [List.map_cons, List.prod_cons, Rat.div_def] at *
    grind

theorem extensionCount (q a : Nat) :
    let s := fun j =>
      ((List.range (j+1)).map (fun i => q^i)).sum
    s (a+1) = q*s a+1 := by
  induction a with
  | zero => simp [List.range_succ, Nat.add_comm]
  | succ a ih =>
    dsimp only at *
    rw [List.range_succ (n := a+1+1),List.range_succ (n := a+1)]
    rw [List.range_succ (n := a+1)] at ih
    simp only [List.map_append,List.map_cons,List.map_nil,
      List.sum_append,List.sum_cons,List.sum_nil] at *
    rw [Nat.pow_succ q (a+1)]
    grind

theorem extensionRatio (q m s : Nat) (hm : 0 < m) :
    q*m*s < m*(q*s+1) := by grind

theorem saturationBound (s : List Rat)
    (h : ∀ a ∈ s, 0 ≤ a ∧ a ≤ 1) :
    1-s.sum ≤ (s.map (1-·)).prod := by
  suffices 0 ≤ s.sum ∧ 1-s.sum ≤ (s.map (1-·)).prod from this.2
  induction s with
  | nil => simp; grind
  | cons a s ih =>
    obtain ⟨ha,hb⟩ := h a (by simp)
    obtain ⟨hz,hi⟩ := ih (fun b hc => h b (by simp [hc]))
    have := Rat.mul_nonneg ha hz
    have := Rat.mul_le_mul_of_nonneg_left hi
      (show 0 ≤ 1-a by grind)
    simp only [List.map_cons,List.prod_cons,List.sum_cons]
    grind

theorem finiteTrain (x : Rat) (a : Nat) :
    let s := ((List.range (a+1)).map (fun i => x^i)).sum
    (1-x)*s = 1-x^(a+1) := by
  induction a with
  | zero => simp; grind
  | succ a ih =>
    dsimp only at *
    rw [List.range_succ (n := a+1)]
    simp only [List.map_append,List.map_cons,List.map_nil,
      List.sum_append,List.sum_cons,List.sum_nil]
    rw [Rat.pow_succ x (a+1)]
    grind

end Primorial.RobinLayers
#print axioms Primorial.RobinLayers.robinRatio
#print axioms Primorial.RobinLayers.scoreShift
#print axioms Primorial.RobinLayers.entranceValues
#print axioms Primorial.RobinLayers.entranceCases
#print axioms Primorial.RobinLayers.entranceOrder
#print axioms Primorial.RobinLayers.entranceTaylor
#print axioms Primorial.RobinLayers.recordTransfer
#print axioms Primorial.RobinLayers.primorialBudget
#print axioms Primorial.RobinLayers.divisorPair
#print axioms Primorial.RobinLayers.trainSum
#print axioms Primorial.RobinLayers.gainStep
#print axioms Primorial.RobinLayers.gainOrder
#print axioms Primorial.RobinLayers.stepDepth
#print axioms Primorial.RobinLayers.stepPrime
#print axioms Primorial.RobinLayers.squarefreeSwap
#print axioms Primorial.RobinLayers.exchangeGain
#print axioms Primorial.RobinLayers.layerProduct
#print axioms Primorial.RobinLayers.budget210
#print axioms Primorial.RobinLayers.greedy210
#print axioms Primorial.RobinLayers.factorialCases
#print axioms Primorial.RobinLayers.factorialBarrier
#print axioms Primorial.RobinLayers.lineCount
#print axioms Primorial.RobinLayers.freeSlots
#print axioms Primorial.RobinLayers.chartTwelve
#print axioms Primorial.RobinLayers.digitCRT
#print axioms Primorial.RobinLayers.stratumProduct
#print axioms Primorial.RobinLayers.divisorTwelve
#print axioms Primorial.RobinLayers.primitiveTwelve
#print axioms Primorial.RobinLayers.hnfShear
#print axioms Primorial.RobinLayers.chartShare
#print axioms Primorial.RobinLayers.densityRatio
#print axioms Primorial.RobinLayers.chartTV
#print axioms Primorial.RobinLayers.reciprocalTest
#print axioms Primorial.RobinLayers.massProduct
#print axioms Primorial.RobinLayers.extensionCount
#print axioms Primorial.RobinLayers.extensionRatio
#print axioms Primorial.RobinLayers.saturationBound
#print axioms Primorial.RobinLayers.finiteTrain
