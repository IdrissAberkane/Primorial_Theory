# Chapter 12 · PathGauge

**12 December 2026.** The [Lean unit](Checked/PathGauge.lean) checks 22 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH12.md) uses it for CH12.LEM004, THM004, PROP004 and COR004.

The unit checks telescoping and circulation along lists of vertices, rational sum and transition factors, cancellation after returning to a base point, the common-rate calculation, the signed four-edge obstruction, inverse ACV branches, the affine shift induction and the integer comparisons for the moment estimate and the uniform constant. The remaining arguments for directed graphs, logarithms, integration, and the distinct ancestors of a simple path are mathematical proofs in the text. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/PathGauge.lean` in this directory. The [certificate](../Certificates/ch12_gauge.py) independently verifies bridge products, cylinder counts and positive ACV paths with integer and rational arithmetic.

**SHA-256** `5f7900daadab80030ed0f59d2882274e131ab2b61d5fc9eb7c75b0dd8a22d113`

## Compiler report

```text
'Primorial.PathGauge.boundary' depends on axioms: [propext, Quot.sound]
'Primorial.PathGauge.circulation' depends on axioms: [propext, Quot.sound]
'Primorial.PathGauge.common_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PathGauge.sum_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PathGauge.doob' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PathGauge.two_paths' depends on axioms: [propext, Quot.sound]
'Primorial.PathGauge.potential' depends on axioms: [propext, Quot.sound]
'Primorial.PathGauge.repeat_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PathGauge.periods' depends on axioms: [propext, Quot.sound]
'Primorial.PathGauge.common_rate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PathGauge.square_obstruction' depends on axioms: [propext, Quot.sound]
'Primorial.PathGauge.inverse_steps' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PathGauge.shift_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PathGauge.block_limit' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PathGauge.moment_bounds' does not depend on any axioms
'Primorial.PathGauge.tail_ratios' does not depend on any axioms
'Primorial.PathGauge.exp_bound' does not depend on any axioms
'Primorial.PathGauge.uniform_loss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PathGauge.three_edges' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PathGauge.c_loop' depends on axioms: [propext, Quot.sound]
'Primorial.PathGauge.ratio_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PathGauge.standard_power' depends on axioms: [propext, Classical.choice, Quot.sound]
```
