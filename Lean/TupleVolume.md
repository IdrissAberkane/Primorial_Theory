# Chapter 18 · TupleVolume

**13 December 2026.** The [Lean unit](Checked/TupleVolume.lean) checks fourteen theorems under Lean 4.36.0 with Std. [Part E](../Chapters/CH18.md) uses them for ordered samples of distinct primes.

**Checked components.** Pair and triple deletion, the decomposition into complete and residual visits, the algebra of the cycle recurrence and its majorant, balancing and removal of cross pairs. The permutation argument, CRT correspondence, CCT estimates and limits use written proofs. The [finite checks](../Certificates/ch18_tuples.py) are independent.

Run `lean -DwarningAsError=true Checked/TupleVolume.lean` in this directory.

**SHA-256** `0ad599d2062a68352575af9b393ac4d6c7e77fad73323186669bb072c4567670`

## Compiler report

```text
'Primorial.TupleVolume.pair_delete' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.cycle_three' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.triple_delete' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.decompose' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.residual' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.pair_expand' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.clock' does not depend on any axioms
'Primorial.TupleVolume.recurrence' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.majorant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.balanced' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.even_four' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.block_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.change_sign' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TupleVolume.balanced_pair' does not depend on any axioms
```
