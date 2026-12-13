import Std

/-! Rational posterior identities for CH23.COR011. -/
namespace Primorial.PredictionBudget

/-- The numerators are the posterior second moment and the difference
between the first and second posterior moments. -/
theorem updates (m v : Rat) (h : m ≠ 0) (k : 1-m ≠ 0) :
    (m^2+v)/m = m + v/m ∧ (m-(m^2+v))/(1-m) = m - v/(1-m) := by
  have ha : (m^2+v)/m*m = m^2+v := Rat.div_mul_cancel h
  have hb : v/m*m = v := Rat.div_mul_cancel h
  have hc : (m-(m^2+v))/(1-m)*(1-m) = m-(m^2+v) := Rat.div_mul_cancel k
  have hd : v/(1-m)*(1-m) = v := Rat.div_mul_cancel k
  grind

/-- The yes and no prices have weighted mean m. -/
theorem fair_price (m v y z : Rat) (a : (y-m)*m = v) (b : (z-m)*(1-m) = -v) :
    m*y + (1-m)*z = m := by grind

/-- Conditional squared movement with the denominator cleared. -/
theorem price_energy (m v y z : Rat) (a : (y-m)*m = v) (b : (z-m)*(1-m) = -v) :
    (m*(y-m)^2 + (1-m)*(z-m)^2)*(m*(1-m)) = v^2 := by grind

/-- Local splitting of the second moment about a fixed reference c. -/
theorem centered_moment (m s c : Rat) :
    s - 2*c*m + c^2 = (s-m^2) + (m-c)^2 := by grind

/-- The expected new conditional variance plus price movement is the old
conditional variance. The letters r and s denote child second moments. -/
theorem total_variance (m y z r s : Rat) (h : m*y + (1-m)*z = m) :
    m*(r-y^2) + (1-m)*(s-z^2) + (m*(y-m)^2 + (1-m)*(z-m)^2) =
      m*r + (1-m)*s - m^2 := by grind

/-- A fixed reference sees exactly the corresponding increase in dispersion. -/
theorem dispersion (m y z c : Rat) (h : m*y + (1-m)*z = m) :
    m*(y-c)^2 + (1-m)*(z-c)^2 =
      (m-c)^2 + (m*(y-m)^2 + (1-m)*(z-m)^2) := by grind

/-- Each pair records the expected variance still unspent and the expected
squared movement on a step. Stopping allows zero movements after the stop. -/
def accounts : Rat → List (Rat × Rat) → Rat → Prop
  | start, [], finish => start = finish
  | start, (next, movement) :: rest, finish =>
    start = next + movement ∧ accounts next rest finish

theorem telescope (steps : List (Rat × Rat)) (start finish : Rat)
    (h : accounts start steps finish) (hf : 0 ≤ finish) :
    (steps.map Prod.snd).sum + finish = start ∧ (steps.map Prod.snd).sum ≤ start := by
  induction steps generalizing start with
  | nil => simp [accounts] at h; simp; grind
  | cons p ps ih =>
    rw [accounts] at h
    have tail := ih p.1 h.2
    simp only [List.map_cons, List.sum_cons]
    grind

/-- Equal prior masses on 1/4 and 3/4. The child weights are (1/4,3/4)
and (3/4,1/4) after yes and no respectively. -/
theorem two_rows :
    let l : Rat := 1/4
    let u : Rat := 3/4
    let y := l*l + u*u
    let z := u*l + l*u
    y = 5/8 ∧ z = 3/8 ∧
    l*(l-y)^2 + u*(u-y)^2 = 3/64 ∧ u*(l-z)^2 + l*(u-z)^2 = 3/64 := by
  grind

end Primorial.PredictionBudget

#print axioms Primorial.PredictionBudget.updates
#print axioms Primorial.PredictionBudget.fair_price
#print axioms Primorial.PredictionBudget.price_energy
#print axioms Primorial.PredictionBudget.centered_moment
#print axioms Primorial.PredictionBudget.total_variance
#print axioms Primorial.PredictionBudget.dispersion
#print axioms Primorial.PredictionBudget.telescope
#print axioms Primorial.PredictionBudget.two_rows
