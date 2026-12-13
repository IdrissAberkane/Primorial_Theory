import Std

/-! Integer cuts for periodic selections and their transported residue classes. -/
namespace Primorial.PacketCuts

def acc (u : Nat → Int) : Nat → Int
  | 0 => 0
  | n+1 => acc u n + u n

theorem transfer (p g : Nat → Int) (n : Nat) :
    acc (fun i => (p (i+1)-p i)*g i) n = p n*g n-p 0*g 0 +
      acc (fun i => p (i+1)*(g i-g (i+1))) n := by
  induction n with
  | zero => simp [acc]
  | succ n ih => simp only [acc, ih]; grind

theorem centering (d m W k c : Int) :
    d*(W-k*c) - k*(m-d*c) = d*W-k*m := by grind

theorem fold_five : ([3+2,2+1,1+0,0,3] : List Nat) = [5,3,1,0,3] := by decide

theorem nearest (s a : Nat) (ha : 0 < a) (hs : a < s) :
    0 < min a (s-a) ∧ 2 * min a (s-a) ≤ s := by omega

theorem period_budget (s Q d c : Nat) (hs : 0 < s) (hd : s ≤ d)
    (hc : c ≤ Q/s+1) : c*s ≤ Q+d := by
  have h := Nat.mul_le_mul_right s hc
  rw [Nat.add_mul, Nat.one_mul] at h
  have t := Nat.div_mul_le_self Q s
  have : 0 < d := Nat.lt_of_lt_of_le hs hd
  omega

theorem harmonic_product (m H Q d : Int) :
    m*(2*H)*(2*(Q+d)*H) = 4*m*(Q+d)*H^2 := by grind

theorem isolate (x y m d c e : Int) (h : d*x=m*y+d*(c+e)) :
    d*(x-c) = m*y+d*e := by grind

theorem sample_spin : (-1: Int)*4=1-5 := by decide

theorem class_step (N j d P i l : Nat) :
    N+j+d*(i+P*l) = (N+j+d*i)+(d*P)*l := by grind

theorem lifted (z M T a b j : Int) :
    2*(z+M*(a+T*(b+j)))-1 =
    2*(z+M*(a+T*b))-1 + 2*M*T*j := by grind

theorem selected : (([1,3,9] : List Nat).flatMap fun j =>
    ((List.range 6).map fun i => 400+j+16*i).filter fun n => n%3 == 0) =
    [417,465,435,483,441,489] := by decide

theorem tile (L P : Nat) (hp : 0 < P) : L%P < P ∧ L%P+P*(L/P)=L :=
  ⟨Nat.mod_lt _ hp, Nat.mod_add_div _ _⟩

#print axioms transfer
#print axioms centering
#print axioms fold_five
#print axioms nearest
#print axioms period_budget
#print axioms harmonic_product
#print axioms isolate
#print axioms sample_spin
#print axioms class_step
#print axioms lifted
#print axioms selected
#print axioms tile

end Primorial.PacketCuts
