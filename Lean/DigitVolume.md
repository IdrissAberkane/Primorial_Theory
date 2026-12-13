# Chapter 18 · DigitVolume

**13 December 2026.** The [Lean unit](Checked/DigitVolume.lean) checks 11 components under Lean 4.36.0 with Std in [Part G](../Chapters/CH18.md).

**Scope.** The integer results include a product bound, the decomposition and two overlap inequalities after clearing denominators, combination of the two bounds, the pooled example, prefix and opposite chord algebra, and two scale identities. The analytic input, digit geometry, angular maximization and limits use written proofs. The [certificate](../Certificates/ch18_digits.py) checks finite cases separately.

Run `lean -DwarningAsError=true Checked/DigitVolume.lean` in this directory.

**SHA-256** `d16a727ff2c788a60098c378ecf2829659fc29589ddc3dd3eaf78cc34c338701`

## Compiler report

```text
'Primorial.DigitVolume.clip_product' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DigitVolume.split_count' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DigitVolume.overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DigitVolume.moving_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DigitVolume.pooled_faces' does not depend on any axioms
'Primorial.DigitVolume.block_prefix' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DigitVolume.chord_pair' depends on axioms: [propext, Quot.sound]
'Primorial.DigitVolume.phase_swap' depends on axioms: [propext, Quot.sound]
'Primorial.DigitVolume.aligned' depends on axioms: [propext, Quot.sound]
'Primorial.DigitVolume.box_budget' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DigitVolume.two_scales' depends on axioms: [propext]
```
