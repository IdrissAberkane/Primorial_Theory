# Chapter 14 · VolumeFlux

**13 December 2026.** The [Lean unit](Checked/VolumeFlux.lean) checks 18 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH14.md) uses it for CH14.LEM005, THM005, PROP005 and COR005.

The unit checks incidence signs, weighted line summation, telescoping along runs, reduction and the binary primitive for the positive half-step, the short obstruction, affine denominator clearing, digit separation and the spacing implication. The assembly of cubical chains, the full CCT estimate, signed oblique paths, reflection, general minimization and the legal CRT selection are justified in writing. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/VolumeFlux.lean` in this directory. The [finite certificate](../Certificates/ch14_volume.py) tests flux, directional costs and the legal packet.

**SHA-256** `e27b8c2bf4e9a80b182b9d4ccafbf333f62a399eb84ff5fcb78fb0ee94033d0c`

## Compiler report

```text
'Primorial.VolumeFlux.opposite_signs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeFlux.face_jump' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeFlux.boundary_pair' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeFlux.weighted_line' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeFlux.run_sum' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeFlux.backward_step' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeFlux.zero_period' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeFlux.convex_mix' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeFlux.locked' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeFlux.reduced' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeFlux.half_jump' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeFlux.range_one' does not depend on any axioms
'Primorial.VolumeFlux.half_run' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeFlux.short_obstruction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeFlux.packet' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.VolumeFlux.stride_cost' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeFlux.radix_gap' depends on axioms: [propext, Quot.sound]
'Primorial.VolumeFlux.strides_example' depends on axioms: [propext]
```
