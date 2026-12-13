# Chapter 19 · SiblingFibres

**13 December 2026.** The [Lean unit](Checked/SiblingFibres.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH19.md) uses it for CH19.LEM002, THM002, PROP002 and COR002.

The checks cover the affine update, translation and odd slot calculation, three explicit paths to 47, complete packet centring, unmatched counts, endpoint cuts, translation through an extra step, pooling, the final cycle cost, the complement bound and addition of level charges. The general parametrization, the conditional laws and the integrated run argument use the written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/SiblingFibres.lean` in this directory. The [finite certificate](../Certificates/ch19_siblings.py) compares a direct odd iteration with the expenditure construction and tests the weighted estimates.

**SHA-256** `94987c5c9aa03186a39242038263aa43b1813106c441b983c9ab87b8105dc8e1`

## Compiler report

```text
'Primorial.SiblingFibres.advance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingFibres.translate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingFibres.odd_step' depends on axioms: [propext]
'Primorial.SiblingFibres.odd_slot' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingFibres.triple' does not depend on any axioms
'Primorial.SiblingFibres.colours' does not depend on any axioms
'Primorial.SiblingFibres.centred' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingFibres.unmatched' depends on axioms: [propext]
'Primorial.SiblingFibres.cut' depends on axioms: [propext, Quot.sound]
'Primorial.SiblingFibres.extend' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingFibres.pool' does not depend on any axioms
'Primorial.SiblingFibres.pool_signed' depends on axioms: [propext, Quot.sound]
'Primorial.SiblingFibres.balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SiblingFibres.complement' depends on axioms: [propext, Quot.sound]
'Primorial.SiblingFibres.layers' depends on axioms: [propext, Classical.choice, Quot.sound]
```
