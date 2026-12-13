# Chapter 16 · BakerVolume

**13 December 2026.** The [Lean unit](Checked/BakerVolume.lean) checks 17 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH16.md) uses it in part G.

**Checked components.** Legal progressions, phase quotas, cyclic loads and reached pairs. Formal coverage is partial. The [finite checks](../Certificates/ch16_baker.py) and written arguments are separate evidence.

Run `lean -DwarningAsError=true Checked/BakerVolume.lean` in this directory.

**SHA-256** `0eef5914bfba3812733d3fca2a4bc745d85d8dcbd9bfa4653ba89c3751f3f428`

## Compiler report

```text
'Primorial.BakerVolume.common_stride' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BakerVolume.strip_period' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BakerVolume.common_input' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BakerVolume.adjacent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BakerVolume.separated' depends on axioms: [propext, Quot.sound]
'Primorial.BakerVolume.close_edge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.BakerVolume.two_edges' depends on axioms: [propext, Quot.sound]
'Primorial.BakerVolume.close_cycle' depends on axioms: [propext, Quot.sound]
'Primorial.BakerVolume.interrupted' depends on axioms: [propext, Quot.sound]
'Primorial.BakerVolume.balance' depends on axioms: [propext, Quot.sound]
'Primorial.BakerVolume.jump' depends on axioms: [propext]
'Primorial.BakerVolume.period_run' depends on axioms: [propext]
'Primorial.BakerVolume.lower_budget' depends on axioms: [propext, Quot.sound]
'Primorial.BakerVolume.odd_budget' depends on axioms: [propext, Quot.sound]
'Primorial.BakerVolume.two_incomplete' depends on axioms: [propext, Quot.sound]
'Primorial.BakerVolume.wait_budget' depends on axioms: [propext, Quot.sound]
'Primorial.BakerVolume.example_offsets' does not depend on any axioms
```
