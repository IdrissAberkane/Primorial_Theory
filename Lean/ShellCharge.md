# Chapter 13 · ShellCharge

**13 December 2026.** The [Lean unit](Checked/ShellCharge.lean) checks 20 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH13.md) uses it for CH13.LEM007, THM007, PROP007 and COR007.

The unit verifies the two signed remainders, centred energy and local orthogonality, algebra of lifts, nonvanishing implication and a finite telescoping identity. It checks window sizes, complementary signs, the squared ternary transform and the weighted triple arithmetic. Exact reductions certify the three strict power comparisons and the first 60 positive odd inputs by the parent rule in half-coordinates. The cyclic spectral argument, sharp asymptotic constants and passage to infinite weighted sums are proved in the manuscript. Formal verification is partial.

Run `lean -DwarningAsError=true Checked/ShellCharge.lean` in this directory. The [certificate](../Certificates/ch13_charge.py) compares independent shell counts, trit detail polynomials and signed windows. It checks the small inputs again by the odd first-hit rule.

**SHA-256** `4aaddb8addaf8a98fbf85aeee44636a1464ac5affb49b115b2edd4823094ae93`

## Compiler report

```text
'Primorial.ShellCharge.single_bonus' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ShellCharge.double_debit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ShellCharge.charge' depends on axioms: [propext, Quot.sound]
'Primorial.ShellCharge.sibling_energy' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ShellCharge.orthogonal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ShellCharge.root_slope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ShellCharge.affine_lifts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ShellCharge.nonzero_solution' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ShellCharge.period_sum' depends on axioms: [propext, Quot.sound]
'Primorial.ShellCharge.cycle_zero' depends on axioms: [propext, Quot.sound]
'Primorial.ShellCharge.aa_period' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ShellCharge.window_sizes' depends on axioms: [propext, Quot.sound]
'Primorial.ShellCharge.window_step' depends on axioms: [propext, Quot.sound]
'Primorial.ShellCharge.complement' depends on axioms: [propext, Quot.sound]
'Primorial.ShellCharge.mixed_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ShellCharge.triple_weights' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ShellCharge.high_triple' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ShellCharge.strict_roots' does not depend on any axioms
'Primorial.ShellCharge.initial_odds' does not depend on any axioms
'Primorial.ShellCharge.signed_test' depends on axioms: [propext, Quot.sound]
```
