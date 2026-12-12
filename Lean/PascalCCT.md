# Chapter 12 · PascalCCT

**12 December 2026.** The [Lean unit](Checked/PascalCCT.lean) checks 19 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH12.md) uses it for CH12.LEM006, THM006, PROP006 and COR006.

It checks finite band bounds, the lift factor arithmetic, the optimizing sign and its total gain, the quadratic two-block identity, complementary distances and the conditional radius arithmetic. Two kernel computations evaluate the four-band cardinality bounds and certify the strict numerical comparison for radius 459. The identification of the integer recurrences with binomial counts, the prime row data, the analytic CCT bounds, entropy comparisons and limits have written or independent computational support. Formal coverage remains partial.

Run `lean -DwarningAsError=true Checked/PascalCCT.lean` in this directory. The [finite certificate](../Certificates/ch12_row.py) checks type multiplicities, complete CRT records, adaptive cuts and the four-band example.

**SHA-256** `e072a43df2c1b483752cef6b134dbec593202dbf72bb998bea4acb8f2b5535a3`

## Compiler report

```text
'Primorial.PascalCCT.band_sum' depends on axioms: [propext, Quot.sound]
'Primorial.PascalCCT.quadratic_step' does not depend on any axioms
'Primorial.PascalCCT.floor_step' does not depend on any axioms
'Primorial.PascalCCT.mask_count' does not depend on any axioms
'Primorial.PascalCCT.priced_product' depends on axioms: [propext, Quot.sound]
'Primorial.PascalCCT.mask_factor' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalCCT.active_count' depends on axioms: [propext]
'Primorial.PascalCCT.four_bands' does not depend on any axioms
'Primorial.PascalCCT.upper_gain' depends on axioms: [propext, Quot.sound]
'Primorial.PascalCCT.best_gain' depends on axioms: [propext, Quot.sound]
'Primorial.PascalCCT.best_record' depends on axioms: [propext, Quot.sound]
'Primorial.PascalCCT.squared_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalCCT.antipodal' depends on axioms: [propext, Quot.sound]
'Primorial.PascalCCT.distance_window' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalCCT.finite_window' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.PascalCCT.zero_limit' does not depend on any axioms
'Primorial.PascalCCT.union_estimate' depends on axioms: [propext, Quot.sound]
'Primorial.PascalCCT.large_class' does not depend on any axioms
'Primorial.PascalCCT.certified_radius' does not depend on any axioms
```
