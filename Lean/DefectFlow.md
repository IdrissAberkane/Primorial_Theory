# Chapter 13 · DefectFlow

**13 December 2026.** The [Lean unit](Checked/DefectFlow.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH13.md) uses it for CH13.LEM001, THM001, PROP001 and COR001.

The unit checks defects of weighted lists on arbitrary types, the composition order, the edge and walk tests, minimum mass arithmetic and steps in the cut proof. The spanning-forest reconstruction, general level argument, sharp best constant and real-measure interpretation are proved in the chapter. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/DefectFlow.lean` in this directory. The [finite certificate](../Certificates/ch13_flow.py) supplies independent numerical checks.

**SHA-256** `1b1ef0f958b8c3b6cd51ce68e503a17348d340728e138cd47b1cf91f5daa0ed3`

## Compiler report

```text
'Primorial.DefectFlow.dual' depends on axioms: [propext]
'Primorial.DefectFlow.cocycle' depends on axioms: [propext, Quot.sound]
'Primorial.DefectFlow.total' depends on axioms: [propext]
'Primorial.DefectFlow.cancel' depends on axioms: [propext, Quot.sound]
'Primorial.DefectFlow.annihilator' depends on axioms: [propext, Quot.sound]
'Primorial.DefectFlow.telescope' depends on axioms: [propext, Quot.sound]
'Primorial.DefectFlow.gradient_test' depends on axioms: [propext, Quot.sound]
'Primorial.DefectFlow.restore' depends on axioms: [propext, Quot.sound]
'Primorial.DefectFlow.offset' depends on axioms: [propext, Quot.sound]
'Primorial.DefectFlow.min_charge' depends on axioms: [propext, Quot.sound]
'Primorial.DefectFlow.normalizer' depends on axioms: [propext, Quot.sound]
'Primorial.DefectFlow.cut_atom' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DefectFlow.positive_part' depends on axioms: [propext, Quot.sound]
'Primorial.DefectFlow.level_step' depends on axioms: [propext, Quot.sound]
'Primorial.DefectFlow.sharp_seven' depends on axioms: [propext, Quot.sound]
```
