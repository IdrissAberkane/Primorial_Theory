import Std

/-! Finite identities for Chapter 25, Part III. -/
namespace Primorial.LandauWindows

theorem squareGap (m : Nat) :
    (m+1)^2 - m^2 - 1 = 2*m := by
  have h : (m+1)^2 = m^2 + 2*m + 1 := by grind
  omega

theorem gapSum (M : Nat) :
    ((List.range M).map (fun i => 2*(i+1))).sum = M*(M+1) := by
  induction M with
  | zero => rfl
  | succ m => simp [List.range_succ, List.sum_append, *]; grind

theorem quadraticRange (H n : Nat)
    (hh : 2 ≤ H) (lo : H ≤ n) (hi : n < 2*H) :
    2*H < n^2+1 ∧ n^2+1 ≤ (2*H)^2 := by
  have := Nat.mul_le_mul (Nat.le_trans hh lo) lo
  have := Nat.mul_self_lt_mul_self hi
  simp only [Nat.pow_two]; omega

theorem rootsThirteen :
    ((List.range 13).filter fun n =>
      (n^2+1) % 13 == 0) = [5,8] := by decide

theorem splitFactor (q : Int) :
    (q-2)*q = (q-1)^2-1 := by grind

theorem fixedTwo (n : Nat) : 2 ∣ n^2+n+2 := by
  let k := n/2
  have h : n=2*k ∨ n=2*k+1 := by omega
  rcases h with h|h
  · exact ⟨2*k^2+k+1, by grind⟩
  · exact ⟨2*k^2+3*k+2, by grind⟩

theorem secondDifference (a b c n : Int) :
    let f := fun x => a*x^2+b*x+c
    f (n+2) - 2*f (n+1) + f n = 2*a := by
  dsimp; grind

theorem sieveHalf :
    1 - 1/(2*((2:Rat)-1)^2) = 1/2 := by decide +kernel

theorem quadraticAtTen :
    ((List.range' 10 10).filter fun n =>
      Nat.gcd (n^2+1) 9699690 == 1) = [10,14,16] := by decide

theorem clippedJump (h a : Nat) :
    h - (h - a) = min h a := by omega

theorem squarePhase :
    let S := fun x => (List.range' 1 14).countP fun t =>
      Nat.gcd (x+t) 210 == 1
    ((List.range 210).map fun m => S (m^2)).sum = 652 ∧
    ((List.range 210).map S).sum = 672 := by decide +kernel

theorem squareAtFortyThree :
    let n : Nat := 1114142713427317
    let P : Nat := 13082761331670030
    ((List.range' 1 86).filter fun j =>
      Nat.gcd (n^2+j) P == 1) = [54,58] := by decide +kernel

theorem cappedLoss (x b : Nat) (hx : x ≤ b) : x^2 ≤ b*x := by
  rw [Nat.pow_two]
  exact Nat.mul_le_mul_right x hx

theorem abelKernel (r : Rat) (k : Nat) :
    (r-r^2)*r^k = r^(k+1)-r^(k+2) := by
  rw [Rat.pow_succ r (k+1), Rat.pow_succ r k]
  grind

theorem tentBound (j H : Nat) (hj : j ≤ H) :
    2*H ≤ 2*(2*H-j) := by omega

theorem shiftedGap (a b k : Nat) (ha : a = b+k) :
    2*a - 2*b = 2*k := by omega

theorem monicCubic (a b c d x : Int) :
    let f := fun y => a*y^3+b*y^2+c*y+d
    let g := fun y => y^3+b*y^2+a*c*y+a^2*d
    g (a*x) = a^2*f x := by
  dsimp; grind

theorem oddsFactor (p : Rat) (hp : p ≠ 1) :
    (1-p)*(1+p/(1-p)) = 1 := by
  have hn : 1-p ≠ 0 := by grind
  rw [Rat.mul_add, Rat.mul_one, Rat.mul_comm (1-p)]
  rw [Rat.div_mul_cancel hn]
  grind

theorem clippedConstant :
    ((1:Rat)/3*(1/2)-1/9)/(1/2)^2 = 2/9 := by decide +kernel

theorem firstSite (n k i : Int) :
    (n+k)^2+1 = ((n+i)+(k-i))^2+1 := by grind

end Primorial.LandauWindows
#print axioms Primorial.LandauWindows.squareGap
#print axioms Primorial.LandauWindows.gapSum
#print axioms Primorial.LandauWindows.quadraticRange
#print axioms Primorial.LandauWindows.rootsThirteen
#print axioms Primorial.LandauWindows.splitFactor
#print axioms Primorial.LandauWindows.fixedTwo
#print axioms Primorial.LandauWindows.secondDifference
#print axioms Primorial.LandauWindows.sieveHalf
#print axioms Primorial.LandauWindows.quadraticAtTen
#print axioms Primorial.LandauWindows.clippedJump
#print axioms Primorial.LandauWindows.squarePhase
#print axioms Primorial.LandauWindows.squareAtFortyThree
#print axioms Primorial.LandauWindows.cappedLoss
#print axioms Primorial.LandauWindows.abelKernel
#print axioms Primorial.LandauWindows.tentBound
#print axioms Primorial.LandauWindows.shiftedGap
#print axioms Primorial.LandauWindows.monicCubic
#print axioms Primorial.LandauWindows.oddsFactor
#print axioms Primorial.LandauWindows.clippedConstant
#print axioms Primorial.LandauWindows.firstSite
