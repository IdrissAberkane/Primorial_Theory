# Chapter 14 · MixedCurrent

**13 December 2026.** The [Lean unit](Checked/MixedCurrent.lean) checks 23 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH14.md) uses it for CH14.LEM006, THM006, PROP006 and COR006.

It checks one-dimensional inversion and transfer, centering, constant cancellation, the affine CVC identity, the Laplacian shift, the flux recurrence, arc and distance inequalities, both first-order slopes, the parity arithmetic and the signed profile at seven. The general multidimensional inversion, optimality over arbitrary weights, the arc decomposition and the asymptotic Fourier calculation have written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/MixedCurrent.lean` in this directory. The [exact finite certificate](../Certificates/ch14_mixed.py) tests grid and quotient calculations using independent inversions.

**SHA-256** `3408645146f92b26d859fe061c2ffd0c1c300e621505e6b162888d7fd00a6e57`

## Compiler report

```text
'Primorial.MixedCurrent.primitive' depends on axioms: [propext, Quot.sound]
'Primorial.MixedCurrent.line_sum' depends on axioms: [propext, Quot.sound]
'Primorial.MixedCurrent.closing' depends on axioms: [propext, Quot.sound]
'Primorial.MixedCurrent.transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MixedCurrent.corner' depends on axioms: [propext, Quot.sound]
'Primorial.MixedCurrent.centering' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MixedCurrent.extremal_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MixedCurrent.common_baseline' depends on axioms: [propext, Quot.sound]
'Primorial.MixedCurrent.split_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MixedCurrent.cvc' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MixedCurrent.shifted_laplacian' depends on axioms: [propext, Quot.sound]
'Primorial.MixedCurrent.inner_flux' depends on axioms: [propext, Quot.sound]
'Primorial.MixedCurrent.arc_growth' depends on axioms: [propext, Quot.sound]
'Primorial.MixedCurrent.nearest' depends on axioms: [propext, Quot.sound]
'Primorial.MixedCurrent.end_pair' depends on axioms: [propext, Quot.sound]
'Primorial.MixedCurrent.charges_seven' does not depend on any axioms
'Primorial.MixedCurrent.mass_seven' does not depend on any axioms
'Primorial.MixedCurrent.first_ramp' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MixedCurrent.second_ramp' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MixedCurrent.absolute_step_even' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MixedCurrent.absolute_step_odd' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MixedCurrent.parity_cost' depends on axioms: [propext, Quot.sound]
'Primorial.MixedCurrent.combine' depends on axioms: [propext, Classical.choice, Quot.sound]
```
