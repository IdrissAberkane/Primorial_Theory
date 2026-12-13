# Chapter 17 · JointPlacement

**13 December 2026.** The [Lean unit](Checked/JointPlacement.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH17.md) uses it in part H.

**Checked components.** Squared norms, resolution chains, incompatible phases, counting, padding and the rail bound. Formal coverage is partial. The [finite checks](../Certificates/ch17_placement.py) and written proofs are separate evidence.

Run `lean -DwarningAsError=true Checked/JointPlacement.lean` in this directory.

**SHA-256** `dd0e4d294067e8f804ad0e1758e64dd7ff83e1bb7c75040a6770987d6556cfd8`

## Compiler report

```text
'Primorial.JointPlacement.opposite' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointPlacement.pair_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointPlacement.shift_layer' depends on axioms: [propext, Quot.sound]
'Primorial.JointPlacement.telescope' depends on axioms: [propext, Quot.sound]
'Primorial.JointPlacement.stage' depends on axioms: [propext, Quot.sound]
'Primorial.JointPlacement.ratio_mean' depends on axioms: [propext, Quot.sound]
'Primorial.JointPlacement.conflict' depends on axioms: [propext, Quot.sound]
'Primorial.JointPlacement.costs' does not depend on any axioms
'Primorial.JointPlacement.last_prime' does not depend on any axioms
'Primorial.JointPlacement.arc' depends on axioms: [propext, Quot.sound]
'Primorial.JointPlacement.alignment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointPlacement.scaling' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointPlacement.quarter' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointPlacement.rail_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.JointPlacement.half_turn' does not depend on any axioms
```
