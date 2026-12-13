# Chapter 24 · FrontierRecovery

**13 December 2026.** The [Lean unit](Checked/FrontierRecovery.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH24.md) uses it in Part A.

**Checked components.** Slice counts, peeling, the two-bit square, short integer lifts, the three-coordinate count and numerical spans. The induction, classification and polynomial arguments are written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch24_recovery.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/FrontierRecovery.lean` in this directory.

**SHA-256** `718d71a0492d74464be87f1ed9a9e0045e8c4aea96df651f1a8b39ce75affd5c`

## Compiler report

```text
'Primorial.FrontierRecovery.two_slices' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierRecovery.no_third' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRecovery.half' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierRecovery.peel' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierRecovery.last_site' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierRecovery.opposite' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierRecovery.square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRecovery.short_lift' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierRecovery.edge_cost' depends on axioms: [propext]
'Primorial.FrontierRecovery.three_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierRecovery.numerical_spans' does not depend on any axioms
'Primorial.FrontierRecovery.lower_example' depends on axioms: [propext]
```
