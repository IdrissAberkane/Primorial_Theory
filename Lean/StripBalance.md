# Chapter 13 · StripBalance

**13 December 2026.** The [Lean unit](Checked/StripBalance.lean) checks 21 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH13.md) uses it for CH13.LEM005, THM005, PROP005 and COR005.

The formal proofs check the divisibility of the reduced conductor, the phase arithmetic and translation identity, the Jacobian scaling, the weighted pair expansion for arbitrary finite lists with rational entries, the precise lower equality test for a positive weighted list, the contrast inequality, repeated blocks, rational variance identities and numerical examples. The Fourier reduction of primitive characters, the measurable change of variables and the general identification of the matrix blocks and their singular values use the written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/StripBalance.lean` in this directory. The [arithmetic certificate](../Certificates/ch13_strip.py) uses divisor inversion, rational weighted comparisons and direct forward ACV updates through modulus 729.

**SHA-256** `ac6f39ff4abab8bf2e038c26aab9711e397c7b9b22d0c48de30e422992bc7aae`

## Compiler report

```text
'Primorial.StripBalance.residual_order' depends on axioms: [propext, Quot.sound]
'Primorial.StripBalance.phase_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.transport_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.jacobian' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.phase_count' does not depend on any axioms
'Primorial.StripBalance.overlap_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.shift_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.pooled_example' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.excess' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.lower_sharp' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.contrast_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.residual_example' does not depend on any axioms
'Primorial.StripBalance.triple_power' depends on axioms: [propext]
'Primorial.StripBalance.singular_square' depends on axioms: [propext]
'Primorial.StripBalance.repeat_rows' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.block_deviation' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.between_groups' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.transfer_scale' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.StripBalance.three_blocks' does not depend on any axioms
'Primorial.StripBalance.gain_example' depends on axioms: [propext, Classical.choice, Quot.sound]
```
