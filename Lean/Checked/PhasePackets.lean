import Std

/-! Local arithmetic for permanent packets of reached ACV descendants. -/
namespace Primorial.PhasePackets

def A (x : Nat) := (2*x-1)/3
def C (x : Nat) := (4*x-1)/3
def V (x : Nat) := 4*x+1
def Z (x : Nat) := 3*x+1

theorem stride (x s a b : Nat) (h : a < b) (hs : 0 < s) :
    x + s*a < x + s*b := Nat.add_lt_add_left (Nat.mul_lt_mul_of_pos_left h hs) _

theorem capacity (z s b t : Nat) (hs : 0 < s) (h : z ≤ b) :
    z + s*t ≤ b ↔ t ≤ (b-z)/s := by
  rw [Nat.le_div_iff_mul_le hs, Nat.mul_comm t s]
  omega

theorem first_line (t : Nat) : C (V (C (7+18*t))) = 49+128*t := by
  unfold C V; omega

theorem second_line (t : Nat) : A (V (A (V (7+18*t)))) = 51+128*t := by
  unfold A V; omega

theorem triple (t : Nat) :
    let x := 25+54*t
    C (V (C (V (C x)))) = 945+2048*t ∧
    A (V (A (V (V (C x))))) = 947+2048*t ∧
    V (V (A (C (A (V x))))) = 949+2048*t := by
  dsimp [A, C, V]; omega

theorem placements (j v Q q : Nat) (h : 2*j+3*(Q*q) ≤ v) (hj : 0 < j) :
    2*(j-1)+(3*(Q*q)-1) ≤ v := by omega

theorem slot (a i n : Nat) (ha : a ≤ 2) (hi : i < n) :
    a + 3*i ≤ 3*n-1 := by omega

theorem stepV (x : Nat) : Z (V x) = 4 * Z x := by unfold Z V; omega

theorem stepA (x : Nat) (h : x%3 = 2) : 3 * Z (A x) = 2 * (Z x - 1) := by
  unfold Z A; omega

theorem stepC (x : Nat) (h : x%3 = 1) : 3 * Z (C x) = 4 * (Z x - 1) := by
  unfold Z C; omega

theorem width (y i l : Nat) (h : i < l) : Z (y+2*i) ≤ Z y + 6*(l-1) := by
  unfold Z; omega

theorem exampleNet :
    ((List.range 3).flatMap (fun h => (List.range 3).map (fun i =>
      (1+3*h+2*i)%9))) = [1,3,5,4,6,8,7,0,2] := by decide

theorem budget (m q Q j : Nat) (hj : j ≤ 2*m*3^m+1) :
    let D := 2*m*3^m+1
    let B := 2*D+3*(Q*q)
    2*j+3*(Q*q) ≤ B := by
  dsimp; omega

theorem round_down (v c B : Nat) (hc : c ≤ 1) (h : 2*B+2 ≤ 2*v+c) :
    B ≤ v := by omega

theorem constants : 2*(2*(2*2*3^2+1)+3*(27*9))+10+4 = (1620:Nat) := by decide

theorem ratio : (2:Nat)^2 * 81^2 < 2 * 128^2 ∧ 128 < 2*81 := by decide

theorem coarse_phase (y : Nat) (h : y % 9 = 5) : A y % 3 = 0 := by
  unfold A; omega

theorem daughter_phases :
    [5,8,2].map (fun y => A y % 3) = [0,2,1] := by decide

theorem offset (a b f H : Nat) (h : H ≤ a) (k : a ≤ b) (p : f ≤ H) :
    (b-f)-(a-f) = b-a ∧ H-f ≤ a-f := by omega

theorem geometric (d : Nat) : 1 + 2*(2^d-1) = 2^(d+1)-1 := by
  have hp : 0 < (2:Nat)^d := Nat.pow_pos (by decide)
  rw [Nat.pow_succ]
  omega

end Primorial.PhasePackets

#print axioms Primorial.PhasePackets.stride
#print axioms Primorial.PhasePackets.capacity
#print axioms Primorial.PhasePackets.first_line
#print axioms Primorial.PhasePackets.second_line
#print axioms Primorial.PhasePackets.triple
#print axioms Primorial.PhasePackets.placements
#print axioms Primorial.PhasePackets.slot
#print axioms Primorial.PhasePackets.stepV
#print axioms Primorial.PhasePackets.stepA
#print axioms Primorial.PhasePackets.stepC
#print axioms Primorial.PhasePackets.width
#print axioms Primorial.PhasePackets.exampleNet
#print axioms Primorial.PhasePackets.budget
#print axioms Primorial.PhasePackets.round_down
#print axioms Primorial.PhasePackets.constants
#print axioms Primorial.PhasePackets.ratio
#print axioms Primorial.PhasePackets.coarse_phase
#print axioms Primorial.PhasePackets.daughter_phases
#print axioms Primorial.PhasePackets.offset
#print axioms Primorial.PhasePackets.geometric
