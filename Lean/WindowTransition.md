# Chapter 21 · WindowTransition

**13 December 2026.** The [Lean unit](Checked/WindowTransition.lean) checks 13 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH21.md) uses it in Part G.

**Checked components.** Tent arithmetic, parity, CRT representatives, block costs and the threshold comparison and the exact opening example. The limiting analysis, prime estimates and continuous optimization have written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch21_transition.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/WindowTransition.lean` in this directory.

**SHA-256** `a46b50fea6e6c05d09b34789df081f97a56e48570d770e0b02eb84d0ff03bb23`

## Compiler report

```text
'Primorial.WindowTransition.peak_loss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowTransition.tent_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowTransition.double_layers' depends on axioms: [propext, Quot.sound]
'Primorial.WindowTransition.half_residue' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowTransition.half_witness' depends on axioms: [propext, Quot.sound]
'Primorial.WindowTransition.crt_interval' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowTransition.shifted_tick' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowTransition.short_scale' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowTransition.band_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowTransition.crossover' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowTransition.split_loss' depends on axioms: [propext, Quot.sound]
'Primorial.WindowTransition.ticks' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.WindowTransition.visits' does not depend on any axioms
```
