# Chapter 18 · PhaseRigidity

**13 December 2026.** The [Lean unit](Checked/PhaseRigidity.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH18.md) uses it in part H.

**Checked components.** Prefix differences, transport of one residue, the one-test price bound on two columns, zero slack, a necessary scale and both signs of the three-cell score for all fifteen phases. The mixture scores, actual value and integer gap are checked too. Formal coverage is partial. The finite reduction and the convex optimality proofs are written arguments. The [certificate](../Certificates/ch18_phase.py) checks the finite examples separately.

Run `lean -DwarningAsError=true Checked/PhaseRigidity.lean` in this directory.

**SHA-256** `e856cca4a5af8d6c6f2810343001391ef9ba61e2afe3e83672b5ea1c5c38b3ce`

## Compiler report

```text
'Primorial.PhaseRigidity.jump_range' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseRigidity.full_arc' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseRigidity.translate' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseRigidity.residual_bound' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseRigidity.split_slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseRigidity.tight' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PhaseRigidity.necessary_scale' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseRigidity.vertical_obstruction' depends on axioms: [propext, Quot.sound]
'Primorial.PhaseRigidity.both_signs' does not depend on any axioms
'Primorial.PhaseRigidity.actual' does not depend on any axioms
'Primorial.PhaseRigidity.mixed' does not depend on any axioms
'Primorial.PhaseRigidity.integer_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
```
