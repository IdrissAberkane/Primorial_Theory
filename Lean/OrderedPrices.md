# Chapter 23 · OrderedPrices

**13 December 2026.** The [Lean unit](Checked/OrderedPrices.lean) checks eight theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH23.md) uses it in CH23.PROP009 and CH23.COR009.

**Checked components.** The better block sign, loss per mistake, subtraction of two sector errors, extension by one block, tick reflection, the primitive range bound, the two end losses and removal of neutral ticks. The strategy argument, CCT input, run decomposition and limiting integrals are written mathematics. Formal coverage is partial. See the [finite checks](../Certificates/ch23_ordered.py).

Run `lean -DwarningAsError=true Checked/OrderedPrices.lean` in this directory.

**SHA-256** `665bda998eeb4e7a475d55e688e16394db5b3a2c88a7e6df079b9975459cb5c1`

## Compiler report

```text
'Primorial.OrderedPrices.block_price' depends on axioms: [propext, Quot.sound]
'Primorial.OrderedPrices.mistakes' depends on axioms: [propext, Quot.sound]
'Primorial.OrderedPrices.two_sectors' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedPrices.add_block' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedPrices.reflected' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedPrices.run_cap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedPrices.clipped_runs' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.OrderedPrices.neutral_loss' depends on axioms: [propext, Quot.sound]
```
