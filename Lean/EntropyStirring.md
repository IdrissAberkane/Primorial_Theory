# Chapter 23 · EntropyStirring

**13 December 2026.** [The standalone unit](Checked/EntropyStirring.lean) checks 17 components of [Part J](../Chapters/CH23.md#entropy-and-stirring) under Lean 4.36.0 with Std.

- CH23.THM012 and CH23.COR012 cover leaf errors, centring, the two-prime capacity and the numerator of the interpolation bound.
- CH23.LEM011 checks the two trapezoid masses after clearing denominators, the cross-product square and a kernel inequality.
- CH23.PROP011 covers log-price coefficients, signed pairs, the second moment and tilt parameter.
- CH23.THM013 and CH23.THM014 cover a fourth-power bound, scaling of moments, the tilt difference, the Gaussian square and the final split.

**Scope.** These are algebraic checks, including identities conditional on the given coefficients. The sieve, real logarithms, analytic inequalities, weak convergence and entropy limits are written arguments.

Run `lean -DwarningAsError=true Checked/EntropyStirring.lean` in this directory.

**SHA-256** `9054a95fed72482bce7090b1f8039e927cedb12ab088580c950216a7eed29fbe`

## Compiler report

```text
'Primorial.EntropyStirring.leaf_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.squared_loss' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.tree_balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.pair_capacity' depends on axioms: [propext, Quot.sound]
'Primorial.EntropyStirring.half_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.trap_weights' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.gap_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.kernel_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.split_logs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.binary_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.pair_moment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.tilt_parameter' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.small_bias' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.total_leakage' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.tilt_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.gaussian_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.EntropyStirring.visible_and_hidden' depends on axioms: [propext, Classical.choice, Quot.sound]
```
