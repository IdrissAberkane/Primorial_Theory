# Chapter 9 · RankedWaits

**12 December 2026.** [The Lean unit](Checked/RankedWaits.lean) verifies 18 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH09.md) uses it for CH09.LEM003, THM003, PROP001, THM004 and COR002.

The slot remainders determine the rank. The proof checks both rank bounds, recovery from the actual wait, the recurrence comparison by induction and the gap seen from every tick including extremizers. The affine input congruences, the generating function, and the application to numerical addresses are written arguments.

Run `lean -DwarningAsError=true Checked/RankedWaits.lean` in this directory. The [integer tests](../Certificates/ch09_rank.py) complement the Lean declarations. Formal coverage remains partial.

**SHA-256** `735a9911c430bc66358b8de82d22829121704edc37f009890f5fab0069898b98`

## Compiler report

```text
'Primorial.RankedWaits.order' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RankedWaits.sorted' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RankedWaits.charge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RankedWaits.recover' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RankedWaits.classify' depends on axioms: [propext, Quot.sound]
'Primorial.RankedWaits.tri_ten' does not depend on any axioms
'Primorial.RankedWaits.tri_growth' depends on axioms: [propext, Quot.sound]
'Primorial.RankedWaits.binary_floor' depends on axioms: [propext, Quot.sound]
'Primorial.RankedWaits.first_hit' depends on axioms: [propext, Quot.sound]
'Primorial.RankedWaits.extremizers' depends on axioms: [propext, Quot.sound]
'Primorial.RankedWaits.gap_limits' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RankedWaits.opposite' depends on axioms: [propext, Quot.sound]
'Primorial.RankedWaits.largest' depends on axioms: [propext, Quot.sound]
'Primorial.RankedWaits.adjacent' depends on axioms: [propext, Quot.sound]
'Primorial.RankedWaits.two_missing' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RankedWaits.one_missing' depends on axioms: [propext, Quot.sound]
'Primorial.RankedWaits.cap' depends on axioms: [propext, Quot.sound]
'Primorial.RankedWaits.bulk' depends on axioms: [propext, Quot.sound]
```
