import Std

/-! Chapter 19, Part B. Accelerated odd sections and the price of cutting a fibre. -/
namespace Primorial.SiblingFibres

theorem advance (x y z a b d g : Int) (h : a*x = d*y+b) (t : g*z = 3*x+1) :
    (a*g)*z = (3*d)*y + (3*b+a) := by grind

theorem translate (a b d x y j : Int) (h : a*x = d*y+b) :
    a*(x+2*d*j) = d*(y+2*a*j)+b := by grind

theorem odd_step (x y s : Nat) (h : 3*y+1 = 2^(s+1)*(2*x+1)) :
    (3*y+1)/2^(s+1) = 2*x+1 := by
  rw [h, Nat.mul_div_cancel_left _ (Nat.two_pow_pos _)]

theorem odd_slot (m y j : Nat) :
    (2*(y+m*j)+1) = 2*y+1+2*m*j := by grind

def path (y : Nat) : List Nat → Nat → Bool
  | [], x => y == x
  | g :: gs, x =>
    let z := (3*y+1)/2^g
    ((3*y+1 == 2^g*z) && (z%2 == 1) && path z gs x)

theorem triple : path 1749 [7,2,1] 47 ∧ path 1777 [2,5,3] 47 ∧
    path 1763 [1,8,1] 47 := by decide

theorem colours : ([1749,1777,1763].map (fun n : Nat => n%3)) = [0,1,2] := by
  decide

theorem centred (q hits n a b : Int) :
    q*(hits+a*b)-(n+q*b)*a = q*hits-n*a := by grind

theorem unmatched (q n t s : Nat) (h : s ≤ t) :
    n-q*t ≤ n-q*s := Nat.sub_le_sub_left (Nat.mul_le_mul_left q h) n

theorem cut (left right m : Nat) (hl : left < m) (hr : right < m) :
    left+right ≤ 2*(m-1) := by omega

theorem extend (a b d x y j g t : Int) (h : a*x = d*y+b)
    (u : g*t = 3*(x+2*d*j)+1) :
    a*g*t = 3*d*(y+2*a*j)+(3*b+a) :=
  advance _ _ _ _ _ _ _ (translate _ _ _ _ _ _ h) u

theorem pool (m n a b : Nat) (u : m ≤ a) (v : n ≤ b) :
    m+n ≤ a+b := Nat.add_le_add u v

def mag (a : Int) := if a < 0 then -a else a

theorem pool_signed (a b : Int) : mag (a+b) ≤ mag a + mag b := by
  unfold mag
  split <;> split <;> split <;> omega

theorem balance (q r : Int) : 4*r*(q-r) ≤ q*q := by
  have sq : 0 ≤ (q-2*r)*(q-2*r) := by
    by_cases h : 0 ≤ q-2*r
    · exact Int.mul_nonneg h h
    · have h' : 0 ≤ -(q-2*r) := by omega
      simpa only [Int.neg_mul_neg] using Int.mul_nonneg h' h'
  grind

theorem complement (x a b : Int) (p : mag (2*x-a) ≤ b) :
    2*mag x ≤ b+mag a := by
  unfold mag at *
  split at p <;> split <;> split <;> omega

theorem layers (w v t p j k : Int) :
    (w*t+j*p)+(v*t+k*p) = (w+v)*t+(j+k)*p := by grind

end Primorial.SiblingFibres
#print axioms Primorial.SiblingFibres.advance
#print axioms Primorial.SiblingFibres.translate
#print axioms Primorial.SiblingFibres.odd_step
#print axioms Primorial.SiblingFibres.odd_slot
#print axioms Primorial.SiblingFibres.triple
#print axioms Primorial.SiblingFibres.colours
#print axioms Primorial.SiblingFibres.centred
#print axioms Primorial.SiblingFibres.unmatched
#print axioms Primorial.SiblingFibres.cut
#print axioms Primorial.SiblingFibres.extend
#print axioms Primorial.SiblingFibres.pool
#print axioms Primorial.SiblingFibres.pool_signed
#print axioms Primorial.SiblingFibres.balance
#print axioms Primorial.SiblingFibres.complement
#print axioms Primorial.SiblingFibres.layers
