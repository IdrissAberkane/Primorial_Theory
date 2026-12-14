import Std

/-! Finite identities for Chapter 25, Part IV. -/
namespace Primorial.ExponentialWindows

theorem coverPeriod :
    let cs := [(2,1),(4,0),(3,2),(12,6),(8,6),(24,10)]
    ((List.range 24).all fun n =>
      cs.any fun (m,r) => n % m == r) = true := by decide

theorem coverLocal :
    let cs := [(3,2,1),(5,4,0),(7,3,2),(13,12,6),
               (17,8,6),(241,24,10)]
    (cs.all fun (q,m,r) => 24 % m == 0 && 2^m % q == 1 &&
      (271129*2^r+1) % q == 0) = true := by decide

theorem coefficientClass :
    let M := 2*3*5*7*13*17*241
    M = 11184810 ∧ Nat.gcd 271129 M = 1 := by decide

theorem coefficientTrial :
    520^2 < 271129 ∧ 271129 < 521^2 ∧
    ((List.range' 2 519).all fun d =>
      271129 % d != 0) = true := by decide +kernel

theorem prothRange (k z : Nat) (hk : 0 < k) (hz : k < z) :
    z < k*z+1 ∧ k*z+1 < z^2 := by
  have := Nat.mul_le_mul_right z hk
  have hu := Nat.mul_le_mul_right z (Nat.succ_le_of_lt hz)
  rw [Nat.succ_mul] at hu
  simp only [Nat.pow_two]; omega

theorem prothFour :
    ((List.range 16).filter fun k =>
      k % 2 == 1 && Nat.gcd (k*16+1) 30030 == 1)
      = [1,7,15] := by decide

theorem squareStep (n : Nat) :
    (2^n)^2 = 2^(2*n) := by
  rw [Nat.mul_comm 2 n, Nat.pow_mul]

theorem pierpontTen :
    let vs := (List.range' 1 5).flatMap fun a =>
      (List.range' 1 3).map fun b => 2^a*3^b+1
    (vs.filter fun v => 10 < v-1 && v-1 < 100)
      = [19,55,13,37,25,73,49,97] := by decide +kernel

theorem oddCube (x : Int) :
    x^3+1 = (x+1)*(x^2-x+1) := by grind

theorem orderCollision (a h d : Nat)
    (hu : Nat.Coprime d (2^a)) (hc : d ∣ 2^(a+h)-2^a) :
    d ∣ 2^h-1 := by
  apply hu.dvd_of_dvd_mul_left
  rwa [Nat.mul_sub, Nat.mul_one, ← Nat.pow_add]

theorem pairRatio (q : Rat) (hq : q ≠ 1) :
    (q-2)*q/(q-1)^2 = 1-1/(q-1)^2 := by
  have h : (q-1)^2 ≠ 0 := by grind
  have := Rat.div_mul_cancel (a := (q-2)*q) h
  have := Rat.div_mul_cancel (a := 1) h
  grind

theorem collisionFactor (q : Rat) (h : q ≠ 2) :
    (q-1)/(q-2) = 1+1/(q-2) := by
  have hn : q-2 ≠ 0 := by grind
  have := Rat.div_mul_cancel (a := q-1) hn
  have := Rat.div_mul_cancel (a := 1) hn
  grind

theorem momentBound (x y h : Rat) (hp : 0 < h)
    (hs : ∀ t : Rat, 0 ≤ h*t^2-2*x*t+y) : x^2 ≤ h*y := by
  have := Rat.div_mul_cancel (a := x) (Rat.ne_of_gt hp)
  have : (h*(x/h)^2-2*x*(x/h)+y)*h = h*y-x^2 := by grind
  have := Rat.mul_le_mul_of_nonneg_right (hs (x/h)) (Rat.le_of_lt hp)
  grind

theorem cartesianRatio (x y : Rat) (hy : y ≠ 0) (k : Nat) :
    (x/y)^k*y^k = x^k := by
  have := Rat.div_mul_cancel (a := x) hy
  induction k with
  | zero => grind
  | succ k ih => simp only [Rat.pow_succ]; grind

theorem menuResidues :
    ([2,3,5,7,11,13].map fun q =>
      ([0,2,6].map (· % q)).eraseDups.length)
      = [1,2,3,3,3,3] := by decide

theorem interiorSandwich (allHits consecutive spoilt upper : Nat)
    (hp : allHits = consecutive + spoilt) (hu : spoilt ≤ upper) :
    allHits - upper ≤ consecutive ∧ consecutive ≤ allHits := by
  omega

theorem freeShiftMean :
    let L := List.range 5
    let ns := L.flatMap fun a => L.flatMap fun b =>
      L.map fun c => [a,b,c].eraseDups.length
    ns.sum = 5*(5^3-4^3) := by decide +kernel

theorem tripleAtThirteen :
    ((List.range' 14 150).filter fun n =>
      Nat.gcd (n*(n+2)*(n+6)) 30030 == 1)
      = [17,41,101,107] := by decide +kernel

theorem lateVariance (u v a : Rat) (hu : 0 < u)
    (hb : v ≤ u+a*u^2) : v/u^2 ≤ 1/u+a := by
  have hp : 0 < u^2 := Rat.pow_pos hu
  refine Rat.le_of_mul_le_mul_right ?_ hp
  have he : (1/u+a)*u^2 = u+a*u^2 := by grind
  rwa [Rat.div_mul_cancel (Rat.ne_of_gt hp), he]

theorem projectionGap (y w cross : Rat) (h : cross = w) :
    y-2*cross+w = y-w := by grind

theorem gridShell (j : Nat) (hj : 3 ≤ j) :
    (j+1)^2 < 2*j^2 := by
  have := Nat.mul_le_mul_right j hj
  grind

theorem singleStrike (s r : Rat) (N : Nat)
    (hs : s < 1) (hp : 0 ≤ r*s) :
    (1-s)^N*(1+N*r*s/(1-s)) ≤ (1-s+r*s)^N := by
  induction N with
  | zero => grind
  | succ n ih =>
    have h : 0 < 1-s := by grind
    rw [Rat.pow_succ, Rat.pow_succ, Rat.mul_assoc]
    refine Rat.le_trans ?_ (Rat.mul_le_mul_of_nonneg_right ih
      (Rat.add_nonneg (Rat.le_of_lt h) hp))
    rw [Rat.mul_assoc ((1-s)^n)]
    refine Rat.mul_le_mul_of_nonneg_left ?_
      (Rat.pow_nonneg (Rat.le_of_lt h))
    have ht := Rat.mul_nonneg (Rat.natCast_nonneg (a := n))
      (Rat.mul_nonneg (Rat.pow_nonneg (n := 2) hp)
        (Rat.le_of_lt (Rat.inv_pos.mpr h)))
    have : (1+n*r*s/(1-s))*(1-s+r*s) =
        (1-s)*(1+((n:Rat)+1)*r*s/(1-s)) +
        n*((r*s)^2*(1-s)⁻¹) := by grind
    grind

theorem hitOdds (N q : Rat) (hq : q ≠ 0) (hn : q ≠ N) :
    (1-N/q)*(1/(q-N)) = 1/q := by
  have := Rat.div_mul_cancel (a := N) hq
  have := Rat.div_mul_cancel (a := 1) (show q-N ≠ 0 by grind)
  grind

theorem tripleVoid :
    (270:Rat)/30030 = 9/1001 ∧
    150*(64/3003 : Rat) = 3200/1001 := by decide +kernel

end Primorial.ExponentialWindows
#print axioms Primorial.ExponentialWindows.coverPeriod
#print axioms Primorial.ExponentialWindows.coverLocal
#print axioms Primorial.ExponentialWindows.coefficientClass
#print axioms Primorial.ExponentialWindows.coefficientTrial
#print axioms Primorial.ExponentialWindows.prothRange
#print axioms Primorial.ExponentialWindows.prothFour
#print axioms Primorial.ExponentialWindows.squareStep
#print axioms Primorial.ExponentialWindows.pierpontTen
#print axioms Primorial.ExponentialWindows.oddCube
#print axioms Primorial.ExponentialWindows.orderCollision
#print axioms Primorial.ExponentialWindows.pairRatio
#print axioms Primorial.ExponentialWindows.collisionFactor
#print axioms Primorial.ExponentialWindows.momentBound
#print axioms Primorial.ExponentialWindows.cartesianRatio
#print axioms Primorial.ExponentialWindows.menuResidues
#print axioms Primorial.ExponentialWindows.interiorSandwich
#print axioms Primorial.ExponentialWindows.freeShiftMean
#print axioms Primorial.ExponentialWindows.tripleAtThirteen
#print axioms Primorial.ExponentialWindows.lateVariance
#print axioms Primorial.ExponentialWindows.projectionGap
#print axioms Primorial.ExponentialWindows.gridShell
#print axioms Primorial.ExponentialWindows.singleStrike
#print axioms Primorial.ExponentialWindows.hitOdds
#print axioms Primorial.ExponentialWindows.tripleVoid
