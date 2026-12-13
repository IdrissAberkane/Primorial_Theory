# Chapter 23 · MasterFibres

**13 December 2026.** The [Lean unit](Checked/MasterFibres.lean) checks 13 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) uses it in Part D.

**Checked components.** The unit covers excess on a split, affine endpoint comparisons, balancing and transfer of integer votes, the clipped exponent total, monotonicity of two valuation ratios and the small tables. The general simultaneous optimizations and the construction of the divisor interval have written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch23_fibres.py) for independent computations.

Run `lean -DwarningAsError=true Checked/MasterFibres.lean` in this directory.

**SHA-256** `9f05bf776a2c55331820d393495bc13d84b0d0d10057adb1c409a1eb128f6a17`

## Compiler report

```text
'Primorial.MasterFibres.split_excess' depends on axioms: [propext, Quot.sound]
'Primorial.MasterFibres.visible' depends on axioms: [propext, Quot.sound]
'Primorial.MasterFibres.row_identity' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterFibres.heavy_end' depends on axioms: [propext, Quot.sound]
'Primorial.MasterFibres.light_end' depends on axioms: [propext, Quot.sound]
'Primorial.MasterFibres.flat_complement' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterFibres.balanced_mass' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterFibres.transfer' depends on axioms: [propext, Quot.sound]
'Primorial.MasterFibres.mean_order' depends on axioms: [propext, Quot.sound]
'Primorial.MasterFibres.clipped_total' depends on axioms: [propext, Quot.sound]
'Primorial.MasterFibres.tail_increase' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.MasterFibres.last_ratio' depends on axioms: [propext, Quot.sound]
'Primorial.MasterFibres.small_tables' does not depend on any axioms
```
