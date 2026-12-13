# Chapter 23 · MasterBoxes

**13 December 2026.** The [Lean unit](Checked/MasterBoxes.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) uses it in Part C.

**Checked components.** The unit covers residual counts, mixture coefficients, leading terms, the three-side surplus, valuation intervals and the priority comparison. The Fourier criteria, universal extremality and minimum volume proof have written arguments. Formal coverage is partial. See the [finite checks](../Certificates/ch23_boxes.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/MasterBoxes.lean` in this directory.

**SHA-256** `0dd230e8a34cf0e614458d39d562c79ec200f1362804b490e75a4f799cce5b7a`

## Compiler report

```text
'Primorial.MasterBoxes.residual_count' depends on axioms: [propext, Quot.sound]
'Primorial.MasterBoxes.flat_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterBoxes.flat_triangle' does not depend on any axioms
'Primorial.MasterBoxes.centred_mix' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterBoxes.fixed_leading' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterBoxes.shared_switch' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterBoxes.union_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterBoxes.triangle_energy' depends on axioms: [propext, Quot.sound]
'Primorial.MasterBoxes.surplus' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterBoxes.triangle_total' depends on axioms: [propext, Quot.sound]
'Primorial.MasterBoxes.triangle_middle' does not depend on any axioms
'Primorial.MasterBoxes.layer_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterBoxes.first_visible' depends on axioms: [propext, Quot.sound]
'Primorial.MasterBoxes.tower_product' depends on axioms: [propext]
'Primorial.MasterBoxes.assigned_lengths' does not depend on any axioms
```
