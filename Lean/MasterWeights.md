# Chapter 23 · MasterWeights

**13 December 2026.** The [Lean unit](Checked/MasterWeights.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) uses it in Part E.

**Checked components.** The unit covers centring, integer divisibility after evaluating a polynomial at one, paired deviations, mixed differences and expenditure. Coverage is partial. The general Fourier and moment arguments, the minimization, the legal translation and the physical weight bounds have written proofs. See the [finite checks](../Certificates/ch23_weights.py) for the numerical comparisons.

Run `lean -DwarningAsError=true Checked/MasterWeights.lean` in this directory.

**SHA-256** `f0f9e2429799e51adf5128078468edeac0380d49e0cd307c2ece5b3cd29c316c`

## Compiler report

```text
'Primorial.MasterWeights.height' depends on axioms: [propext, Quot.sound]
'Primorial.MasterWeights.center' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterWeights.moment_two' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterWeights.checked_mass' does not depend on any axioms
'Primorial.MasterWeights.product_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterWeights.next_order' depends on axioms: [propext]
'Primorial.MasterWeights.span' depends on axioms: [propext, Quot.sound]
'Primorial.MasterWeights.odd_pairs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterWeights.median_pair' depends on axioms: [propext, Quot.sound]
'Primorial.MasterWeights.reserve' depends on axioms: [propext, Quot.sound]
'Primorial.MasterWeights.two_drops' depends on axioms: [propext, Quot.sound]
'Primorial.MasterWeights.extra_bits' depends on axioms: [propext, Quot.sound]
'Primorial.MasterWeights.assigned_mass' does not depend on any axioms
'Primorial.MasterWeights.cost_example' does not depend on any axioms
```
