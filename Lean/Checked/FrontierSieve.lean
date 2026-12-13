import Std

/-! Chapter 24 C. Interval layers, count variance and adversarial deletion. -/
namespace Primorial.FrontierSieve

theorem extend_mean (x y m P lo hi : Int) (h : x-y = m*P+lo)
    (g : lo+hi=P) :
    hi*(y+m*P)+lo*(y+(m+1)*P)=P*x := by grind

theorem complement (x y : Int) (h : x+y=0) : x = -y := by omega

theorem chord (a b x u v : Int) :
    (b-x)*u+(x-a)*v = (b-a)*u+(x-a)*(v-u) := by grind

theorem sum_bound (small large B C n m : Int) (hn : 0 ≤ n) (hm : 0 ≤ m)
    (hu : small ≤ B) (hv : large ≤ C) :
    n*small + m*large ≤ n*B + m*C :=
  Int.add_le_add (Int.mul_le_mul_of_nonneg_left hu hn) (Int.mul_le_mul_of_nonneg_left hv hm)

theorem complete_cycles (s n c P k : Int) :
    P*(s+k*c)-c*(n+k*P) = P*s-c*n := by grind

theorem sample_excess : 15*(2+4)-4*12=42 ∧ 42*8=7*(4*12) := by decide

theorem thirty : 3*9+7*39=10*30 ∧ 3*4+7*12=96 ∧ 96*5=6*80 := by decide

theorem mixture (a b u v : Int) :
    (a+b)*(a*u^2+b*v^2) - (a*u+b*v)^2 = a*b*(u-v)^2 := by grind

theorem pair_square (u v : Int) : 2*u*v ≤ u^2+v^2 := by
  have t : 0 ≤ (u-v)*(u-v) := by
    by_cases h : 0 ≤ u-v
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)
  have he : (u-v)*(u-v) = u^2+v^2-2*u*v := by grind
  omega

theorem relative_var : 6*17*15*80=17*1800*4 ∧ 6*15*20=3*150*4 := by decide

theorem deletion (p d q : Int) :
    p*(q-d)-q*(p-d)=d*(q-p) := by grind

theorem upward (p d q : Int) : q*p-p*(q-d)=p*d := by grind

theorem survives (n u v : Int) (k : u ≤ v) :
    max 0 (n-u) - max 0 (n-v) ≤ v-u := by omega

theorem period_example :
    (8-3)*27=5*27 ∧ 8*27=8*(30-3) ∧ (4*27-5*15)*36=11*4*27 := by decide

end Primorial.FrontierSieve
#print axioms Primorial.FrontierSieve.extend_mean
#print axioms Primorial.FrontierSieve.complement
#print axioms Primorial.FrontierSieve.chord
#print axioms Primorial.FrontierSieve.sum_bound
#print axioms Primorial.FrontierSieve.complete_cycles
#print axioms Primorial.FrontierSieve.sample_excess
#print axioms Primorial.FrontierSieve.thirty
#print axioms Primorial.FrontierSieve.mixture
#print axioms Primorial.FrontierSieve.pair_square
#print axioms Primorial.FrontierSieve.relative_var
#print axioms Primorial.FrontierSieve.deletion
#print axioms Primorial.FrontierSieve.upward
#print axioms Primorial.FrontierSieve.survives
#print axioms Primorial.FrontierSieve.period_example
