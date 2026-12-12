import Std

/-! CH11. Fixed V rows. The large integer grids are generated separately. -/
namespace Primorial.MuhammadResponse

/-- Produce one deterministic X segment, including its initial state.
    The caller supplies an upper bound on the number of further X steps. -/
def rail : Nat → Nat → Nat → List (Nat × Nat)
  | 0, x, k => [(x,k)]
  | f+1, x, k =>
    (x,k) :: (if x%3 == 0 then []
              else rail f (((if x%3 == 1 then 4 else 2)*x-1)/3) (k+1))

def level (fuel : Nat) : Nat → List (Nat × Nat)
  | 0 => [(1,0)]
  | n+1 => (level fuel n).flatMap (fun p => rail fuel (4*p.1+1) p.2)

theorem one_wait : level 5 1 = [(5,0),(3,1)] := by decide +kernel

theorem two_waits : level 5 2 =
    [(21,0),(13,1),(17,2),(11,3),(7,4),(9,5)] := by decide +kernel

theorem next_wait (x : Nat) : 3*(4*x+1)+1 = 4*(3*x+1) := by omega

theorem blocked (v : Nat) (hv : v%3 = 2) (u : Nat) (hu : (u+v)%3 = 1) :
    u%3 = 2 := by omega

/-- Cleared finite geometric sum at t = a/b. -/
def geom (a b : Nat) : Nat → Nat
 | 0 => 0
 | k+1 => a^k + b*geom a b k

theorem terminal (a b k : Nat) : a^k + b*geom a b k = b^k + a*geom a b k := by
  induction k with
  | zero => simp [geom]
  | succ k ih =>
    rw [geom, Nat.pow_succ, Nat.pow_succ]
    have h := congrArg (b * ·) ih
    grind

theorem continuation_cap (a b : Nat) (k : Nat) :
    (b-a)*geom a b k ≤ b^k := by
  have h := terminal a b k
  rw [Nat.sub_mul]
  omega

theorem padded_cut (m t depth k : Nat) (hc : 3^t-1 ≤ k)
    (hd : depth ≤ m + (3^t-1)) : depth ≤ m+k := by omega

/-- An eventually constant coefficient gives precisely the geometric tail. -/
theorem first_infinite (counts : Nat → Nat) (m n : Nat)
    (tail : ∀ i ≥ n, counts i = m) (l : Nat) :
    ((List.range l).map (fun i => counts (n+i))).sum = l*m := by
  induction l with
  | zero => simp
  | succ l ih =>
    rw [List.range_succ, List.map_append, List.sum_append, ih]
    simp [tail (n+l) (by omega), Nat.succ_mul]

theorem pole_numerator (a b p w : Int) :
    (b-a)*p + b*w = b*(p+w)-a*p := by grind

theorem cutoff_order (u v l r : Nat) (h : u*r < v*l) :
    u*(l+r) < (u+v)*l := by
  rw [Nat.mul_add, Nat.add_mul]
  omega

theorem smooth (a b : Nat) (p q : Int) :
    (a+b:Nat) * p + (a+b:Nat) * q =
    (a:Int)*(p+q) + (b:Int)*(p+q) := by
  simp only [Int.natCast_add]
  grind

theorem first_drop :
    ((level 9 3).filter (fun p => p.2 = 2)).length = 3 ∧
    ((level 9 3).filter (fun p => p.2 = 3)).length = 2 ∧
    ((level 9 2).filter (fun p => p.2 = 2)).length = 1 ∧
    ((level 9 2).filter (fun p => p.2 = 3)).length = 1 := by decide +kernel

theorem tail_gap (low high : Nat) (hl : low < high) (a b : Nat)
    (ha : 0 < a) (hb : 0 < b) : 0 < (high-low)*a*b :=
  Nat.mul_pos (Nat.mul_pos (by omega) ha) hb

theorem root_enclosure (w z scale : Nat)
    (h₁ : w^8*z^9 ≤ scale^8) (h₂ : scale^8 < (w+1)^8*z^9) :
    w^8*z^9 < (w+1)^8*z^9 := Nat.lt_of_le_of_lt h₁ h₂

theorem cross (i j k l x y : Int) :
    (i*k*x*y + j*l*y*x) - (i*l*x*y + j*k*y*x)
      = (j-i)*(l-k)*x*y := by grind

theorem common_degree (w : Nat) :
    w^6*w^7 = w^5*w^8 ∧ w^6*w^7 = w^13 := by
  rw [← Nat.pow_add, ← Nat.pow_add]
  exact ⟨rfl,rfl⟩

theorem compensate (a b : Int) (h : -b < 3*a) : 0 < b+3*a := by omega

theorem reverse_mean (a b c d : Nat) (hc : 0 < c) (hd : 0 < d)
    (ha : 26714927*c < 1000000*a) (hb : 1000000*b < 26390281*d) :
    b*c < a*d := by
  have h := Nat.mul_lt_mul_of_pos_right ha hd
  have g := Nat.mul_lt_mul_of_pos_right hb hc
  rw [Nat.mul_assoc, Nat.mul_assoc] at g h
  rw [Nat.mul_comm d c] at g
  have hcd := Nat.mul_pos hc hd
  omega

end Primorial.MuhammadResponse

#print axioms Primorial.MuhammadResponse.one_wait
#print axioms Primorial.MuhammadResponse.two_waits
#print axioms Primorial.MuhammadResponse.next_wait
#print axioms Primorial.MuhammadResponse.blocked
#print axioms Primorial.MuhammadResponse.terminal
#print axioms Primorial.MuhammadResponse.continuation_cap
#print axioms Primorial.MuhammadResponse.padded_cut
#print axioms Primorial.MuhammadResponse.first_infinite
#print axioms Primorial.MuhammadResponse.pole_numerator
#print axioms Primorial.MuhammadResponse.cutoff_order
#print axioms Primorial.MuhammadResponse.smooth
#print axioms Primorial.MuhammadResponse.first_drop
#print axioms Primorial.MuhammadResponse.tail_gap
#print axioms Primorial.MuhammadResponse.root_enclosure
#print axioms Primorial.MuhammadResponse.cross
#print axioms Primorial.MuhammadResponse.common_degree
#print axioms Primorial.MuhammadResponse.compensate
#print axioms Primorial.MuhammadResponse.reverse_mean
