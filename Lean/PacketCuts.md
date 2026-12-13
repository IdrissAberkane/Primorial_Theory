# Chapter 19 · PacketCuts

**13 December 2026.** The [Lean unit](Checked/PacketCuts.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH19.md) uses it in part E.

**Checked components.** Transfer to successive differences, centering, a five-clock fold, nearest distance, incomplete period costs, harmonic product, removal of an exceptional term, spin arithmetic, nested strides, odd-coordinate spacing, the six selected integers and remainder counts. Formal coverage is partial. Fourier estimates, CCT transfer and conditional laws use the written proofs. The [finite checks](../Certificates/ch19_cuts.py) use rational arithmetic.

Run `lean -DwarningAsError=true Checked/PacketCuts.lean` in this directory.

**SHA-256** `655b939d646c5543abd1c29a0503aa31944bdb53c7c0db34064b8bf4d5bc019b`

## Compiler report

```text
'Primorial.PacketCuts.transfer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCuts.centering' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCuts.fold_five' does not depend on any axioms
'Primorial.PacketCuts.nearest' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCuts.period_budget' depends on axioms: [propext, Quot.sound]
'Primorial.PacketCuts.harmonic_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCuts.isolate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCuts.sample_spin' does not depend on any axioms
'Primorial.PacketCuts.class_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCuts.lifted' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PacketCuts.selected' does not depend on any axioms
'Primorial.PacketCuts.tile' depends on axioms: [propext]
```
