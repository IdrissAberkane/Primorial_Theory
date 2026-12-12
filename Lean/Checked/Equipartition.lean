import Std

/-!
CH02. Clearing the factor 6 in the cycle correlations and the factor 2^k
in the Boolean transform leaves an argument over integers. A mask is a list
of bits in a fixed order on the prime support.
-/

namespace Primorial.Equipartition

/-- Subtract the cycle loss from the total centred energy, both scaled by 6. -/
theorem cycle_correlation (Q R : Int) :
    (Q*R)^2-1 - (Q^2-1)*(R^2-1) = (Q^2-1) + (R^2-1) := by
  grind

/-- Jordan mass at exponent zero and at each subsequent exponent. -/
def jordan (q : Int) : Nat → Int
  | 0 => 1
  | i+1 => (q^i)^2 * (q^2-1)

theorem jordan_sum (q : Int) (n : Nat) :
    ((List.range (n+1)).map (jordan q)).sum = (q^n)^2 := by
  induction n with
  | zero => simp [jordan]
  | succ n ih =>
    rw [List.range_succ, List.map_append, List.sum_append, ih]
    simp only [List.map_cons, List.map_nil, List.sum_cons, List.sum_nil,
      Int.add_zero, jordan, Int.pow_succ q n]
    grind

theorem scalar_sum (a : Int) (xs : List Int) :
    (xs.map (fun x => x*a)).sum = xs.sum * a := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, ih, Int.add_mul]

/-- Every axis is (base, greatest exponent). -/
def modulus : List (Int × Nat) → Int
  | [] => 1
  | (q,n)::xs => q^n * modulus xs

/-- Iterate the divisor sum, allowing all exponents from zero to the ceiling. -/
def mass : List (Int × Nat) → Int
  | [] => 1
  | (q,n)::xs =>
    ((List.range (n+1)).map fun i => jordan q i * mass xs).sum

theorem grid_sum (xs : List (Int × Nat)) : mass xs = (modulus xs)^2 := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    obtain ⟨q,n⟩ := x
    rw [mass, modulus]
    change ((List.range (n+1)).map ((fun a => a * mass xs) ∘ jordan q)).sum = _
    rw [← List.map_map,
      scalar_sum, jordan_sum, ih]
    grind

/-- A nonempty support contained entirely on one side of a split
    contributes its Jordan mass. The all-zero tuple is excluded on each side. -/
theorem split_sum (left right : List (Int × Nat)) :
    let Q := modulus left
    let R := modulus right
    (Q*R)^2-1 - (Q^2-1)*(R^2-1) = (mass left - 1) + (mass right - 1) := by
  rw [grid_sum, grid_sum]
  exact cycle_correlation _ _

/-- For n positive, sum over all positive divisors, isolating the top term. -/
def divisorSum (f : Nat → Int) (n : Nat) : Int :=
  f n + (((List.range n).filter fun i => decide (0 < i ∧ i ∣ n)).map f).sum

theorem divisor_recovery (f g : Nat → Int) (d : Nat)
    (h : ∀ n, n ∣ d → divisorSum f n = divisorSum g n) :
    f d = g d := by
  induction d using Nat.strongRecOn with
  | ind d ih =>
    have htop := h d (Nat.dvd_refl _)
    let ds := (List.range d).filter fun i => decide (0 < i ∧ i ∣ d)
    have htail : ds.map f = ds.map g := by
      apply List.map_congr_left
      intro i hi
      obtain ⟨hlt, hd⟩ := List.mem_filter.mp hi
      have hid : i ∣ d := (of_decide_eq_true hd).2
      exact ih i (List.mem_range.mp hlt) (fun n hn => h n (Nat.dvd_trans hn hid))
    change f d + (ds.map f).sum = g d + (ds.map g).sum at htop
    rw [htail] at htop
    omega

def sign (a : Bool) : Int := if a then -1 else 1

/-- Unnormalised Walsh coefficient. Branch on each input bit s.
    The second branch has weight minus one precisely when the mask selects s. -/
def walsh : List Bool → (List Bool → Int) → Int
  | [], f => f []
  | a::as, f => walsh as (fun s => f (false::s)) +
      sign a * walsh as (fun s => f (true::s))

theorem walsh_add (as : List Bool) (f g : List Bool → Int) :
    walsh as (fun s => f s + g s) = walsh as f + walsh as g := by
  induction as generalizing f g with
  | nil => rfl
  | cons a as ih =>
    simp only [walsh]
    rw [ih (fun s => f (false::s)) (fun s => g (false::s)),
        ih (fun s => f (true::s)) (fun s => g (true::s))]
    grind

theorem walsh_zero (as : List Bool) : walsh as (fun _ => 0) = 0 := by
  induction as with
  | nil => rfl
  | cons a as ih => simp [walsh, ih]

