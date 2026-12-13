# Chapter 16 · AddressCounts

**13 December 2026.** The [Lean unit](Checked/AddressCounts.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH16.md) uses it in part A.

**Checked components.** Fibre bounds, a box histogram, periods, unions and intersection arithmetic. Formal coverage is partial. The [finite checks](../Certificates/ch16_counts.py) and written arguments are separate evidence.

Run `lean -DwarningAsError=true Checked/AddressCounts.lean` in this directory.

**SHA-256** `2c555657e0576cb1631a886472585045930e54dff6da5e021eec57f3a24f23f2`

## Compiler report

```text
'Primorial.AddressCounts.extra' depends on axioms: [propext, Quot.sound]
'Primorial.AddressCounts.packed' depends on axioms: [propext, Quot.sound]
'Primorial.AddressCounts.width' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AddressCounts.offset_count' depends on axioms: [propext, Quot.sound]
'Primorial.AddressCounts.pair_inverse' depends on axioms: [propext, Quot.sound]
'Primorial.AddressCounts.box_hist' does not depend on any axioms
'Primorial.AddressCounts.split' depends on axioms: [propext]
'Primorial.AddressCounts.six_period' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AddressCounts.union_hist' does not depend on any axioms
'Primorial.AddressCounts.joint_progression' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AddressCounts.clipped' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.AddressCounts.inclusion' depends on axioms: [propext, Quot.sound]
```
