import Std

/-! CH09. All values in this file are in odd coordinates.
The output of run is (current odd, V count, A count, C count, peak odd). -/
namespace Primorial.RollPhase

def run : List Char → Nat → Nat → Nat → Nat → Nat → Option (Nat × Nat × Nat × Nat × Nat)
  | [], x, v, a, c, peak => some (x,v,a,c,peak)
  | op :: rest, x, v, a, c, peak =>
    if op = 'V' then
      let y := 4*x+1
      run rest y (v+1) a c (max peak y)
    else if op = 'A' ∧ x%3 = 2 then
      let y := (2*x-1)/3
      run rest y v (a+1) c (max peak y)
    else if op = 'C' ∧ x%3 = 1 ∧ x ≠ 1 then
      let y := (4*x-1)/3
      run rest y v a (c+1) (max peak y)
    else none

def walk (w : String) := run w.toList 1 0 0 0 1
def pivot := "VAVVAAAVCVCCCVAAAAVAAAAACACAAAVCAAACAACAC"

theorem path121 : walk pivot = some (121,8,23,10,3077) := by
  decide +kernel

theorem path161 : walk (pivot ++ "C") = some (161,8,23,11,3077) := by
  decide +kernel

theorem path31 : walk (pivot ++ "CAAAA") = some (31,8,27,11,3077) := by
  decide +kernel

theorem path27 : walk (pivot ++ "CAAAACA") = some (27,8,28,12,3077) := by
  decide +kernel

theorem path485 : walk (pivot ++ "V") = some (485,9,23,10,3077) := by
  decide +kernel

theorem path63 : walk (pivot ++ "VAAAAA") = some (63,9,28,10,3077) := by
  decide +kernel

theorem trit_depths :
    2*121+1 = 3^5 ∧ 161+1 = 2*3^4 ∧ 485+1 = 2*3^5 ∧
    ¬ 3^5 ∣ 161+1 ∧ ¬ 3^6 ∣ 485+1 := by decide

theorem split (x c v : Int) (hc : 3*c = 4*x-1) (hv : v = 4*x+1) :
    3*(c+1) = v+1 ∧ v+1 = 2*(2*x+1) := by omega

theorem rollA (x y q t : Int) (ha : 3*y = 2*x-1) (h : x+1 = 3*q*t) :
    y+1 = 2*q*t := by grind

theorem rollC (x y q t : Int) (hc : 3*y = 4*x-1) (h : x-1 = 3*q*t) :
    y-1 = 4*q*t := by grind

def vertical : Nat → Int
  | 0 => 1
  | n+1 => 4*vertical n+1

theorem clock (m : Nat) : 3*(vertical m + 1) = 2*(2^(2*m+1)+1) := by
  induction m with
  | zero => decide
  | succ m ih =>
    rw [vertical, show 2*(m+1)+1 = 2*m+1+2 by omega, Int.pow_add]
    grind

theorem half_power (r : Nat) :
    3*(3:Int)^r ∣ (2:Int)^(3^r)+1 := by
  induction r with
  | zero => decide
  | succ r ih =>
    obtain ⟨k,hk⟩ := ih
    rw [Int.pow_succ, Nat.pow_succ, Int.pow_mul]
    refine ⟨k*(1 - 3*3^r*k + 3*(3^r)^2*k^2), ?_⟩
    rw [show (2:Int)^(3^r) = 3*3^r*k - 1 by omega]
    grind

theorem half_hit (r m : Nat) (hm : 2*m+1 = 3^r) :
    (3:Int)^r ∣ vertical m + 1 := by
  obtain ⟨k,hk⟩ := half_power r
  have hc := clock m
  rw [hm, hk] at hc
  exact ⟨2*k, by grind⟩

theorem first_hit (r m : Nat) (hm : 2*m+1 = 3^r)
    (period : ∀ i j : Nat, i < 3^r → j < 3^r →
      (3:Int)^r ∣ vertical i - vertical j → i = j) :
    (3:Int)^r ∣ vertical m + 1 ∧
    ∀ i < m, ¬ (3:Int)^r ∣ vertical i + 1 := by
  have hit := half_hit r m hm
  refine ⟨hit, ?_⟩
  intro i hi h
  have eq := period i m (by omega) (by omega) (by
    obtain ⟨a,ha⟩ := h
    obtain ⟨b,hb⟩ := hit
    exact ⟨a-b, by grind⟩)
  omega


