# Chapter 20 · LegendreCurrent

**13 December 2026.** The [Lean unit](Checked/LegendreCurrent.lean) checks 12 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH20.md) uses it in Part G.

**Checked components.** Interval lengths, square entrances, telescoping, tent values and the sign and mean identities. The analytic profiles, angular extrema and limits use written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch20_circulation.py) for the numerical examples.

Run `lean -DwarningAsError=true Checked/LegendreCurrent.lean` in this directory.

**SHA-256** `cee65761c95064d6d50dbb6701cf7bd4a3bb7b9352f77fb7ad1489bee36c389e`

## Compiler report

```text
'Primorial.LegendreCurrent.lengths' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreCurrent.strict_switch' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreCurrent.mass_limits' does not depend on any axioms
'Primorial.LegendreCurrent.boundary' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreCurrent.centred' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreCurrent.density' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreCurrent.tent_left' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreCurrent.tent_right' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreCurrent.signs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreCurrent.simple_peak' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.LegendreCurrent.mean_shift' depends on axioms: [propext, Quot.sound]
'Primorial.LegendreCurrent.example_spin' does not depend on any axioms
```
