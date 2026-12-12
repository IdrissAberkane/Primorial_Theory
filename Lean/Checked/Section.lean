import Std

/-!
CH03. Enumerate the reduced ACV section of exact V count v in odd coordinates.
Each vertex is (x,k) with k the horizontal count. All reductions use the kernel.
-/

namespace Primorial.Section

structure Census where
  size : Nat
  top : Nat
  leaders : List Nat
  deep : List (Nat × Nat)
  deriving DecidableEq, Repr

def singleton (x k : Nat) : Option Census :=
  some ⟨1, k, [x], if k ≥ 38 then [(x,k)] else []⟩

def combine : Option Census → Option Census → Option Census
  | some p, some q =>
    let leaders := if p.top < q.top then q.leaders
                   else if q.top < p.top then p.leaders
                   else p.leaders ++ q.leaders
    some ⟨p.size + q.size, max p.top q.top, leaders, p.deep ++ q.deep⟩
  | _, _ => none

-- Fuel counts available X steps. A live vertex at fuel zero invalidates the census.
def chain (visit : Nat → Nat → Option Census) : Nat → Nat → Nat → Option Census
  | 0, x, k => if x % 3 = 0 then visit x k else none
  | fuel+1, x, k =>
    if x % 3 = 0 then visit x k
    else
      let y := if x % 3 = 1 then (4*x-1)/3 else (2*x-1)/3
      combine (visit x k) (chain visit fuel y (k+1))

-- Visit a complete horizontal string after each V, continuing from every vertex.
def walk : Nat → Nat → Nat → Option Census
  | 0, x, k => singleton x k
  | v+1, x, k => chain (walk v) 41 (4*x+1) k

def row (v : Nat) := walk v 1 0

set_option maxHeartbeats 2000000

theorem fuel_guard :
    chain singleton 0 5 0 = none ∧
    chain singleton 0 3 1 = some ⟨1, 1, [3], []⟩ ∧
    chain singleton 1 5 0 = row 1 := by
  decide +kernel

theorem row0 : row 0 = some ⟨1, 0, [1], []⟩ := by
  decide +kernel

theorem row1 : row 1 = some ⟨2, 1, [3], []⟩ := by
  decide +kernel

theorem row2 : row 2 = some ⟨6, 5, [9], []⟩ := by
  decide +kernel

theorem row3 : row 3 = some ⟨18, 9, [57], []⟩ := by
  decide +kernel

theorem row4 : row 4 = some ⟨41, 12, [135], []⟩ := by
  decide +kernel

theorem row5 : row 5 = some ⟨130, 21, [897], []⟩ := by
  decide +kernel

theorem row6 : row 6 = some ⟨399, 31, [993], []⟩ := by
  decide +kernel

theorem row7 : row 7 = some ⟨1186, 34, [4719], []⟩ := by
  decide +kernel

theorem row8 :
    row 8 = some ⟨3591, 40, [27], [(31,38), (41,39), (27,40)]⟩ := by
  decide +kernel

#print axioms fuel_guard
#print axioms row0
#print axioms row1
#print axioms row2
#print axioms row3
#print axioms row4
#print axioms row5
#print axioms row6
#print axioms row7
#print axioms row8

end Primorial.Section
