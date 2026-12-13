# Chapter 24 · FrontierPrimes

**13 December 2026.** The [Lean unit](Checked/FrontierPrimes.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH24.md) uses it in Part B.

**Checked components.** Exponent comparisons, the two floor remainders, square and divisor identities, the majorant, excess and scale inequalities, repeated hits, fraction comparisons and numerical examples. Formal coverage is partial. The exponential sum estimates, general sieve optimization, limit laws and recovery arguments have written proofs. See the [finite checks](../Certificates/ch24_primes.py).

Run `lean -DwarningAsError=true Checked/FrontierPrimes.lean` in this directory.

**SHA-256** `65625606fbbea93a449a0d55c6ba96546ba98b13a53f848a063550ecc57e6082`

## Compiler report

```text
'Primorial.FrontierPrimes.first_margin' does not depend on any axioms
'Primorial.FrontierPrimes.small_frequency' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierPrimes.endpoint' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierPrimes.sieve_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierPrimes.divisor_swap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierPrimes.square_majorant' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierPrimes.excess_pairs' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierPrimes.scaled_remainder' does not depend on any axioms
'Primorial.FrontierPrimes.no_pair' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierPrimes.example_pair' does not depend on any axioms
'Primorial.FrontierPrimes.labels' depends on axioms: [propext]
'Primorial.FrontierPrimes.angle_gap' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierPrimes.pair_count' depends on axioms: [propext]
'Primorial.FrontierPrimes.shared_angle' does not depend on any axioms
```
