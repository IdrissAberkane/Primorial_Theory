import Std

/-! Divisor mirrors and signed cubic tests for Chapter 25, Part V. -/
namespace Primorial.MirrorsCubes

theorem clearRow (a n x y z : Int) :
    a*x*y*z = n*(x*y+x*z+y*z) ↔
    (a*x-n)*y*z = n*x*(y+z) := by grind

theorem buildMirror (A B u v d e t : Int) (hu : B = u*d)
    (hv : B = v*e) (ht : A*t = u+v) :
    A*(t*e)*(t*d) = B*(t*e+t*d) := by
  calc
    _ = (A*t)*t*e*d := by grind
    _ = u*d*(t*e) + v*e*(t*d) := by rw [ht]; grind
    _ = _ := by rw [← hu, ← hv]; grind

theorem recoverMirror (A B g u v : Nat) (hc : A.Coprime B)
    (he : A*g*u*v = B*(u+v)) : A ∣ u+v := by
  apply hc.dvd_of_dvd_mul_left
  rw [← he, Nat.mul_assoc A, Nat.mul_assoc A]
  exact Nat.dvd_mul_right _ _

theorem triple73 :
    (4:Rat)/73 = 1/20 + 1/292 + 1/730 := by decide +kernel

theorem triple61 :
    (5:Rat)/61 = 1/14 + 1/122 + 1/427 := by decide +kernel

