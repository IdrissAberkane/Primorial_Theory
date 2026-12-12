import Std

/-! CH09. Births, positive representatives and mirror rails in u = (x+1)/2. -/
namespace Primorial.Extremum

abbrev Row := Nat × Nat × Nat × Nat

/-- After the initial V, collect (depth, Vs, cost, u) of each deep birth.
The remaining length is fuel. Try the horizontal continuation first. -/
def scan : Nat → Nat → Nat → Nat → Nat → List Row
  | 0, _, _, _, _ => []
  | f+1, u, v, k, e =>
    (if u % 3 < 2 then
       let w := if u % 3 = 0 then 2*u/3 else (4*u-1)/3
       let h := e+1+u%3
       let tail := scan f w v (k+1) h
       if 34 ≤ k+1 then (k+1,v,h,w) :: tail else tail
     else []) ++
    (if v < 8 then scan f (4*u-1) (v+1) k (e+2) else [])

def frontier : List Row :=
  [(34,7,66,2360), (35,8,70,12585), (36,8,71,8390), (34,8,67,4720),
   (35,8,69,6293), (34,8,68,9417), (35,8,69,6278), (34,8,67,4709),
   (34,8,67,4710), (35,8,68,3140), (34,8,66,2358), (35,8,67,1572),
   (36,8,68,1048), (37,8,70,1397), (34,8,69,18929), (34,8,72,155345),
   (34,8,61,81), (35,8,62,54), (36,8,63,36), (37,8,64,24), (38,8,65,16),
   (39,8,67,21), (40,8,68,14)]

set_option maxHeartbeats 4000000 in
set_option maxRecDepth 8192 in
theorem frontier_check : scan 48 3 1 0 2 = frontier := by
  decide +kernel

theorem at_seven :
    (scan 48 3 1 0 2).filter (fun t => t.2.1 ≤ 7) = [(34,7,66,2360)] := by
  rw [frontier_check]
  decide

theorem last_three :
    (scan 48 3 1 0 2).filter (fun t => t.1 ≥ 38) =
      [(38,8,65,16), (39,8,67,21), (40,8,68,14)] := by
  rw [frontier_check]
  decide

theorem no_next_depth : (scan 48 3 1 0 2).all (fun t => t.1 < 41) = true := by
  rw [frontier_check]
  decide

theorem length_limit (k v : Nat) (hk : k ≤ 41) (hv : v ≤ 8) :
    k + v - 1 ≤ 48 := by omega

theorem one_slot (q b j M : Nat) (h : b + q*j ≤ M) (hM : M < b + q) :
    j = 0 := by
  by_cases hn : j = 0
  · exact hn
  have p := Nat.mul_le_mul_left q (show 1 ≤ j by omega)
  rw [Nat.mul_one] at p
  omega

theorem last_caps :
    2^65 / 3^38 = (27 : Nat) ∧ 2^67 / 3^39 = (36 : Nat) ∧
    2^68 / 3^40 = (24 : Nat) ∧ 385*2^46 / 3^32 = (14 : Nat) := by
  decide +kernel

theorem two_trits (a b c : Nat)
    (ha : a ≤ 27 ∧ a%9 = 7 ∧ a%2 = 0)
    (hb : b ≤ 36 ∧ b%9 = 3 ∧ b%4 = 1)
    (hc : c ≤ 24 ∧ c%9 = 5 ∧ c%2 = 0) :
    a = 16 ∧ b = 21 ∧ c = 14 := by omega

theorem undo_A (a z : Nat) (h : 3*z = 2*a) :
    z%2 = 0 ∧ 3*(z/2) = a := by omega

theorem undo_C (a z : Nat) (h : 3*z+1 = 4*a) :
    z%4 = 1 ∧ (3*z+1)/4 = a := by omega

theorem undo_V (a z : Nat) (h : z+1 = 4*a) :
    z%4 = 3 ∧ (z+1)/4 = a := by omega

