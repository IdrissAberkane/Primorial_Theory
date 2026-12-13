# Chapter 18 · CutPrimitive

**13 December 2026.** The [Lean unit](Checked/CutPrimitive.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH18.md) uses it in part B.

**Checked components.** Primitive closure, the two cell weights, the variance square, the tick-three example, integer summation by parts, the split at a cut, the seven endpoint differences, the two-row implication, variation on a rising edge, jump subadditivity, cancellation and a scaled inverse bound. Formal coverage is partial. The integration, analytic estimates and asymptotic statements use the written proofs. The [finite checks](../Certificates/ch18_endpoints.py) use rational arithmetic.

Run `lean -DwarningAsError=true Checked/CutPrimitive.lean` in this directory.

**SHA-256** `a142f9763b893620943aafafa134895f540780df061745d57bb31ed9e8025f2a`

## Compiler report

```text
'Primorial.CutPrimitive.closing' depends on axioms: [propext, Quot.sound]
'Primorial.CutPrimitive.cell_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CutPrimitive.range_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CutPrimitive.tick_three' does not depend on any axioms
'Primorial.CutPrimitive.summation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CutPrimitive.split_cut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.CutPrimitive.rectangle' does not depend on any axioms
'Primorial.CutPrimitive.endpoints' depends on axioms: [propext, Quot.sound]
'Primorial.CutPrimitive.rising' depends on axioms: [propext, Quot.sound]
'Primorial.CutPrimitive.jump' depends on axioms: [propext, Quot.sound]
'Primorial.CutPrimitive.unchanged' depends on axioms: [propext, Quot.sound]
'Primorial.CutPrimitive.witness' depends on axioms: [propext, Quot.sound]
```
