import Std
/-! CH08. Cleared finite identities for phase refinements and actual renewal.
All rates in the last checks are rationals with denominator one million. -/
namespace Primorial.RenewalWeights

def row (a c x : Nat) : Nat := if x % 3 = 0 then a else if x % 3 = 1 then c else 0

theorem three_lifts (a c x M : Nat) (hu : M%3 ≠ 0) :
    row a c x + row a c (x+M) + row a c (x+2*M) = a+c := by
  unfold row
  repeat first | split | omega

def charge (a c j : Nat) : List (Nat × Nat × Nat) → Nat
  | [] => 0
  | (x,m,b) :: xs => b * row a c (x+j*m) + charge a c j xs

def mass : List (Nat × Nat × Nat) → Nat
  | [] => 0
  | (_,_,b) :: xs => b + mass xs

theorem refinement (a c : Nat) (xs : List (Nat × Nat × Nat))
    (ok : ∀ t ∈ xs, t.2.1 % 3 ≠ 0) :
    charge a c 0 xs + charge a c 1 xs + charge a c 2 xs = (a+c) * mass xs := by
  induction xs with
  | nil => simp [charge, mass]
  | cons t ts ih =>
    obtain ⟨x,m,b⟩ := t
    have hu : m%3 ≠ 0 := ok (x,m,b) (by simp)
    have h := ih (fun t ht => ok t (by simp [ht]))
    have h' := congrArg (fun z => b * z) (three_lifts a c x m hu)
    simp only [charge,mass,Nat.zero_mul,Nat.add_zero,Nat.one_mul]
    grind

theorem diagonal (d r : Nat) :
    2^d * 3^(r+1) * 2 = 2^(d+1) * 3^r * 3 := by
  simp only [Nat.pow_succ]
  grind

theorem signed_pair (x : Int) :
    2*(4*x+1)-1 = 2*(4*x-1)+3 ∧ 2*(2*x+1)-1 = 2*(2*x-1)+3 := by omega

theorem shifted_pair (z a b : Int) (ha : 3*a = 4*z-1)
    (hb : 3*b = 4*(64*z+21)-1) : b = 64*a + 49 := by omega

theorem two_runs (U V : Int) :
    4 * (2*(16*U-1)*4*V - 3) = 512*U*V - 32*V - 12 := by grind

theorem tail_product (q a b n m : Nat) :
    q^(a*n+b*(n+m)) = (q^(a+b))^n * (q^b)^m := by
  rw [← Nat.pow_mul, ← Nat.pow_mul, ← Nat.pow_add]
  congr 1
  grind

def tail (r a b c : Int) := r*c + r^2*b + r^3*a

theorem rotate (r a b c : Int) :
    tail r a b c = r*((1-r^3)*c + tail r c a b) := by
  simp only [tail,Int.pow_succ,Int.pow_zero]
  grind

theorem tail_mass (r a b c : Int) :
    tail r a b c + tail r c a b + tail r b c a = (r+r^2+r^3)*(a+b+c) := by
  unfold tail
  grind

theorem colour_bound (a c W A C L T : Nat) (ha : A*L ≤ W*T) (hc : C*L ≤ W*T) :
    (a*A+c*C)*L ≤ (a+c)*(W*T) := by
  rw [Nat.add_mul, Nat.add_mul, Nat.mul_assoc a, Nat.mul_assoc c]
  exact Nat.add_le_add (Nat.mul_le_mul_left _ ha) (Nat.mul_le_mul_left _ hc)

def box (n d lo hi : Nat) :=
  lo^8 * d^9 < n^9 * 1000000^8 ∧ n^9 * 1000000^8 < hi^8 * d^9

theorem exponents :
    box 3 2 1577984 1577985 ∧ box 3 4 723508 723509 ∧
    box 1 4 210224 210225 ∧ box 128 127 1008862 1008863 := by unfold box; decide

theorem contraction :
    34 * (1577985+723509) * 1008863 < 100 * (1000000-210225) * 1000000 ∧
    35 * (1577984+723508) > 100 * (1000000-210224) := by decide

#print axioms refinement
#print axioms two_runs
#print axioms tail_product
#print axioms rotate
#print axioms exponents
#print axioms contraction
end Primorial.RenewalWeights

#print axioms Primorial.RenewalWeights.shifted_pair
