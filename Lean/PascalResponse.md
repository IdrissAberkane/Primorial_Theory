# Chapter 11 · PascalResponse

**12 December 2026.** The [checked unit](Checked/PascalResponse.lean) for [Chapter 11](../Chapters/CH11.md) verifies 17 declarations under Lean 4.36.0 with Std.

- CH11.LEM004 checks the Euclidean slot decomposition, geometric moment equation and variance of a rescaled wait.
- CH11.THM004 checks the product bound for cleared integer weights and the sum of exponents.
- CH11.PROP004 checks the identity for cubing the clock, the retained residue of the factor and the squared trit norm.
- CH11.COR004 checks the lower bound on each X action in the physical coordinate and the order of the prefix and suffix product.

The identification of the phase laws, the real derivatives, the asymptotic statements and the total variation bounds are proved in the manuscript. The [finite tests](../Certificates/ch11_pascal.py) use direct integer evaluation and rational probabilities. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/PascalResponse.lean` in this directory.

**SHA-256** `0852141e9f7cdd858391abc0b80df248def71f743f2e4a98d271dc84759111d4`

## Compiler report

```text
'Primorial.PascalResponse.slot_split' depends on axioms: [propext]
'Primorial.PascalResponse.packet' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalResponse.geometric_moments' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalResponse.scale_variance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalResponse.mixture' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalResponse.exact_remainder' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalResponse.survival' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalResponse.triangle' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalResponse.clock_lift' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalResponse.clock_unit' depends on axioms: [propext]
'Primorial.PascalResponse.trit_norm' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalResponse.slope_mod' depends on axioms: [propext, Quot.sound]
'Primorial.PascalResponse.cube_difference' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalResponse.half_launch' depends on axioms: [propext, Quot.sound]
'Primorial.PascalResponse.prefix_increment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalResponse.remainder_order' depends on axioms: [propext, Quot.sound]
'Primorial.PascalResponse.normalizing' depends on axioms: [propext, Classical.choice, Quot.sound]
```
