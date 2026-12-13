# Chapter 17 · RailGram

**13 December 2026.** The [Lean unit](Checked/RailGram.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH17.md) uses it in part C.

**Checked components.** Signed sums, residual intersections, floor indicators and cyclic second differences. Formal coverage is partial. The [finite checks](../Certificates/ch17_gram.py) and written proofs are separate evidence.

Run `lean -DwarningAsError=true Checked/RailGram.lean` in this directory.

**SHA-256** `da7d4040a01896431eff75612fe6a3600ba60ed31d4924f193cfdd4cb35c486b`

## Compiler report

```text
'Primorial.RailGram.cancel' depends on axioms: [propext, Quot.sound]
'Primorial.RailGram.prefix_sum' depends on axioms: [propext, Quot.sound]
'Primorial.RailGram.union_count' depends on axioms: [propext, Quot.sound]
'Primorial.RailGram.centre' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RailGram.gram' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RailGram.seven' does not depend on any axioms
'Primorial.RailGram.indicator' depends on axioms: [propext, Quot.sound]
'Primorial.RailGram.column' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RailGram.quotient' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RailGram.laplace' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.RailGram.seam' depends on axioms: [propext, Quot.sound]
'Primorial.RailGram.prefix_squares' depends on axioms: [propext, Classical.choice, Quot.sound]
```
