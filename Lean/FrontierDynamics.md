# Chapter 24 · FrontierDynamics

**13 December 2026.** The [Lean unit](Checked/FrontierDynamics.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH24.md) uses it in Part E.

**Checked components.** Class multiplicities, fixed-root bounds, offset alternatives, digit loss, layer sizes and the worked examples. Stationarity, information identities and existence at infinitely many widths have written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch24_dynamics.py) for the numerical comparisons.

Run `lean -DwarningAsError=true Checked/FrontierDynamics.lean` in this directory.

**SHA-256** `c162d706295e796c9b6a9ebb024639befd928da7cbc0ade8e6621dec38cdbac0`

## Compiler report

```text
'Primorial.FrontierDynamics.balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierDynamics.one_copy' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDynamics.lifts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierDynamics.fixed_criterion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierDynamics.last_duplicate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierDynamics.earlier_single' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDynamics.two_tables' does not depend on any axioms
'Primorial.FrontierDynamics.split_count' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDynamics.inverse_lift' depends on axioms: [propext]
'Primorial.FrontierDynamics.missing_digits' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDynamics.two_step_loss' does not depend on any axioms
'Primorial.FrontierDynamics.root_layer' depends on axioms: [propext]
'Primorial.FrontierDynamics.strict_loss' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierDynamics.larger_example' does not depend on any axioms
```