theorem factor_run (m b : Nat) :
    3^b * (2^b*m) = 2^b * (3^b*m) := by
  rw [← Nat.mul_assoc, Nat.mul_comm (3^b), Nat.mul_assoc]

/-- Decode one letter and charge its exact cost, stopping only at the root.
    An exhausted fuel supply away from 1 gives none. -/
def decode : Nat → Nat → Nat → Nat → Nat → Option (Nat × Nat × Nat)
  | 0, u, k, v, e => if u = 1 then some (k,v,e) else none
  | f+1, u, k, v, e =>
    if u = 1 then some (k,v,e)
    else if u%2 = 0 then decode f (3*(u/2)) (k+1) v (e+1)
    else if u%4 = 1 then decode f ((3*u+1)/4) (k+1) v (e+2)
    else decode f ((u+1)/4) k (v+1) (e+2)

theorem tied_addresses :
    decode 83 40574 0 0 0 = some (70,13,127) ∧
    decode 83 593953622 0 0 0 = some (70,13,141) := by
  decide +kernel

theorem first_rail :
    decode 9 41 0 0 0 = some (5,4,14) ∧
    decode 13 385 0 0 0 = some (8,5,22) := by
  decide +kernel

theorem ascending_depths :
    4*385 - 1 = (3:Nat)^4*19 ∧ 2^4*19 = (304:Nat) ∧
    4*304 - 1 = (3:Nat)^5*5 ∧ 2^5*5 = (160:Nat) := by
  decide

theorem mirror_pair (r m : Nat) (hr : 1 ≤ r) :
    (2:Nat)^r*m = 2*(2^(r-1)*m) := by
  have h : r = r-1+1 := by omega
  calc 2^r*m = 2^(r-1+1)*m := by exact congrArg (fun n => 2^n*m) h
       _ = 2*(2^(r-1)*m) := by rw [Nat.pow_succ, Nat.mul_comm _ 2, Nat.mul_assoc]

/-- Validate a list of (depth, core, upper rail?) rows and return
the endpoint and total charges (k,v,e). -/
def rails : List (Nat × Nat × Bool) → Nat → Nat → Nat → Nat → Option Row
  | [], u, k, v, e => some (k,v,e,u)
  | (r,m,upper)::rest, u, k, v, e =>
    if 3^r*m+1 ≠ 4*u ∨ m%3 = 0 then none
    else if upper then rails rest (2^r*m) (k+r) (v+1) (e+r+2)
    else if r = 0 ∨ u = 1 then none
    else rails rest (2^(r-1)*m) (k+r) v (e+r+1)

def staircase : List (Nat × Nat × Bool) :=
  [(4,19,true), (5,5,true), (2,71,false), (4,7,false), (0,223,true),
   (4,11,false), (3,13,false), (2,23,false), (1,61,false), (5,1,false),
   (2,7,false)]

theorem whole_staircase :
    rails staircase 385 0 0 0 = some (32,3,46,14) := by
  decide +kernel

theorem last_mirrors :
    rails [(5,1,false)] 61 0 0 0 = some (5,0,6,16) ∧
    rails [(5,1,true)] 61 0 0 0 = some (5,1,7,32) ∧
    rails [(2,7,false)] 16 0 0 0 = some (2,0,3,14) ∧
    rails [(2,7,true)] 16 0 0 0 = some (2,1,4,28) := by
  decide +kernel

#print axioms frontier_check
#print axioms at_seven
#print axioms last_three
#print axioms no_next_depth
#print axioms length_limit
#print axioms one_slot
#print axioms last_caps
#print axioms two_trits
#print axioms undo_A
#print axioms undo_C
#print axioms undo_V
#print axioms factor_run
#print axioms tied_addresses
#print axioms first_rail
#print axioms ascending_depths
#print axioms mirror_pair
#print axioms whole_staircase
#print axioms last_mirrors

end Primorial.Extremum
