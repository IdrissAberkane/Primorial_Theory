# Chapter 16 · RadixTiling

**13 December 2026.** The [Lean unit](Checked/RadixTiling.lean) checks 13 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH16.md) uses it in part C.

**Checked components.** Period reduction, unique reconstruction, products and a cost comparison. Formal coverage is partial. The [finite checks](../Certificates/ch16_tiling.py) and written arguments are separate evidence.

Run `lean -DwarningAsError=true Checked/RadixTiling.lean` in this directory.

**SHA-256** `ea1d1a69a54257177566ccd2e56adfc6bb75ba7a2929cfcde08f88b958b06460`

## Compiler report

```text
'Primorial.RadixTiling.period' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RadixTiling.quotient' depends on axioms: [propext, Quot.sound]
'Primorial.RadixTiling.peel' depends on axioms: [propext]
'Primorial.RadixTiling.unique_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RadixTiling.telescoping' depends on axioms: [propext]
'Primorial.RadixTiling.tile' depends on axioms: [propext]
'Primorial.RadixTiling.minimal' does not depend on any axioms
'Primorial.RadixTiling.final_clock' depends on axioms: [propext, Quot.sound]
'Primorial.RadixTiling.common_period' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RadixTiling.repeated' does not depend on any axioms
'Primorial.RadixTiling.costs' depends on axioms: [propext, Quot.sound]
'Primorial.RadixTiling.seven_cover' depends on axioms: [propext, Quot.sound]
'Primorial.RadixTiling.seven_uniform' depends on axioms: [propext, Quot.sound]
```