theorem walsh_scale (as : List Bool) (a : Int) (f : List Bool → Int) :
    walsh as (fun s => a * f s) = a * walsh as f := by
  induction as generalizing f with
  | nil => rfl
  | cons b as ih =>
    simp only [walsh]
    rw [ih (fun s => f (false::s)), ih (fun s => f (true::s))]
    grind

/-- A second transform recovers each input times the size of the cube. -/
theorem walsh_twice (as : List Bool) (f : List Bool → Int) :
    walsh as (fun s => walsh s f) = 2^as.length * f as := by
  induction as generalizing f with
  | nil => simp [walsh]
  | cons a as ih =>
    let f0 := fun s : List Bool => f (false::s)
    let f1 := fun s : List Bool => f (true::s)
    have step (b : Bool) :
        walsh as (fun s => walsh (b::s) f) =
          2^as.length * f0 as + sign b * (2^as.length * f1 as) := by
      change walsh as (fun s => walsh s f0 + sign b * walsh s f1) = _
      rw [walsh_add, walsh_scale, ih f0, ih f1]
    rw [walsh, step, step, List.length_cons, Int.pow_succ]
    cases a <;> simp only [sign, f0, f1, Bool.false_eq_true, ite_false, ite_true] <;> grind

/-- Product of local weights, choosing the indicated entry on each axis. -/
def cell : List (Int × Int) → List Bool → Int
  | [], [] => 1
  | (x,y)::ps, b::bs => (if b then y else x) * cell ps bs
  | _, _ => 0

def factor : List (Int × Int) → List Bool → Int
  | [], [] => 1
  | (x,y)::ps, b::bs => (x + sign b * y) * factor ps bs
  | _, _ => 0

theorem walsh_product (as : List Bool) (ps : List (Int × Int)) :
    walsh as (cell ps) = factor ps as := by
  induction as generalizing ps with
  | nil => cases ps <;> rfl
  | cons a as ih =>
    cases ps with
    | nil => simp [walsh, cell, walsh_zero, factor]
    | cons p ps =>
      obtain ⟨x,y⟩ := p
      change walsh as (fun s => x * cell ps s) +
        sign a * walsh as (fun s => y * cell ps s) = (x + sign a * y) * factor ps as
      rw [walsh_scale, walsh_scale, ih]
      grind

/-- Point mass J at the all-b vertex of a cube. -/
def spike (b : Bool) (J : Int) : List Bool → Int
  | [] => J
  | s::ss => if s = b then spike b J ss else 0

def degree : List Bool → Nat
  | [] => 0
  | a::as => if a then degree as + 1 else degree as

theorem empty_vertex (as : List Bool) (J : Int) :
    walsh as (spike false J) = J := by
  induction as with
  | nil => rfl
  | cons a as ih => simp [walsh, spike, walsh_zero, ih]

theorem full_vertex (as : List Bool) (J : Int) :
    walsh as (spike true J) = (-1 : Int) ^ degree as * J := by
  induction as with
  | nil => simp [walsh, spike, degree]
  | cons a as ih =>
    cases a <;> simp [walsh, spike, walsh_zero, ih, degree, sign, Int.pow_succ]
    grind

theorem parity_power (n : Nat) :
    (-1 : Int)^n = if n % 2 = 0 then 1 else -1 := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [Int.pow_succ, ih]
    split <;> split <;> omega

/-- Two equal endpoint correlations contribute twice their value
    to every even parity and nothing to every odd parity. -/
theorem equipartition (as : List Bool) (J : Int) :
    walsh as (fun s => spike false J s + spike true J s) =
      if degree as % 2 = 0 then 2 * J else 0 := by
  rw [walsh_add, empty_vertex, full_vertex, parity_power]
  split <;> omega

/-- C and G are the observed and predicted correlations, each scaled to
    integers. Match all cumulative divisor sums, then transform the top layer. -/
theorem recover_parities (d : Nat) (C G : Nat → List Bool → Int)
    (as : List Bool) (J : Int)
    (hsums : ∀ s n, n ∣ d →
      divisorSum (fun i => C i s) n = divisorSum (fun i => G i s) n)
    (htop : ∀ s, G d s = spike false J s + spike true J s) :
    walsh as (C d) = if degree as % 2 = 0 then 2 * J else 0 := by
  have hc : C d = fun s => spike false J s + spike true J s := by
    funext s
    exact (divisor_recovery (fun i => C i s) (fun i => G i s) d (hsums s)).trans (htop s)
  rw [hc, equipartition]

#print axioms cycle_correlation
#print axioms jordan_sum
#print axioms scalar_sum
#print axioms grid_sum
#print axioms split_sum
#print axioms divisor_recovery
#print axioms walsh_add
#print axioms walsh_zero
#print axioms walsh_scale
#print axioms walsh_twice
#print axioms walsh_product
#print axioms empty_vertex
#print axioms full_vertex
#print axioms parity_power
#print axioms equipartition
#print axioms recover_parities

end Primorial.Equipartition
