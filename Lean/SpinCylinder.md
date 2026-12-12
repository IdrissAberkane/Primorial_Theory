# Chapter 12 · SpinCylinder

**12 December 2026.** The [Lean unit](Checked/SpinCylinder.lean) checks 21 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH12.md) uses it for CH12.LEM005, THM005, PROP005 and COR005.

The formal statements check affine propagation and gaps, the progression in the AV example, the geometric sum step, finite product expansion, bit separation and parity arithmetic, and algebraic ingredients of the support and conditional estimates. The CRT bijections, the circle translation, coupling, second moments and limits are in the written argument. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/SpinCylinder.lean` in this directory. The [certificate](../Certificates/ch12_cylinder.py) enumerates legal trajectories and tests temporal laws by integer and rational calculations.

**SHA-256** `db9b2fe093645d7219a33ab7adf571e0e74587d456f97e05c1c620c6de6eb2a7`

## Compiler report

```text
'Primorial.SpinCylinder.affine_A' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCylinder.affine_C' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCylinder.affine_V' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCylinder.gap_X' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCylinder.gap_V' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCylinder.cylinder_AV' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCylinder.geometric_step' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCylinder.factor' depends on axioms: [propext]
'Primorial.SpinCylinder.tensor' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCylinder.weighted_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCylinder.residue_pair' does not depend on any axioms
'Primorial.SpinCylinder.distinct_slots' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCylinder.flip' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCylinder.unchanged' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCylinder.cancel' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCylinder.common_parity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCylinder.collision' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCylinder.product_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCylinder.conditional_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinCylinder.support_defect' depends on axioms: [propext, Quot.sound]
'Primorial.SpinCylinder.split_period' depends on axioms: [propext, Classical.choice, Quot.sound]
```
