# Chapter 17 · CubeBoundary

**13 December 2026.** The [Lean unit](Checked/CubeBoundary.lean) checks 19 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH17.md) uses it in part D.

**Checked components.** Squared amplitudes, disjoint lifts, averaging, binary indexing, integer balancing, the seven-cell example, the equalizing identities and a six-cell lower bound calculation. Formal coverage is partial. Fourier inversion, the convex separation argument and the classification of direction lists are in the written proofs. The [finite checks](../Certificates/ch17_cube.py) use exact rational arithmetic.

Run `lean -DwarningAsError=true Checked/CubeBoundary.lean` in this directory.

**SHA-256** `279dcaa0a8262a1a19f3f5912113e2b8f5e2f6e2b2ef469a967a81872c151a6b`

## Compiler report

```text
'Primorial.CubeBoundary.phase_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CubeBoundary.half_turn' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CubeBoundary.disjoint' depends on axioms: [propext, Quot.sound]
'Primorial.CubeBoundary.first_pair' does not depend on any axioms
'Primorial.CubeBoundary.average_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CubeBoundary.witness' depends on axioms: [propext, Quot.sound]
'Primorial.CubeBoundary.separator' depends on axioms: [propext, Quot.sound]
'Primorial.CubeBoundary.dyadic' depends on axioms: [propext, Quot.sound]
'Primorial.CubeBoundary.flatten' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CubeBoundary.best_column' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CubeBoundary.second_pair' does not depend on any axioms
'Primorial.CubeBoundary.third_pair' does not depend on any axioms
'Primorial.CubeBoundary.three_costs' does not depend on any axioms
'Primorial.CubeBoundary.sixth_root' depends on axioms: [propext, Quot.sound]
'Primorial.CubeBoundary.mix_six' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CubeBoundary.force_six' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CubeBoundary.strict_gap' depends on axioms: [propext, Quot.sound]
'Primorial.CubeBoundary.hard_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CubeBoundary.hard_pair' does not depend on any axioms
```
