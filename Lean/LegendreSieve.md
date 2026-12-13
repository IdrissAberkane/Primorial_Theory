# Chapter 20 · LegendreSieve

**13 December 2026.** The [Lean unit](Checked/LegendreSieve.lean) checks 16 theorems under Lean 4.36.0 with Std. [Part F](../Chapters/CH20.md) uses these components for the zero tests.

**Checked components.** Smaller factors and prime squares, cofactor bounds, the cost of erasing a zero, exclusion of three large factors, count identities and the labelled TV example. Formal coverage is partial. Prime estimates, limiting measures, the integrated approximation and the complete distributional proof use the written argument. See the [finite checks](../Certificates/ch20_sieve.py) for exact arithmetic.

Run `lean -DwarningAsError=true Checked/LegendreSieve.lean` in this directory.

**SHA-256** `d66110e3da83bfb6831e6229d613df3c1843df876dd0beeec319fb03adadda08`

## Compiler report

```text
'Primorial.LegendreSieve.lower_side' does not depend on any axioms
'Primorial.LegendreSieve.strict_exception' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreSieve.square_budget' does not depend on any axioms
'Primorial.LegendreSieve.survival_example' does not depend on any axioms
'Primorial.LegendreSieve.missing_cofactor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreSieve.second_impossible' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreSieve.omitted' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreSieve.product_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreSieve.paired_hits' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreSieve.cap' does not depend on any axioms
'Primorial.LegendreSieve.hits_example' does not depend on any axioms
'Primorial.LegendreSieve.two_only' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreSieve.remove_one' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreSieve.min_sum' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreSieve.common_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreSieve.exact_vector' does not depend on any axioms
```
