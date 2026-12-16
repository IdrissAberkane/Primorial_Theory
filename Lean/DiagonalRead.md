# Chapter 23 · DiagonalRead

**Updated 16 December 2026.** The [Lean unit](Checked/DiagonalRead.lean) checks 20 finite components of [Part M](../Chapters/CH23.md#goedel-diagonal) in Lean 4.36.0 with Std.

- CH23.LEM014 covers the binary marker, sampling ratio, C identity and the two finite capacity thresholds for 593,775 inputs. Counting the subsets and proving that the decoder is reversible are written arguments.
- CH23.THM021 covers the forward law, ancestry, division, overshoot and the ninth power.
- CH23.THM022 and CH23.PROP014 cover the interaction factors, layer sums, lifts and congruence compatibility.
- CH23.THM023 and CH23.COR016 cover cell discrepancies, exponents, the two-row identity and product bounds.

The full CRT reading argument, analytic CCT input, asymptotic bounds and stochastic matrix argument are written proofs. The snippets check finite steps within them.

Run `lean -DwarningAsError=true Checked/DiagonalRead.lean` here.

**SHA-256** `06b1a411e343dbbb116a36572f2ea6e19b2d9e655f1cbd72783e0c12e6fc0906`

## Compiler report

```text
'Primorial.DiagonalRead.marker' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DiagonalRead.clip_ratio' depends on axioms: [propext]
'Primorial.DiagonalRead.c_digit' depends on axioms: [propext, Quot.sound]
'Primorial.DiagonalRead.forward' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DiagonalRead.ancestor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DiagonalRead.replay_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DiagonalRead.too_large' depends on axioms: [propext, Quot.sound]
'Primorial.DiagonalRead.gap_nine' does not depend on any axioms
'Primorial.DiagonalRead.compare_interaction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DiagonalRead.layer_sum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DiagonalRead.one_lift' does not depend on any axioms
'Primorial.DiagonalRead.reuse' does not depend on any axioms
'Primorial.DiagonalRead.coincidence' depends on axioms: [propext, Quot.sound]
'Primorial.DiagonalRead.nested_bit' depends on axioms: [propext]
'Primorial.DiagonalRead.matrix_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DiagonalRead.cell_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DiagonalRead.exponent' does not depend on any axioms
'Primorial.DiagonalRead.two_rows' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.DiagonalRead.product_step' does not depend on any axioms
'Primorial.DiagonalRead.parking_bits_30' does not depend on any axioms
```
