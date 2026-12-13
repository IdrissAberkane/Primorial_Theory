# Chapter 24 · FrontierSieve

**13 December 2026.** The [Lean unit](Checked/FrontierSieve.lean) checks 14 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH24.md) uses it in Part C.

**Checked components.** The unit covers extension by complete cycles, complementary counts, linear interpolation, combining bounds, a mixture variance remainder, the deficit after deletion and the numerical examples. The uniform logarithmic laws, Dickman limit and general optimization use written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch24_sieve.py) for independent computations.

Run `lean -DwarningAsError=true Checked/FrontierSieve.lean` in this directory.

**SHA-256** `f7ddc3ece2357e8f5b63db84d954dca0426d45412124191043a66324e74367c1`

## Compiler report

```text
'Primorial.FrontierSieve.extend_mean' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierSieve.complement' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierSieve.chord' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierSieve.sum_bound' depends on axioms: [propext]
'Primorial.FrontierSieve.complete_cycles' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierSieve.sample_excess' does not depend on any axioms
'Primorial.FrontierSieve.thirty' does not depend on any axioms
'Primorial.FrontierSieve.mixture' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierSieve.pair_square' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierSieve.relative_var' does not depend on any axioms
'Primorial.FrontierSieve.deletion' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierSieve.upward' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.FrontierSieve.survives' depends on axioms: [propext, Quot.sound]
'Primorial.FrontierSieve.period_example' does not depend on any axioms
```
