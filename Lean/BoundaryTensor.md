# Chapter 17 · BoundaryTensor

**13 December 2026.** The [Lean unit](Checked/BoundaryTensor.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH17.md) uses it in part A.

**Checked components.** Two-child energy and TV, order inversion, cut bounds and integer balancing. Formal coverage is partial. The [finite checks](../Certificates/ch17_tensor.py) and written proofs are separate evidence.

Run `lean -DwarningAsError=true Checked/BoundaryTensor.lean` in this directory.

**SHA-256** `43a362f6dd355360677a4ed7aad3d8b1b269b992469aa5918e225e2fe38ccf37`

## Compiler report

```text
'Primorial.BoundaryTensor.pair_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTensor.same_sign' depends on axioms: [propext, Quot.sound]
'Primorial.BoundaryTensor.opposing' depends on axioms: [propext, Quot.sound]
'Primorial.BoundaryTensor.six_inverse' depends on axioms: [propext, Quot.sound]
'Primorial.BoundaryTensor.interaction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTensor.negate_tv' does not depend on any axioms
'Primorial.BoundaryTensor.cut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTensor.envelope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTensor.same_energy' does not depend on any axioms
'Primorial.BoundaryTensor.balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTensor.cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BoundaryTensor.cut_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```
