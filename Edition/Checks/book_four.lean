import Std
namespace Primorial.Edition.BookFour

-- Numerators for a sorted three-way exchange.
theorem ordered_trits (x y z : Nat) (xy : x ≤ y) (yz : y ≤ z) :
    (y - x) + (z - x) + (z - y) = 2 * (z - x) := by omega

-- One retained ancestor label. m and n are masses of that label in the
-- endpoint and ancestor laws, c is the chance of an all-V suffix.
theorem exchange (m n c : Rat) :
    c * m * (1 - c) - c * (n - c * m) = c * (m - n) := by grind

def legalStep (b y : Nat) : Bool := (b*y) % 3 == 1

def two (y : Nat) : List (Nat × Nat) :=
  [2,4].flatMap fun b =>
    if legalStep b y then
      ([2,4].filter fun d => legalStep d ((b*y - 1)/3)).map fun d => (b,d)
    else []

-- A has b = 2 and C has b = 4. The list is indexed by residues mod 9.
example : (List.range 9).map two =
    [[], [(4,4)], [(2,4)], [], [(4,2)], [], [], [], [(2,2)]] := by decide +kernel

-- Two-step upper bound with denominators cleared.
example : 4*(5^2*14^4 + 8*16^2*14^4 + 11^4*16^2*5^2) <
          3*16^2*5^2*14^4 := by decide +kernel

-- A common binary marginal forces a checkerboard of signed changes.
theorem checkerboard (a b c d : Int) (row : a+b=0) (col : a+c=0)
    (row' : c+d=0) : a = d ∧ b = -d ∧ c = -d := by omega

-- Reversibility and the smallest broken adjacency in the two-ray law.
example : (2/3 : Rat)*(1/4) = (1/3)*(1/2) := by decide +kernel
example : (2 : Rat)*(2/(9*4) - 2/(9*16)) = 1/12 := by decide +kernel
example : (3/4 : Rat)*(1/2) - (1/4)*(1/2) = 1/4 := by decide +kernel

end Primorial.Edition.BookFour
