# Chapter 20 · FixedRows

**13 December 2026.** The [Lean unit](Checked/FixedRows.lean) checks 16 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH20.md) uses it in Part D.

**Checked components.** Turn numerators, the change of angular origin, the maximizing square, determinant differences, power margins, denominator and spin bounds. The limiting laws, quantitative prime number theorem input, estimates on reciprocal sums and passage between scales use the written proofs. Formal coverage is partial. The [finite checks](../Certificates/ch20_rows.py) compare arc maxima on finite bands, the exact band optimization and individual prime rows.

Run `lean -DwarningAsError=true Checked/FixedRows.lean` in this directory.

**SHA-256** `691f8772275dc95c276f10ca2f73d93c790f52ef9a09912a1449e526a7512473`

## Compiler report

```text
'Primorial.FixedRows.primitive' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FixedRows.seam' depends on axioms: [propext, Quot.sound]
'Primorial.FixedRows.two_halves' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FixedRows.telescope' depends on axioms: [propext, Quot.sound]
'Primorial.FixedRows.band_gain' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FixedRows.extremum' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FixedRows.band_value' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FixedRows.upper_charge' depends on axioms: [propext, Quot.sound]
'Primorial.FixedRows.determinant' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FixedRows.width' does not depend on any axioms
'Primorial.FixedRows.logarithms' does not depend on any axioms
'Primorial.FixedRows.exponents' does not depend on any axioms
'Primorial.FixedRows.mean_shift' depends on axioms: [propext, Quot.sound]
'Primorial.FixedRows.band_pigeonhole' depends on axioms: [propext, Quot.sound]
'Primorial.FixedRows.spin_allowance' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FixedRows.denominator' depends on axioms: [propext]
```
