# Chapter 14 · HybridCut

**13 December 2026.** The [Lean unit](Checked/HybridCut.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH14.md) uses it for CH14.LEM003, THM003, PROP003 and COR003.

The unit checks strip bounds, shifts of prefixes, split-node balances, cut charges, integral translation in the rounding argument, the gap bound and the arithmetic example. The network optimization, extension and limiting comparison use the written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/HybridCut.lean` in this directory. The [finite certificate](../Certificates/ch14_hybrid.py) supplies independent numerical checks.

**SHA-256** `ebe7ac8172c799a7b4d53329554f8c325c70fcc700c873db9b3e8d453e8fb0ec`

## Compiler report

```text
'Primorial.HybridCut.strip' depends on axioms: [propext, Quot.sound]
'Primorial.HybridCut.shift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HybridCut.link' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HybridCut.split_cell' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HybridCut.realise' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HybridCut.crossing' does not depend on any axioms
'Primorial.HybridCut.correction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HybridCut.incidence' depends on axioms: [propext]
'Primorial.HybridCut.cut_slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HybridCut.rounding' depends on axioms: [propext, Quot.sound]
'Primorial.HybridCut.adjacent' depends on axioms: [propext, Quot.sound]
'Primorial.HybridCut.extend' depends on axioms: [propext, Quot.sound]
'Primorial.HybridCut.gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HybridCut.elbow' depends on axioms: [propext, Quot.sound]
'Primorial.HybridCut.sample' does not depend on any axioms
```