theorem failedResidues :
    let ds := fun n => (List.range' 1 n).filter (fun d => n%d == 0)
    ((ds 1387).map (· % 3)) = [1,1,1,1] ∧
    ((ds 793).map (· % 4)) = [1,1,1,1] := by decide +kernel

theorem weightsSeven :
    let ds := (List.range' 1 1460).filter fun d => 1460%d == 0
    ((List.range 7).map fun i => ds.countP fun d => d%7 == i)
      = [0,2,2,2,2,2,2] := by decide +kernel

theorem weightsNine :
    let ds := (List.range' 1 854).filter fun d => 854%d == 0
    ((List.range 9).map fun i => ds.countP fun d => d%9 == i)
      = [0,1,1,0,1,2,0,2,1] := by decide +kernel

theorem mirrorOverlap (a b : Nat) :
    (a-b)+(b-a)+2*min a b = a+b := by omega

theorem signEdge (d : Int) (h : 1 % d = (-1) % d) : d ∣ 2 := by
  have hp := Int.emod_add_mul_ediv 1 d
  have hn := Int.emod_add_mul_ediv (-1) d
  refine ⟨1/d-(-1)/d, ?_⟩
  rw [Int.mul_sub]
  omega

theorem uniformBoundary :
    let ds := (List.range' 1 319).filter fun d => 319%d == 0
    ds.length = 4 ∧ ((List.range 15).filter fun r =>
      (ds.map (· % 15)).contains r) = [1,4,11,14] := by decide +kernel

theorem flipMass (p : Rat) (m : Nat) :
    p/2^m * 2^m = p := by
  exact Rat.div_mul_cancel (Rat.ne_of_gt (Rat.pow_pos (by decide)))

theorem crtRows :
    let signs := [1,229,208,436,875,1103,1082,1310]
    (signs.map fun s => (s%3,s%19,s%23)) =
      [(1,1,1),(1,1,22),(1,18,1),(1,18,22),
       (2,1,1),(2,1,22),(2,18,1),(2,18,22)] := by decide

theorem scaleTriple (a n x y z c : Nat)
    (h : a*x*y*z = n*(x*y+x*z+y*z)) :
    a*(c*x)*(c*y)*(c*z) =
      (c*n)*((c*x)*(c*y)+(c*x)*(c*z)+(c*y)*(c*z)) := by
  have := congrArg (fun t => c^3*t) h
  grind

theorem firstFive (p x : Int) (h : p = 5*x-3) : 3 ∣ p+x :=
  ⟨2*x-1, by grind⟩

theorem rowDifference (d i j L : Int) (hi : d ∣ i*L-1)
    (hj : d ∣ j*L-1) : d ∣ j-i := by
  rw [show j-i = i*(j*L-1)-j*(i*L-1) by grind]
  exact Int.dvd_sub (Int.dvd_mul_of_dvd_right hj)
    (Int.dvd_mul_of_dvd_right hi)

theorem inputStrike (a b p x q : Nat) (hq : q.Coprime a)
    (hx : p+b = a*x) (hit : q ∣ p+b) : q ∣ x := by
  apply hq.dvd_of_dvd_mul_left
  rwa [← hx]

theorem menuEleven :
    let bs := (List.range' 1 12).filter fun b => 12%b == 0
    (bs.filter fun b => b%4 == 3) = [3] ∧
    (bs.filter fun b => b%5 == 4) = [4] := by decide

theorem primeMenu :
    let ps := (List.range' 2 145).filter fun p =>
      p%4 == 3 && (List.range' 2 (p-2)).all fun d => p%d != 0
    ps = [3,7,11,19,23,31,43,47,59,67,71,79,83,103,107,127,131,139]
    ∧ ps.length = 18 := by decide +kernel

theorem liftThree (r t : Int) :
    (r+3*t)^3 = r^3+9*r^2*t+27*(r*t^2+t^3) := by grind

theorem cubeNine :
    ((List.range 9).map fun x => x^3%9).eraseDups = [0,1,8] :=
  by decide

theorem bannedNine :
    let cs := [0,1,8]
    let rs := cs.flatMap fun x => cs.flatMap fun y =>
      cs.map fun z => (x+y+z)%9
    ((List.range 9).filter fun n => !rs.contains n) = [4,5] :=
  by decide

theorem barycentre (x y z b : Int) :
    x^3+y^3+z^3 = 3*b ↔
    (x^3-b)+(y^3-b)+(z^3-b) = 0 := by omega

theorem cubeLine (t c : Int) :
    t^3 + (-t)^3 + c^3 = c^3 := by grind

theorem noWrap (F N K q : Int) (hq : 4*K < q)
    (hf : -3*K ≤ F ∧ F ≤ 3*K) (hn : -K ≤ N ∧ N ≤ K)
    (h : q ∣ F-N) : F = N := by
  have := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs h (by omega)
  omega

theorem cubeDifference {R : Type} [Lean.Grind.CommRing R]
    (x h : R) :
    (x+h)^3-x^3 = 3*h*x^2+3*h^2*x+h^3 := by grind

theorem cubicReduce {R : Type} [Lean.Grind.CommRing R]
    (z a b : R) (h : z^2 = a*z+b) :
    z^3 = (a^2+b)*z+a*b := by
  calc
    _ = z^2*z := by grind
    _ = a*z^2+b*z := by rw [h]; grind
    _ = _ := by rw [h]; grind

theorem eliminateZ {R : Type} [Lean.Grind.CommRing R]
    (z a b A C : R) (hq : z^2 = a*z+b) (hl : A*z+C = 0) :
    C^2+a*A*C-b*A^2 = 0 := by
  have h : C = -(A*z) := by grind
  rw [h]
  calc
    _ = A^2*(z^2-a*z-b) := by grind
    _ = 0 := by rw [hq]; grind

theorem slopeChoice (b : Int) :
    ((1+1)^2-b^3)-((1-1)^2-b^3) = 4 := by grind

theorem positiveKernel {R : Type} [Lean.Grind.CommRing R]
    (t : R) : 3+4*t+(2*t^2-1) = 2*(t+1)^2 := by grind

theorem lineForces (u v w : Int) (hu : u+v = 0)
    (hv : u+w = 0) (hw : v+w = 0) :
    u = 0 ∧ v = 0 ∧ w = 0 := by omega

theorem cubicMoment {R : Type} [Lean.Grind.CommRing R]
    (u v : R) : (u+v)^3-3*u*v*(u+v) = u^3+v^3 := by grind

theorem surfaceFive :
    let r := List.range 5
    let vals := r.flatMap fun x => r.flatMap fun y =>
      r.map fun z => (x^3+y^3+z^3)%5
    (r.map (fun n => vals.count n)) = [25,25,25,25,25] :=
  by decide +kernel

theorem hitMoment (p m v : Rat) (hp : 0 < p)
    (h : ∀ t : Rat, 0 ≤ v-2*m*t+p*t^2) : m^2 ≤ p*v := by
  have := Rat.div_mul_cancel (a := m) (Rat.ne_of_gt hp)
  have : (v-2*m*(m/p)+p*(m/p)^2)*p = p*v-m^2 := by grind
  have := Rat.mul_le_mul_of_nonneg_right (h (m/p)) (Rat.le_of_lt hp)
  grind

theorem heightSum (J : Nat) :
    2*((List.range J).map (fun i => i+1)).sum = J*(J+1) := by
  induction J with
  | zero => rfl
  | succ j ih => simp [List.range_succ, List.sum_append]; grind

theorem shellCount (B : Int) :
    (2*B+1)^3-(B+1)^3 = 7*B^3+9*B^2+3*B := by grind

theorem shellBands (B q r : Nat)
    (hq : q < 8*B^3) (hr : 4*(2*B)^3 < r) : q < r := by
  rw [show 4*(2*B)^3 = 32*B^3 by grind] at hr
  omega

theorem shellPrice (p : Rat) (m : Nat) :
    ((List.replicate m (1-p)).prod : Rat) = (1-p)^m := by
  induction m with
  | zero => simp
  | succ n ih => rw [List.replicate_succ, List.prod_cons, ih,
                     Rat.pow_succ, Rat.mul_comm]

end Primorial.MirrorsCubes
#print axioms Primorial.MirrorsCubes.clearRow
#print axioms Primorial.MirrorsCubes.buildMirror
#print axioms Primorial.MirrorsCubes.recoverMirror
#print axioms Primorial.MirrorsCubes.triple73
#print axioms Primorial.MirrorsCubes.triple61
#print axioms Primorial.MirrorsCubes.failedResidues
#print axioms Primorial.MirrorsCubes.weightsSeven
#print axioms Primorial.MirrorsCubes.weightsNine
#print axioms Primorial.MirrorsCubes.mirrorOverlap
#print axioms Primorial.MirrorsCubes.signEdge
#print axioms Primorial.MirrorsCubes.uniformBoundary
#print axioms Primorial.MirrorsCubes.flipMass
#print axioms Primorial.MirrorsCubes.crtRows
#print axioms Primorial.MirrorsCubes.scaleTriple
#print axioms Primorial.MirrorsCubes.firstFive
#print axioms Primorial.MirrorsCubes.rowDifference
#print axioms Primorial.MirrorsCubes.inputStrike
#print axioms Primorial.MirrorsCubes.menuEleven
#print axioms Primorial.MirrorsCubes.primeMenu
#print axioms Primorial.MirrorsCubes.liftThree
#print axioms Primorial.MirrorsCubes.cubeNine
#print axioms Primorial.MirrorsCubes.bannedNine
#print axioms Primorial.MirrorsCubes.barycentre
#print axioms Primorial.MirrorsCubes.cubeLine
#print axioms Primorial.MirrorsCubes.noWrap
#print axioms Primorial.MirrorsCubes.cubeDifference
#print axioms Primorial.MirrorsCubes.cubicReduce
#print axioms Primorial.MirrorsCubes.eliminateZ
#print axioms Primorial.MirrorsCubes.slopeChoice
#print axioms Primorial.MirrorsCubes.positiveKernel
#print axioms Primorial.MirrorsCubes.lineForces
#print axioms Primorial.MirrorsCubes.cubicMoment
#print axioms Primorial.MirrorsCubes.surfaceFive
#print axioms Primorial.MirrorsCubes.hitMoment
#print axioms Primorial.MirrorsCubes.heightSum
#print axioms Primorial.MirrorsCubes.shellCount
#print axioms Primorial.MirrorsCubes.shellBands
#print axioms Primorial.MirrorsCubes.shellPrice
