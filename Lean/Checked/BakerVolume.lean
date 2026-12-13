import Std

/-! Legal packet selection and fixed-budget ACV volume. -/
namespace Primorial.BakerVolume

theorem common_stride (a d m y t : Int) (h : d*y = m*a) :
    d*(y + m*t) = m*(a + d*t) := by
  grind

theorem strip_period (p q : Nat) :
    (9*p) % 81 = (9*q) % 81 ↔ p % 9 = q % 9 := by omega

def C (x : Nat) := (4*x-1)/3
def V (x : Nat) := 4*x+1
def A (x : Nat) := (2*x-1)/3

theorem common_input (t : Nat) :
    let x := 7 + 18*t
    x%3 = 1 ∧ V (C x)%3 = 1 ∧ V x%3 = 2 ∧ V (A (V x))%3 = 2 := by
  dsimp [C,V,A]; omega

theorem adjacent (t : Nat) :
    let x := 7 + 18*t
    (C (V (C x))+1)/2 = 25+64*t ∧
    (A (V (A (V x)))+1)/2 = 26+64*t := by
  dsimp [C,V,A]; omega

theorem separated (s t : Nat) (h : s < t) :
    26+64*s < 25+64*t := by omega

theorem close_edge (a b k l N U : Int) :
    (b + l*N) - (a + k*N) ≤ U ↔ b - a ≤ U + (k-l)*N := by
  rw [Int.sub_mul]; omega

theorem two_edges (u v w a b : Int) (h : v-u ≤ a) (j : w-v ≤ b) :
    w-u ≤ a+b := by omega

theorem close_cycle (u a : Int) (h : u-u ≤ a) : 0 ≤ a := by omega

theorem interrupted (a b c d e f g h i : Nat)
    (absence : c+f+i = 0)
    (quota : i+a ≥ 1 ∧ b+c ≥ 1 ∧ c+d ≥ 1 ∧ e+f ≥ 1 ∧ f+g ≥ 1 ∧ h+i ≥ 1) :
    6 ≤ a+b+c+d+e+f+g+h+i := by omega

theorem balance (q r l : Nat) (h : r < q) :
    l*q+r < (l+1)*q := by rw [Nat.add_mul, Nat.one_mul]; omega

theorem jump (a b q k n : Nat) (h : a + b = k*q + n) :
    (a + b) % q = n % q := by rw [h, Nat.add_comm (k*q), Nat.add_mul_mod_self_right]

theorem period_run (q g m s : Nat) (h : q = g*m) :
    (g*s)*m = q*s := by rw [h]; ac_rfl

theorem lower_budget (q n : Nat) (h : q ≤ 2*n) : (q+1)/2 ≤ n := by omega

theorem odd_budget (q : Nat) (h : q%2 = 1) :
    2*((q+1)/2) = q+1 := by omega

theorem two_incomplete (q : Nat) (h : 3 ≤ q) : (q+1)/2 < q := by omega

theorem wait_budget (q j : Nat) (h : j < 9*q) :
    3*j + (3*(9*q-1)-3*j) = 3*(9*q-1) := by omega

theorem example_offsets :
    ([5,14,23,32,41,50,59,68,77] : List Nat).map
      (fun j => (25 + 64*((((2*(16*4^240 - 4^(240-3*j))-3)/9)-7)/18))%9) =
        [6,4,2,0,7,5,3,1,8] := by decide

end Primorial.BakerVolume
#print axioms Primorial.BakerVolume.common_stride
#print axioms Primorial.BakerVolume.strip_period
#print axioms Primorial.BakerVolume.common_input
#print axioms Primorial.BakerVolume.adjacent
#print axioms Primorial.BakerVolume.separated
#print axioms Primorial.BakerVolume.close_edge
#print axioms Primorial.BakerVolume.two_edges
#print axioms Primorial.BakerVolume.close_cycle
#print axioms Primorial.BakerVolume.interrupted
#print axioms Primorial.BakerVolume.balance
#print axioms Primorial.BakerVolume.jump
#print axioms Primorial.BakerVolume.period_run
#print axioms Primorial.BakerVolume.lower_budget
#print axioms Primorial.BakerVolume.odd_budget
#print axioms Primorial.BakerVolume.two_incomplete
#print axioms Primorial.BakerVolume.wait_budget
#print axioms Primorial.BakerVolume.example_offsets
