# Chapter 12 · SpinAction

**12 December 2026.** This [Lean unit](Checked/SpinAction.lean) checks 20 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH12.md) uses them for CH12.LEM002, THM002, PROP002 and COR002.

The checks cover the comparison of successive terms at the binomial mode, a finite sum bound, block displacements, the two-block variance identity and the exact reflection map on Boolean strings. The reflection is a length-preserving involution. Its effect on the constrained sets is verified by `reflect_bridge`. The last declarations cover the endpoint algebra and dyadic refinement. Real logarithmic estimates, convexity, compactness and the probability limits rely on the written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/SpinAction.lean` in this directory. The [certificate](../Certificates/ch12_action.py) checks exact finite prefactors, split counts, first-contact identities and crossing costs.

**SHA-256** `f4057c0c4d8ae07f3f6649ff1662bb613b63194ee72f9e657f557eebbeac7658`

## Compiler report

```text
'Primorial.SpinAction.mode_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinAction.mode_before' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinAction.mode_after' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinAction.mode_total' depends on axioms: [propext, Quot.sound]
'Primorial.SpinAction.block_deviation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinAction.successive_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinAction.bridge_split' depends on axioms: [propext, Quot.sound]
'Primorial.SpinAction.turn' depends on axioms: [propext, Quot.sound]
'Primorial.SpinAction.at_barrier' depends on axioms: [propext]
'Primorial.SpinAction.same_length' depends on axioms: [propext]
'Primorial.SpinAction.twice' depends on axioms: [propext, Quot.sound]
'Primorial.SpinAction.crossing' depends on axioms: [propext, Quot.sound]
'Primorial.SpinAction.preserve_hit' depends on axioms: [propext]
'Primorial.SpinAction.reflected_height' depends on axioms: [propext, Quot.sound]
'Primorial.SpinAction.reflect_bridge' depends on axioms: [propext, Quot.sound]
'Primorial.SpinAction.reflected_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinAction.step_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinAction.dyadic_refine' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinAction.tent_endpoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinAction.tent_pinned' depends on axioms: [propext, Classical.choice, Quot.sound]
```
