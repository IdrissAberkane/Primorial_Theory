# Chapter 14 · SpinFluctuation

**13 December 2026.** The [Lean unit](Checked/SpinFluctuation.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH14.md) uses it for CH14.LEM004, THM004, PROP004 and COR004.

The checks cover the signed pair count, endpoint population, power sums by finite differences, scaled second and fourth moment formulas, the fourth moment margin, the integer moment comparison and the algebra of the fourth cumulant and smoothing bound. The CRT sampling, window enumeration, exponential comparison for real variables, maximal inequality and distributional argument remain written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/SpinFluctuation.lean` in this directory. The [finite certificate](../Certificates/ch14_tide.py) supplies independent numerical checks.

**SHA-256** `11c5261d13133d7bff20d10ce17cbac5eded0db59596fb123232c8f0ec90e7bf`

## Compiler report

```text
'Primorial.SpinFluctuation.correlation' depends on axioms: [propext, Quot.sound]
'Primorial.SpinFluctuation.overlap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinFluctuation.pair_max' depends on axioms: [propext, Quot.sound]
'Primorial.SpinFluctuation.population' depends on axioms: [propext, Quot.sound]
'Primorial.SpinFluctuation.power_sums' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinFluctuation.moment_totals' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinFluctuation.variance_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinFluctuation.fourth_margin' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinFluctuation.moment_step' depends on axioms: [propext, Quot.sound]
'Primorial.SpinFluctuation.exponential_pair' depends on axioms: [propext, Quot.sound]
'Primorial.SpinFluctuation.optimal_exponent' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinFluctuation.fourth_defect' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinFluctuation.deficit_floor' depends on axioms: [propext, Quot.sound]
'Primorial.SpinFluctuation.replacement' depends on axioms: [propext, Quot.sound]
'Primorial.SpinFluctuation.cubic' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.SpinFluctuation.smoothing_constant' does not depend on any axioms
```
