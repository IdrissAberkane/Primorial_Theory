# Chapter 20 · LegendrePairs

**13 December 2026.** The [Lean unit](Checked/LegendrePairs.lean) checks 13 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH20.md) uses it in Part A.

**Checked components.** The unit covers integer multiplicities, the bound on a pair product, square identities for the sublevel widths, telescoping, and examples at 13. Formal coverage is partial. The limits over primes, entropy laws, integrations and simultaneous bounds use written proofs. See the [finite checks](../Certificates/ch20_pairs.py) for the numerical comparisons.

Run `lean -DwarningAsError=true Checked/LegendrePairs.lean` in this directory.

**SHA-256** `d316decef73491923bc1fe75969915a5e44c19676f133b4f4393c8ae1c57722f`

## Compiler report

```text
'Primorial.LegendrePairs.lap' depends on axioms: [propext, Quot.sound]
'Primorial.LegendrePairs.pair_size' depends on axioms: [propext, Quot.sound]
'Primorial.LegendrePairs.mass_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePairs.first_lap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePairs.peak_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePairs.pair_example' does not depend on any axioms
'Primorial.LegendrePairs.interval_width' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePairs.lobe' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendrePairs.crossing' does not depend on any axioms
'Primorial.LegendrePairs.support' depends on axioms: [propext, Quot.sound]
'Primorial.LegendrePairs.order_swap' depends on axioms: [propext, Quot.sound]
'Primorial.LegendrePairs.remainder' depends on axioms: [propext, Quot.sound]
'Primorial.LegendrePairs.saturation' does not depend on any axioms
```
