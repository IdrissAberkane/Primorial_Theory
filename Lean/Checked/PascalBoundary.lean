import Std

/-! Legal ACV budget layers. Count differences use the odd coordinate. -/
namespace Primorial.PascalBoundary

theorem cut (v a h R : Nat) (hv : a+3*(h+R) ≤ v) :
    v-(a+3*(h+R))+3*R = v-(a+3*h) := by omega

theorem first_launch (x y m h k : Int)
    (hy : 3*y=m*x-1) (hk : 3*k=m*(x+3*h)-1) :
    k-y=m*h := by grind

theorem trit (a b c : Int) :
    (3*a-(a+b+c)) + (3*c-(a+b+c)) + (3*b-(a+b+c)) = 0 := by omega

theorem third_copy (a b c : Int) (h : a+b+c=0) :
    a+b = -c := by omega

def active (R u : Nat) := min R (min u (3*R-u))

theorem active_count (R u : Nat) (h : u ≤ 3*R) :
    active R u = if u ≤ R then u else if u ≤ 2*R then R else 3*R-u := by
  unfold active
  split
  · omega
  · split <;> omega

theorem fold_bound {a b c B : Int} (h : a+b+c=0) (hc : -B ≤ c ∧ c ≤ B) :
    -B ≤ a+b ∧ a+b ≤ B := by omega

theorem triangle_energy (a b c : Int) :
    (2*a-b-c)^2+(2*b-c-a)^2+(2*c-a-b)^2 =
      3*((a-b)^2+(b-c)^2+(c-a)^2) := by grind

theorem triangle_cost (x y B : Int) (hx : 0 ≤ x) (hy : 0 ≤ y) (h : x+y ≤ B) :
    x^2+y^2+(x+y)^2 ≤ 2*B^2 := by
  have h₁ := Int.mul_nonneg hx hy
  have h₂ := Int.mul_self_le_mul_self (show 0 ≤ x+y by omega) h
  grind

theorem degree_step (k : Nat) :
    2*k+k*(k-1) = (k+1)*k := by
  rw [Nat.mul_sub, Nat.mul_one, Nat.add_mul, Nat.one_mul]
  by_cases hk : k = 0
  · subst k; decide
  have h := Nat.mul_le_mul_left k (show 1 ≤ k by omega)
  rw [Nat.mul_one] at h
  omega

theorem flip (t P : Int) (h : 0 ≤ t ∧ t < P) (n : Int) (hn : 0 ≤ n) :
    t - (n+1)*P < 0 := by
  have := Int.mul_nonneg hn (show 0 ≤ P by omega)
  rw [Int.add_mul,Int.one_mul]
  omega

theorem relative_sign (k : Nat) (v n : Int)
    (h : -v = (-1 : Int)^(k+1)*n) : v = (-1 : Int)^k*n := by
  rw [Int.pow_succ] at h
  grind

theorem flip_lift (t P m n : Int) :
    t - (n+1)*P = -m ↔ m = n*P + (P-t) := by
  rw [Int.add_mul,Int.one_mul]
  omega

theorem strict_waits (ts : List Nat) (h : ∀ t ∈ ts, 0 < t) :
    ts.length ≤ ts.sum := by
  induction ts with
  | nil => simp
  | cons a xs ih =>
    have := ih (fun t ht => h t (by simp [ht]))
    have := h a (by simp)
    rw [List.sum_cons, List.length_cons]
    omega

theorem blocked_next (y : Int) (hy : 4*y+1 = 1) :
    (2*y-1)%3 ≠ 0 ∧ (4*y-1)%3 ≠ 0 := by omega

theorem blocked_forward : (2*3-1)%3 ≠ 0 ∧ (4*3-1)%3 ≠ 0 := by decide

theorem shared_window (d m k : Nat) (h : m ≤ k) (hd : d ≤ m+1) :
    d ≤ k ∨ d = k+1 := by omega

theorem borrowed (x : Int) (h : (8*x+3)%9 = 0) : x%9 = 3 := by omega

def orbit (F : Nat → Int) (i : Nat) (R : Nat) : Nat → Int
  | 0 => 0
  | n+1 => orbit F i R n + F (i+n*R)

theorem erase_three (F : Nat → Int) (i R n : Nat)
    (h : ∀ j, F j + F (j+R) + F (j+2*R) = 0) :
    orbit F i R (n+3) = orbit F i R n := by
  rw [orbit, orbit, orbit, Nat.add_mul, Nat.add_mul, Nat.one_mul]
  rw [← Nat.add_assoc, ← Nat.add_assoc]
  have := h (i+n*R)
  omega

end Primorial.PascalBoundary
#print axioms Primorial.PascalBoundary.cut
#print axioms Primorial.PascalBoundary.first_launch
#print axioms Primorial.PascalBoundary.trit
#print axioms Primorial.PascalBoundary.third_copy
#print axioms Primorial.PascalBoundary.active_count
#print axioms Primorial.PascalBoundary.fold_bound
#print axioms Primorial.PascalBoundary.triangle_energy
#print axioms Primorial.PascalBoundary.triangle_cost
#print axioms Primorial.PascalBoundary.degree_step
#print axioms Primorial.PascalBoundary.flip
#print axioms Primorial.PascalBoundary.relative_sign
#print axioms Primorial.PascalBoundary.flip_lift
#print axioms Primorial.PascalBoundary.strict_waits
#print axioms Primorial.PascalBoundary.blocked_next
#print axioms Primorial.PascalBoundary.blocked_forward
#print axioms Primorial.PascalBoundary.shared_window
#print axioms Primorial.PascalBoundary.borrowed
#print axioms Primorial.PascalBoundary.erase_three
