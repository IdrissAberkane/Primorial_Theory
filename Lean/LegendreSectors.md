# Chapter 20 · LegendreSectors

**13 December 2026.** The [Lean unit](Checked/LegendreSectors.lean) checks 11 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH20.md) uses it in Part H.

**Checked components.** Squared weights, progression indexing, minimum spacing on odd lifts, deletion margins and merged atoms. The sieve estimates, fixed-modulus prime input and asymptotic analysis are outside the formal coverage. Formal coverage is partial. See the [finite checks](../Certificates/ch20_sectors.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/LegendreSectors.lean` in this directory.

**SHA-256** `840515fdba32d0109418ee3db6a4d4045c0ac1ca7220dd6437302798092ef772`

## Compiler report

```text
'Primorial.LegendreSectors.sieve_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreSectors.two_divisors' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreSectors.progression' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreSectors.spacing' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreSectors.short_arc' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreSectors.margin' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreSectors.deletion' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreSectors.combine' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreSectors.sum_charge' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreSectors.scaled_angle' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreSectors.example_comparison' does not depend on any axioms
```
