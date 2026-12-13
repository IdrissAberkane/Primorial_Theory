# Chapter 15 · InverseMemory

**13 December 2026.** The [Lean unit](Checked/InverseMemory.lean) checks 19 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH15.md) uses it for CH15.LEM002, THM002, PROP002 and COR002.

The checks establish the count of zeros for arbitrary finite code strings, the digit erasure identity, local norm bounds, signed extremal arithmetic, rank arithmetic and integer identities underlying the overlap bound. The measure, rank, stationary, moment and limiting arguments use the written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/InverseMemory.lean` in this directory. The [finite certificate](../Certificates/ch15_inverse.py) supplies independent numerical checks.

**SHA-256** `a2bce553bc05e9b1a19f4826060d647c33a2b31ad90f0446f5ad9762d7efe8ac`

## Compiler report

```text
'Primorial.InverseMemory.zero_count' depends on axioms: [propext]
'Primorial.InverseMemory.v_step' depends on axioms: [propext, Quot.sound]
'Primorial.InverseMemory.final_x' depends on axioms: [propext]
'Primorial.InverseMemory.erase_digit' depends on axioms: [propext, Quot.sound]
'Primorial.InverseMemory.surviving' depends on axioms: [propext, Quot.sound]
'Primorial.InverseMemory.inverse_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.InverseMemory.recover' depends on axioms: [propext, Quot.sound]
'Primorial.InverseMemory.extreme_pair' does not depend on any axioms
'Primorial.InverseMemory.rank_drop' depends on axioms: [propext, Quot.sound]
'Primorial.InverseMemory.odd_clock' does not depend on any axioms
'Primorial.InverseMemory.mass_pair' depends on axioms: [propext, Quot.sound]
'Primorial.InverseMemory.square_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.InverseMemory.stationary_square' does not depend on any axioms
'Primorial.InverseMemory.spread' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.InverseMemory.two_shifts' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.InverseMemory.moving_average' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.InverseMemory.overlap_floor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.InverseMemory.adjacent_scales' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.InverseMemory.cubic_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
```
