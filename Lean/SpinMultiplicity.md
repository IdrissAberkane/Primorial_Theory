# Chapter 12 · SpinMultiplicity

**12 December 2026.** The [Lean unit](Checked/SpinMultiplicity.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH12.md) uses it for CH12.LEM001, THM001, PROP001 and COR001.

The checks cover the product of active multiplicities, Pascal recurrence, support and midpoint arithmetic, the covariance reduction given equal off-diagonal entries and fixed total, local field and parity identities, the three-axis expansion, and cleared rational inequalities. The CRT interpretation, bridge law, cosine integrals, monotonicity and comparison of the two integrals rely on the written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/SpinMultiplicity.lean` in this directory. The [integer and rational certificate](../Certificates/ch12_spin.py) checks full residue progressions, individual sign paths, bridges, field evaluations and modes. The polynomial checks also cover distinct odd axes that need not be primes. Direct CRT tests use only distinct prime factors.

**SHA-256** `8dbbbb5416a9815651eba82aded21f8edb47cc5a190d7cce018d90a61e8d9de6`

## Compiler report

```text
'Primorial.SpinMultiplicity.neutral_or_sign' depends on axioms: [propext, Quot.sound]
'Primorial.SpinMultiplicity.active_volume' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinMultiplicity.pascal_step' does not depend on any axioms
'Primorial.SpinMultiplicity.outside' depends on axioms: [propext, Quot.sound]
'Primorial.SpinMultiplicity.central_six' does not depend on any axioms
'Primorial.SpinMultiplicity.bridge_split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinMultiplicity.bridge_balance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinMultiplicity.prefix_cov' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinMultiplicity.bridge_six' does not depend on any axioms
'Primorial.SpinMultiplicity.mirror' depends on axioms: [propext]
'Primorial.SpinMultiplicity.split_field' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinMultiplicity.parity_field' depends on axioms: [propext, Quot.sound]
'Primorial.SpinMultiplicity.three_axis_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinMultiplicity.ratio_step' depends on axioms: [propext]
'Primorial.SpinMultiplicity.alternating_step' depends on axioms: [propext, Quot.sound]
'Primorial.SpinMultiplicity.chord_margin' does not depend on any axioms
```
