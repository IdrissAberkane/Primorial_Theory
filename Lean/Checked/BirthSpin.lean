import Std

/-! Local identities for the two spin endpoints and the moving square cutoff. -/
namespace Primorial.BirthSpin

def height (q r : Int) : Int := if r = 0 then 0 else min (r-1) (q-r)

theorem spin_primitive (q r : Int) (lo : 0 ≤ r) (hi : r < q) (odd : 2*r ≠ q) :
    height q r = min r (q-r) - (if 0 < r ∧ 2*r < q then 1 else 0) := by
  unfold height
  repeat' first | split | omega

theorem starts (q : Int) (h : 2 < q) :
    height q 0 = 0 ∧ height q 1 = 0 := by
  unfold height
  simp
  omega

theorem cancel_old (a b d t k : Int) :
    (4*b-(d+t-2*k))-(4*a-d) = 4*(b-a)-(t-2*k) := by omega

theorem band_error (a b t k h j : Int)
    (hu : -j ≤ 4*b-(t-2*k) ∧ 4*b-(t-2*k) ≤ j)
    (hl : -h ≤ 4*a ∧ 4*a ≤ h) :
    -(h+j) ≤ 4*(b-a)-(t-2*k) ∧ 4*(b-a)-(t-2*k) ≤ h+j := by omega

theorem expense (r k v : Int) :
    (2*r-k)*v + k*v = 2*r*v := by grind

theorem profile (s d t c e h j : Int)
    (hu : -h ≤ s-d-c ∧ s-d-c ≤ h)
    (hl : -j ≤ c-t*e ∧ c-t*e ≤ j) :
    -(h+j) ≤ s-d-t*e ∧ s-d-t*e ≤ h+j := by omega

theorem arc_max (u v : Int) :
    v^2 - 4*u*(v-u) = (v-2*u)^2 := by grind

theorem power_moment (d : Int) :
    (d+2) - 2*(d+1) = -d := by omega

theorem leading_examples :
    24 / 8 = 3 ∧ 24 / (2*2*3) = 2 ∧ 48 / (2*3*4) = 2 := by decide

def sieve (t : Int) : Int := t - t/2 - t/3 - t/5 + t/30

theorem period (t : Int) : sieve (t+30) = sieve t := by
  unfold sieve
  omega

theorem values :
    (List.range 30).map (fun i : Nat => sieve i) =
    [0,1,1,1,1,1,0,1,1,1,0,1,0,1,1,0,0,1,0,1,0,0,0,1,0,0,0,0,0,1] := by
  decide

theorem short_band (t : Int) (ha : 1 ≤ t) (hb : t < 6) : sieve t = 1 := by
  unfold sieve
  omega

theorem gap : 6^2 < 2*5^2 := by decide

theorem interval_sum : 101+103+107+109+113+127+131+137+139 = 1067 := by decide

theorem eventual_sign (s t k e : Int)
    (hl : -e ≤ 4*s-(t-2*k)) (hs : 2*k+e < t) : 0 < s := by omega

theorem leading_ratio (y : Int) :
    8 * (2*(2*y-1)) = 16*(2*y-1) := by omega

theorem million :
    (16395 - 190 : Int) = 16205 ∧ 65549 - 2*55 = 65439 ∧
    4*(16205 : Int)-65439 = -619 := by decide

#print axioms spin_primitive
#print axioms starts
#print axioms cancel_old
#print axioms band_error
#print axioms expense
#print axioms profile
#print axioms arc_max
#print axioms power_moment
#print axioms leading_examples
#print axioms period
#print axioms values
#print axioms short_band
#print axioms gap
#print axioms interval_sum
#print axioms eventual_sign
#print axioms leading_ratio
#print axioms million

end Primorial.BirthSpin