theorem path3077 : walk "VAVVAAAVCVCCCV" = some (3077,6,4,4,3077) := by
  decide +kernel

theorem path1619 : walk "VAVVAAAVCVCCCVAAAAVA" = some (1619,7,9,4,3077) := by
  decide +kernel

theorem path1457 : walk "VAVCAAVAVAVCVC" = some (1457,6,5,3,1457) := by
  decide +kernel

theorem six_trits : 1457+1 = 2*3^6 ∧ ¬ 3^7 ∣ 1457+1 := by decide

theorem four_steps :
    run "AAAA".toList 3077 0 0 0 3077 = some (607,0,4,0,3077) ∧
    run "AAAA".toList 1619 0 0 0 1619 = some (319,0,4,0,1619) ∧
    run "AAAA".toList 161 0 0 0 161 = some (31,0,4,0,161) := by
  decide +kernel

theorem progression (i : Nat) :
    3^4*((31 + 288*i)+1) = 2^4*((161 + 1458*i)+1) := by grind

def tick (n x q : Nat) : Bool := 4^(n+1) % (3*q) == (3*x+1) % (3*q)

theorem one_phase :
    tick 40 3077 729 ∧ tick 40 1619 729 ∧ tick 40 161 729 := by
  decide +kernel

theorem three_lifts :
    tick 40 3077 2187 ∧ tick 769 1619 2187 ∧ tick 1498 161 2187 := by
  decide +kernel

theorem vertical_costs :
    tick 40 161 81 ∧ tick 121 485 243 ∧ tick 364 1457 729 ∧
    tick 192 31 243 ∧ tick 107 27 243 := by
  decide +kernel

theorem complement (D a : Int) (ha : 0 ≤ a) (hb : a < D) :
    0 ≤ D-1-a ∧ D-1-a < D ∧ -(D-1-a) = a-(D-1) := by omega

theorem signed_shift (s D t u : Int) :
    (s*D)*(t+u) = s*D*t+s*D*u := by grind


/-- False on exhaustion. True requires closure of every branch within the fuel. -/
def avoid (q : Nat) : Nat → Nat → Nat → Bool
  | 0, _, _ => false
  | k+1, x, v =>
    ((x+1)%q != 0) &&
    (v == 0 || avoid q k (4*x+1) (v-1)) &&
    (if x%3 == 2 then avoid q k ((2*x-1)/3) v
     else if x%3 == 1 && x != 1 then avoid q k ((4*x-1)/3) v
     else true)

theorem five_v_exclusion : avoid 243 32 1 5 = true := by
  decide +kernel

end Primorial.RollPhase

#print axioms Primorial.RollPhase.path121
#print axioms Primorial.RollPhase.path161
#print axioms Primorial.RollPhase.path31
#print axioms Primorial.RollPhase.path27
#print axioms Primorial.RollPhase.path485
#print axioms Primorial.RollPhase.path63
#print axioms Primorial.RollPhase.trit_depths
#print axioms Primorial.RollPhase.split
#print axioms Primorial.RollPhase.rollA
#print axioms Primorial.RollPhase.rollC
#print axioms Primorial.RollPhase.clock
#print axioms Primorial.RollPhase.half_power
#print axioms Primorial.RollPhase.half_hit
#print axioms Primorial.RollPhase.first_hit
#print axioms Primorial.RollPhase.path3077
#print axioms Primorial.RollPhase.path1619
#print axioms Primorial.RollPhase.path1457
#print axioms Primorial.RollPhase.six_trits
#print axioms Primorial.RollPhase.four_steps
#print axioms Primorial.RollPhase.progression
#print axioms Primorial.RollPhase.one_phase
#print axioms Primorial.RollPhase.three_lifts
#print axioms Primorial.RollPhase.vertical_costs
#print axioms Primorial.RollPhase.complement
#print axioms Primorial.RollPhase.signed_shift
#print axioms Primorial.RollPhase.five_v_exclusion
