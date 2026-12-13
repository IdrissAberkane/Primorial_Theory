# Chapter 23 · MasterObservers

**13 December 2026.** The [Lean unit](Checked/MasterObservers.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) uses it in Part G.

**Checked components.** Prefix counts, monotonicity of the likelihood comparison, the two-draw census at thirteen, algebra of the extremum, finite error bounds, the mixed-grid overlap and separation. Formal coverage is partial. The limits, the full coupling and the sector resolution argument have written proofs. See the [finite checks](../Certificates/ch23_observers.py).

Run `lean -DwarningAsError=true Checked/MasterObservers.lean` in this directory.

**SHA-256** `5768eeb78cc4499cbe2a62c8780090a3111e97faf0120fbc7250cfbe22481007`

## Compiler report

```text
'Primorial.MasterObservers.prefix_count' depends on axioms: [propext, Quot.sound]
'Primorial.MasterObservers.ordered_test' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterObservers.two_draws' does not depend on any axioms
'Primorial.MasterObservers.threshold_value' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterObservers.derivative_cancel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterObservers.common_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterObservers.fail_union' depends on axioms: [propext, Quot.sound]
'Primorial.MasterObservers.selection_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterObservers.overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterObservers.centered_diff' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterObservers.determinant_separation' depends on axioms: [propext, Quot.sound]
'Primorial.MasterObservers.nonzero_grid' depends on axioms: [propext, Quot.sound]
```
