# Chapter 22 · TabooRough

**13 December 2026.** The [Lean unit](Checked/TabooRough.lean) checks 15 theorems under Lean 4.36.0 with Std. The [manuscript](../Chapters/CH22.md) uses it in Part E.

**Checked components.** Removing prime powers, the product cutoff, exact divisibility census and independent prediction at thirteen, algebra of contraction, the separation of two signs and retention of mass between two tails. The decomposition, prime number estimates, integral transform and asymptotic bounds use written proofs. Formal coverage is partial. See the [finite checks](../Certificates/ch22_rough.py).

Run `lean -DwarningAsError=true Checked/TabooRough.lean` in this directory.

**SHA-256** `d52f005d0009bc2312f8ec2c9aea0a00114d1a4216d4195502da534f07392e5b`

## Compiler report

```text
'Primorial.TabooRough.repeated' depends on axioms: [propext]
'Primorial.TabooRough.strict_cut' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRough.powers' depends on axioms: [propext]
'Primorial.TabooRough.layer_remainder' depends on axioms: [propext, Quot.sound]
'Primorial.TabooRough.split' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRough.legendre' does not depend on any axioms
'Primorial.TabooRough.expectation' does not depend on any axioms
'Primorial.TabooRough.quarter' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRough.endpoint' does not depend on any axioms
'Primorial.TabooRough.convex_gap' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRough.tail' depends on axioms: [propext, Quot.sound]
'Primorial.TabooRough.fold' depends on axioms: [propext, Quot.sound]
'Primorial.TabooRough.two_sides' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRough.concentration' depends on axioms: [propext, Classical.choice, Quot.sound]
'Primorial.TabooRough.inside' depends on axioms: [propext, Quot.sound]
```
