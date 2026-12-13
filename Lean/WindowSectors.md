# Chapter 21 · WindowSectors

**13 December 2026.** The [Lean unit](Checked/WindowSectors.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH21.md) uses it in Part C.

**Checked components.** Residual overlaps, extra visits, grid and complement identities, interpolation, quantile inequalities, addition of bounds and full cycles. Formal coverage is partial. Simultaneous alignment and analytic row control have written proofs. See the [finite checks](../Certificates/ch21_sectors.py).

Run `lean -DwarningAsError=true Checked/WindowSectors.lean` in this directory.

**SHA-256** `6b394d19f4251ff73a2614d95f0421c50b069d0fa2105521c2a20faeeba39dda`

## Compiler report

```text
'Primorial.WindowSectors.overlap' depends on axioms: [propext, Quot.sound]
'Primorial.WindowSectors.first_ticks' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSectors.extra_tick' depends on axioms: [propext, Quot.sound]
'Primorial.WindowSectors.split_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSectors.complement' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSectors.example_peak' does not depend on any axioms
'Primorial.WindowSectors.adjacent_min' depends on axioms: [propext, Quot.sound]
'Primorial.WindowSectors.interpolate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSectors.quantile' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSectors.quantile_example' does not depend on any axioms
'Primorial.WindowSectors.mixed_bound' depends on axioms: [propext, Quot.sound]
'Primorial.WindowSectors.row_selection' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowSectors.comparison' depends on axioms: [propext, Quot.sound]
'Primorial.WindowSectors.complete_cycles' depends on axioms: [propext, Classical.choice, Quot.sound]
```
