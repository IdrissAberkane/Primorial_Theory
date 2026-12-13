# Chapter 18 · MaskPrice

**13 December 2026.** The [Lean unit](Checked/MaskPrice.lean) checks 17 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH18.md) uses it for CH18.LEM001, THM001, PROP001 and COR001.

The formal results cover the integer descent rule, adjacent summation by parts, centring of prefixes, the signed grid split, intersection of intervals, clipping, counts of threshold crossings, the seven-cell example, the positive-part witness bound and scaling. The continuous variation argument, full optimization over real arrays and limiting statement use the written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/MaskPrice.lean` in this directory. The [finite certificate](../Certificates/ch18_masks.py) tests the two sides of the price formula against a third implementation using constrained walks.

**SHA-256** `3bd1bef23291946299a55a9c35d5d3adfdddd22d06545fda0c9c94c63e74a46a`

## Compiler report

```text
'Primorial.MaskPrice.collect' depends on axioms: [propext, Quot.sound]
'Primorial.MaskPrice.half_jump' depends on axioms: [propext, Quot.sound]
'Primorial.MaskPrice.bit_diff' does not depend on any axioms
'Primorial.MaskPrice.abel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MaskPrice.centre' depends on axioms: [propext, Quot.sound]
'Primorial.MaskPrice.signed_grid' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MaskPrice.run' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MaskPrice.intersect' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MaskPrice.folded' does not depend on any axioms
'Primorial.MaskPrice.clip' depends on axioms: [propext, Quot.sound]
'Primorial.MaskPrice.starts_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MaskPrice.layer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MaskPrice.hole' does not depend on any axioms
'Primorial.MaskPrice.hole_cap' depends on axioms: [propext, Quot.sound]
'Primorial.MaskPrice.witness' depends on axioms: [propext, Quot.sound]
'Primorial.MaskPrice.one_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MaskPrice.scale' depends on axioms: [propext, Quot.sound]
```
