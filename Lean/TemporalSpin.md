# Chapter 12 · TemporalSpin

**12 December 2026.** The [Lean unit](Checked/TemporalSpin.lean) checks 22 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH12.md) uses it for CH12.LEM007, THM007, PROP007 and COR007.

- CH12.LEM007. Rational exponent margins for $\delta=7/82$, normalized derivative identities and the two terms in a low-frequency bound.
- CH12.THM007. The bin index equals a quotient modulo the number of bins. A changed bin or divisibility flag forces a multiple of the modulus inside the stated integer range.
- CH12.PROP007. Exact binary order of the coefficient, distinct shifted bins for a power of three modulo a power of two, separation, cumulative cost and coefficient bounds.
- CH12.COR007. Multiplicity of the binary refinements of a prescribed sign word, relative-error scaling and the strict comparison at the threshold $7/656$.

The angular estimates, measure arguments and transfer of the full temporal distribution use the written proofs. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/TemporalSpin.lean` in this directory.

**SHA-256** `9f9936af8601391f291d3161999149f523b6076793bcffa9c7118340e7aefaa3`

## Compiler report

```text
'Primorial.TemporalSpin.exponent_slack' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.derivative_gaps' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.normalized' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.scale' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.low_frequency' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.bin_floor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.changed_quotient' depends on axioms: [propext]
'Primorial.TemporalSpin.bin_change' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.with_flags' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.odd_factor' depends on axioms: [propext]
'Primorial.TemporalSpin.exact_shift' depends on axioms: [propext]
'Primorial.TemporalSpin.distinct_bins' depends on axioms: [propext, Quot.sound]
'Primorial.TemporalSpin.separate' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.spend' depends on axioms: [propext, Quot.sound]
'Primorial.TemporalSpin.cost_bound' depends on axioms: [propext, Quot.sound]
'Primorial.TemporalSpin.coeff_bound' depends on axioms: [propext]
'Primorial.TemporalSpin.bin_bound' depends on axioms: [propext]
'Primorial.TemporalSpin.sign_partition' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.relative_scale' depends on axioms: [propext]
'Primorial.TemporalSpin.relative_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.critical' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TemporalSpin.subcritical' depends on axioms: [propext, Classical.choice, Quot.sound]
```
