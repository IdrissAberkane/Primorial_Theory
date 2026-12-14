# Chapter 23 · PublicClocks

**14 December 2026.** [The standalone unit](Checked/PublicClocks.lean) checks 19 components of [Part K](../Chapters/CH23.md#public-prime-clocks) under Lean 4.36.0 with Std.

- CH23.LEM012 covers the odd square, reciprocal arithmetic, nonnegativity and cancellation.
- CH23.PROP012 covers splitting a class, the sign counts and the geometric sum.
- CH23.THM015 and CH23.COR013 check the integer capacity, scale transition, geometric growth, run count and odd-cycle bias.
- CH23.THM016 and CH23.COR014 cover the boundary cost, the window fraction, mean ticket multiplier and division in the crossing bound.
- CH23.THM017 checks the posterior variation numerator and the inner and outer interval bounds.

**Scope.** These formal checks concern finite components. The Fourier estimate, distribution of prime sizes, entropy inequalities, log optimization and asymptotic conclusions are written proofs.

Run `lean -DwarningAsError=true Checked/PublicClocks.lean` in this directory.

**SHA-256** `fa27523067e50997a0d87b91705fa00d0335c105c8704e15eb7f97fbd693a9d6`

## Compiler report

```text
'Primorial.PublicClocks.odd_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PublicClocks.telescope' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PublicClocks.square_nonneg' depends on axioms: [propext, Quot.sound]
'Primorial.PublicClocks.dual_cancel' depends on axioms: [propext, Quot.sound]
'Primorial.PublicClocks.split_loss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PublicClocks.split_nonneg' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PublicClocks.level_sum' depends on axioms: [propext, Quot.sound]
'Primorial.PublicClocks.class_score' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PublicClocks.capacity_step' does not depend on any axioms
'Primorial.PublicClocks.boundary_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PublicClocks.geometric' depends on axioms: [propext, Quot.sound]
'Primorial.PublicClocks.runs_merge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PublicClocks.odd_imbalance' depends on axioms: [propext, Quot.sound]
'Primorial.PublicClocks.tile_cost' does not depend on any axioms
'Primorial.PublicClocks.coarse_bound' depends on axioms: [propext, Quot.sound]
'Primorial.PublicClocks.stake' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PublicClocks.crossing' depends on axioms: [propext]
'Primorial.PublicClocks.interval_bracket' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PublicClocks.posterior_tv' depends on axioms: [propext, Classical.choice, Quot.sound]
```
