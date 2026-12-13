# Chapter 19 · PhysicalBoxes

**13 December 2026.** The [Lean unit](Checked/PhysicalBoxes.lean) checks 15 components under Lean 4.36.0 with Std in [Part D](../Chapters/CH19.md).

**Scope.** The checks cover finite summation by parts along an arbitrary integer line, interchange and telescoping of differences on a square, the complement identity, the centred subset norm, comparison of shorter sides, the first-corner dominance and sign implications, and the threshold algebra for deletions. The multidimensional bounds, physical derivatives, sharpness and optimal trimming arguments use written proofs. [Finite checks](../Certificates/ch19_physical.py) independently verify exact cases and weight enclosures.

Run `lean -DwarningAsError=true Checked/PhysicalBoxes.lean` in this directory.

**SHA-256** `03fc62c7fd6091a6e3a43edb84ecc799c0e6ce5cfe1d2f77b08f2b43323022ad`

## Compiler report

```text
'Primorial.PhysicalBoxes.abel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalBoxes.complement' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalBoxes.two_axes' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalBoxes.proper_corner' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalBoxes.subset_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalBoxes.short_side' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalBoxes.one_axis' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalBoxes.product_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalBoxes.dominant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalBoxes.leading' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalBoxes.other' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalBoxes.geometric' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalBoxes.retained' depends on axioms: [propext, Quot.sound]
'Primorial.PhysicalBoxes.trim' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhysicalBoxes.threshold' depends on axioms: [propext, Classical.choice, Quot.sound]
```
