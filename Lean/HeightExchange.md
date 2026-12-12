# Chapter 11 · HeightExchange

**12 December 2026.** The [Lean unit](Checked/HeightExchange.lean) checks 18 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH11.md) uses it for CH11.LEM002, THM002, PROP002 and COR002.

The checks cover the budget section given its minimum, the cost identity, both example paths, the physical coordinate calculation, finite sums and weighted comparisons on cleared integer scales, centring, geometric summation and the variance identity. Real differentiation, convexity, entropy, valuation arguments and limits remain in the written proofs. Formal coverage is partial.

Run `lean -DwarningAsError=true Checked/HeightExchange.lean` in this directory. The [certificate](../Certificates/ch11_exchange.py) tests legal paths, valuation differences, phase orders, physical shares and threshold bounds.

**SHA-256** `c6b6bb2096c660b33cf23d93d28e9ca24b11c44a8eacce3d1f57169ceab259bf`

## Compiler report

```text
'Primorial.HeightExchange.feasible' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HeightExchange.class_step' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HeightExchange.fixed_cost' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HeightExchange.gauge_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HeightExchange.example_pair' does not depend on any axioms
'Primorial.HeightExchange.wait_slots' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HeightExchange.shift' depends on axioms: [propext]
'Primorial.HeightExchange.physical' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HeightExchange.cons_total' depends on axioms: [propext]
'Primorial.HeightExchange.total_add' depends on axioms: [propext, Quot.sound]
'Primorial.HeightExchange.total_mul' depends on axioms: [propext]
'Primorial.HeightExchange.totals' depends on axioms: [propext]
'Primorial.HeightExchange.weighted_order' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HeightExchange.one_extra' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HeightExchange.centered' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HeightExchange.finite_tail' depends on axioms: [propext, Quot.sound]
'Primorial.HeightExchange.first_error' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.HeightExchange.variance_pair' depends on axioms: [propext, Classical.choice, Quot.sound]
```
