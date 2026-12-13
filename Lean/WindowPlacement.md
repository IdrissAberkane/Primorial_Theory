# Chapter 21 · WindowPlacement

**13 December 2026.** The [Lean unit](Checked/WindowPlacement.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH21.md) uses it in Part H.

**Checked components.** Prefix and range comparisons, covariance polynomials, the telescoping count and both sharp integer bounds on inverse-stride visits, and product costs. The random process limit and the full spectral theorem are outside this unit. Formal coverage is partial. See the [finite checks](../Certificates/ch21_placement.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/WindowPlacement.lean` in this directory.

**SHA-256** `20ce7f1dc8ebc0327e10e5da20ab6d3c52108324bcf9cd35a4ad474a1917d3af`

## Compiler report

```text
'Primorial.WindowPlacement.arc_sum' depends on axioms: [propext, Quot.sound]
'Primorial.WindowPlacement.arc_complement' depends on axioms: [propext, Quot.sound]
'Primorial.WindowPlacement.interpolation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowPlacement.range_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowPlacement.mean_kernel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowPlacement.integrate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowPlacement.polarize' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowPlacement.scale' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowPlacement.visit_bounds' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowPlacement.hit_floor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowPlacement.telescope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowPlacement.balanced' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowPlacement.product_step' depends on axioms: [propext]
'Primorial.WindowPlacement.split_block' depends on axioms: [propext, Classical.choice, Quot.sound]
```
