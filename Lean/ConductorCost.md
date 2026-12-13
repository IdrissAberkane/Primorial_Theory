# Chapter 16 · ConductorCost

**13 December 2026.** The [Lean unit](Checked/ConductorCost.lean) checks 13 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH16.md) uses it in part B.

**Checked components.** Orders, small Fourier costs, integer balancing and the signed cycle example. Formal coverage is partial. The [finite checks](../Certificates/ch16_energy.py) and written arguments are separate evidence.

Run `lean -DwarningAsError=true Checked/ConductorCost.lean` in this directory.

**SHA-256** `6aa7ca6a23e1b234ef99d3ad934e6bb1e01e14af9312b29b83ced070c59b14db`

## Compiler report

```text
'Primorial.ConductorCost.order12' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ConductorCost.order6' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ConductorCost.zero_mode' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ConductorCost.half_box' does not depend on any axioms
'Primorial.ConductorCost.positive_product' does not depend on any axioms
'Primorial.ConductorCost.binary_norm' depends on axioms: [propext]
'Primorial.ConductorCost.four_cost' does not depend on any axioms
'Primorial.ConductorCost.smooth' depends on axioms: [propext, Quot.sound]
'Primorial.ConductorCost.move' does not depend on any axioms
'Primorial.ConductorCost.threshold' does not depend on any axioms
'Primorial.ConductorCost.signed_cycle' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ConductorCost.unit_cube' does not depend on any axioms
'Primorial.ConductorCost.punctured' does not depend on any axioms
```
