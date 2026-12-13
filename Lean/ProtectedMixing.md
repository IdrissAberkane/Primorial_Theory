# Chapter 15 · ProtectedMixing

**13 December 2026.** The [Lean unit](Checked/ProtectedMixing.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH15.md) uses it for CH15.LEM001, THM001, PROP001 and COR001.

The unit checks reserve transport, the backward choice in two cells, signed interval maxima, the event ratio bound and the packet comparison. The iterations, optimization over arbitrary finite spaces and probability estimates rely on the written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/ProtectedMixing.lean` in this directory. The [finite certificate](../Certificates/ch15_safety.py) supplies independent numerical checks.

**SHA-256** `6abb905977039cab36750c0905ef57e83e04331fc342f86bae85831c39475c4a`

## Compiler report

```text
'Primorial.ProtectedMixing.floor_add' depends on axioms: [propext, Quot.sound]
'Primorial.ProtectedMixing.floor_transport' depends on axioms: [propext, Quot.sound]
'Primorial.ProtectedMixing.column' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ProtectedMixing.support' depends on axioms: [propext, Quot.sound]
'Primorial.ProtectedMixing.attained' depends on axioms: [propext, Quot.sound]
'Primorial.ProtectedMixing.best_future' depends on axioms: [propext, Quot.sound]
'Primorial.ProtectedMixing.excess' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ProtectedMixing.fill' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ProtectedMixing.event_cap' depends on axioms: [propext, Quot.sound]
'Primorial.ProtectedMixing.sharp_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ProtectedMixing.ratio_switch' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ProtectedMixing.residual' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.ProtectedMixing.packet' depends on axioms: [propext, Quot.sound]
'Primorial.ProtectedMixing.triple_cap' depends on axioms: [propext, Quot.sound]
'Primorial.ProtectedMixing.cycle_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
```
