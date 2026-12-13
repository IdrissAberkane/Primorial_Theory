# Chapter 22 · TabooPhases

**13 December 2026.** The [Lean unit](Checked/TabooPhases.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH22.md) uses it in Part B.

**Checked components.** The unit covers integer identities for prime clocks, cancellation under translation, a derivative obstruction, all thirteen pair counts, a differing triple count, rounding, sample bounds and the three-residue example. Formal coverage is partial. Fourier inversion, cyclotomic arguments and statistical conclusions have written proofs. See the [finite checks](../Certificates/ch22_phases.py) for numerical comparisons.

Run `lean -DwarningAsError=true Checked/TabooPhases.lean` in this directory.

**SHA-256** `e1705ab831e4f1dd19fb4e3952e5af4f6ba8709257b02cf2de388846a35fb390`

## Compiler report

```text
'Primorial.TabooPhases.unit_sum' depends on axioms: [propext]
'Primorial.TabooPhases.conjugate_bound' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPhases.coordinate_shift' depends on axioms: [propext, Quot.sound]
'Primorial.TabooPhases.phase_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPhases.derivative_obstruction' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPhases.triple_normalization' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPhases.same_pairs' does not depend on any axioms
'Primorial.TabooPhases.distinct_triples' does not depend on any axioms
'Primorial.TabooPhases.third_moment' depends on axioms: [propext, Quot.sound]
'Primorial.TabooPhases.strict_rounding' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPhases.sample_exponent' does not depend on any axioms
'Primorial.TabooPhases.median_bound' depends on axioms: [propext]
'Primorial.TabooPhases.omitted_triples' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPhases.centred_values' does not depend on any axioms
'Primorial.TabooPhases.stabilizer' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooPhases.energy_constant' does not depend on any axioms
```
